#!/usr/bin/env python3
"""Compila os currículos em PDF. Sem --vaga, compila os currículos-base.

Ex.: python3 compilar.py --projeto ~/meu-curriculo
     python3 compilar.py --projeto ~/meu-curriculo --vaga acme-corp --copiar-para ~/Documentos/CV
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from comum import MARCADOR, exigir_projeto, expandir, ler, macros_do_projeto, nome_pdf, sem_comentarios, slug, usar_utf8


def achar_pdflatex():
    if achado := shutil.which("pdflatex"):
        return achado
    casa = Path.home()
    raizes = [casa / ".TinyTeX", casa / "Library" / "TinyTeX"]
    if appdata := os.environ.get("APPDATA"):
        raizes.append(Path(appdata) / "TinyTeX")
    for raiz in raizes:
        for exe in raiz.glob("bin/*/pdflatex*"):
            if exe.name in ("pdflatex", "pdflatex.exe"):
                return str(exe)
    sys.exit("ERRO: pdflatex não encontrado. Rode scripts/instalar_latex.sh (Linux/macOS) "
             "ou instale o MiKTeX (Windows).")


def compilar(pdflatex, projeto, tex, saida):
    env = dict(os.environ)
    env["TEXINPUTS"] = os.pathsep.join([str(projeto), str(projeto / "dados"), env.get("TEXINPUTS", "")])
    # Duas passadas: a segunda resolve as referências internas do hyperref.
    for _ in range(2):
        r = subprocess.run([pdflatex, "-interaction=nonstopmode", "-halt-on-error",
                            f"-output-directory={saida}", str(tex)],
                           cwd=projeto, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        log = saida / f"{tex.stem}.log"
        texto = log.read_text(encoding="latin-1") if log.exists() else ""
        if r.returncode:
            i = texto.find("\n!")
            trecho = "\n".join(texto[i:].strip().splitlines()[:6]) if i >= 0 else ""
            sys.exit(f"ERRO ao compilar {tex.name}:\n{trecho}\nLog completo: {log}")
    return texto


def main():
    usar_utf8()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--projeto", type=Path, default=Path.cwd())
    p.add_argument("--vaga", help="nome da pasta em vagas/")
    p.add_argument("--copiar-para", type=Path, help="copia os PDFs para uma subpasta com data e hora")
    p.add_argument("--max-paginas", type=int, default=2)
    a = p.parse_args()

    projeto = exigir_projeto(a.projeto)
    vaga = slug(a.vaga) if a.vaga else None
    origem = projeto / "vagas" / vaga if vaga else projeto / "curriculos"
    arquivos = sorted(origem.glob("*-*.tex"))
    if not arquivos:
        sys.exit(f"ERRO: nenhum arquivo <variante>-<idioma>.tex em {origem}")

    pdflatex, tabela = achar_pdflatex(), macros_do_projeto(projeto)
    rotulo = vaga or "base"
    saida = projeto / "saida" / rotulo
    aux = saida / "aux"
    aux.mkdir(parents=True, exist_ok=True)

    pdfs, incompletos = [], []
    for tex in arquivos:
        log = compilar(pdflatex, projeto, tex, aux)
        pdf = saida / nome_pdf(tabela, tex)
        shutil.copyfile(aux / f"{tex.stem}.pdf", pdf)
        pdfs.append(pdf)
        m = re.search(r"Output written on .*?\((\d+)\s+page", log, re.S)
        paginas = int(m.group(1)) if m else 0
        print(f"OK     {pdf.relative_to(projeto)} ({paginas} pág.)")
        if paginas > a.max_paginas:
            print(f"AVISO  {tex.name}: passou de {a.max_paginas} páginas; corte os itens menos relevantes")
        if largos := [v for v in re.findall(r"Overfull \\hbox \((\d+)\.", log) if int(v) >= 5]:
            print(f"AVISO  {tex.name}: {len(largos)} linha(s) passam da margem (até {max(map(int, largos))}pt)")
        if MARCADOR in expandir(sem_comentarios(ler(tex)), tabela):
            incompletos.append(tex.name)

    if incompletos:
        print(f"AVISO  ainda há campos {MARCADOR} em: {', '.join(incompletos)}")
    if a.copiar_para:
        if incompletos:
            sys.exit("ERRO: PDFs não copiados porque ainda há campos por preencher.")
        alvo = a.copiar_para.expanduser() / f"{rotulo}_{datetime.now():%Y-%m-%d_%H-%M}"
        alvo.mkdir(parents=True, exist_ok=True)
        for pdf in pdfs:
            shutil.copy2(pdf, alvo)
        print(f"Copiado para {alvo}")


if __name__ == "__main__":
    main()
