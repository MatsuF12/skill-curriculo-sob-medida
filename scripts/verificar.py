#!/usr/bin/env python3
"""Procura problemas de fato e de LaTeX nos currículos. Sai com código 1 se houver ERRO.

Com --vaga, compara o currículo adaptado com o currículo-base de mesmo nome e com dados/.
É uma triagem: não entende o sentido das frases. A leitura final é de uma pessoa.

Ex.: python3 verificar.py --projeto ~/meu-curriculo --vaga acme-corp
"""
import argparse
import re
import sys
from pathlib import Path

from comum import DADOS, MARCADOR, exigir_projeto, expandir, ler, macros_do_projeto, sem_comentarios, slug, usar_utf8


def texto_visivel(tex, tabela):
    corpo = sem_comentarios(tex).partition(r"\begin{document}")[2]
    corpo = expandir(corpo, tabela)
    corpo = re.sub(r"\\(?:vspace|hspace|pagebreak|begin|end)\*?(?:\[[^]]*\])?(?:\{[^}]*\})?", " ", corpo)
    corpo = re.sub(r"\\href\{[^}]*\}", " ", corpo)
    corpo = re.sub(r"\\([%&#$_])", r"\1", corpo)
    corpo = re.sub(r"\\item\b", "\n", corpo)
    corpo = re.sub(r"\\[A-Za-z]+\*?", " ", corpo)
    return re.sub(r"[{}$|~]", " ", corpo)


def numeros(texto):
    achados = re.findall(r"\d+(?:[.,]\d+)*(?:\s?(?:%|[KkMm]\b|x\b))?", texto)
    return {re.sub(r"\s", "", n).replace(",", ".").lower() for n in achados}


PALAVRA = re.compile(r"[^\W\d_][\w+#]*(?:[./-][\w+#]+)*", re.UNICODE)


def termos_novos(texto, conhecido):
    """Palavras com cara de nome próprio ou tecnologia que não existem nas fontes."""
    vistos = {p.casefold() for p in PALAVRA.findall(conhecido)}
    novos = set()
    for m in PALAVRA.finditer(texto):
        p, antes = m.group(), texto[:m.start()].rstrip(" \t(\"'")
        inicio = not antes or antes[-1] in ".!?:\n"
        nome = any(c.isupper() for c in p[1:]) or bool(re.search(r"[\d+#.]", p)) or (p[0].isupper() and not inicio)
        if nome and p.casefold() not in vistos:
            novos.add(p)
    return sorted(novos)


def main():
    usar_utf8()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--projeto", type=Path, default=Path.cwd())
    p.add_argument("--vaga", help="nome da pasta em vagas/")
    a = p.parse_args()

    projeto = exigir_projeto(a.projeto)
    tabela = macros_do_projeto(projeto)
    pasta = projeto / "vagas" / slug(a.vaga) if a.vaga else projeto / "curriculos"
    arquivos = sorted(pasta.glob("*-*.tex"))
    if not arquivos:
        sys.exit(f"ERRO: nenhum arquivo <variante>-<idioma>.tex em {pasta}")

    erros, avisos, textos = [], [], {}
    for nome in DADOS:
        for n, linha in enumerate(ler(projeto / "dados" / f"{nome}.tex").splitlines(), 1):
            if not linha.lstrip().startswith("%") and re.search(r"\d\s?%", linha):
                erros.append(f"dados/{nome}.tex:{n}: '%' sem barra; escreva \\% ou o resto da linha some")
            if solto := re.search(r"(?<!\\)[_&#$]", sem_comentarios(linha)):
                erros.append(f"dados/{nome}.tex:{n}: '{solto.group()}' sem barra; escreva \\{solto.group()}")

    for tex in arquivos:
        bruto = ler(tex)
        for n, linha in enumerate(bruto.splitlines(), 1):
            if not linha.lstrip().startswith("%") and re.search(r"\d\s?%", linha):
                erros.append(f"{tex.name}:{n}: '%' sem barra; escreva \\% ou o resto da linha some")
        texto = textos[tex.stem] = texto_visivel(bruto, tabela)
        if faltam := texto.count(MARCADOR):
            erros.append(f"{tex.name}: {faltam} campo(s) {MARCADOR}")

        if a.vaga:
            base = projeto / "curriculos" / tex.name
            if not base.is_file():
                erros.append(f"{tex.name}: não há curriculos/{tex.name} para comparar")
                continue
            fontes = texto_visivel(ler(base), tabela) + "\n" + "\n".join(
                re.sub(r"\\([%&#$_])", r"\1", v) for v in tabela.values())
            if novos := numeros(texto) - numeros(fontes):
                erros.append(f"{tex.name}: número sem origem no base ou em dados/: {', '.join(sorted(novos))}")
            if novos := termos_novos(texto, fontes):
                avisos.append(f"{tex.name}: termo que não está no base nem em dados/: {', '.join(novos)}")

    for nome, pt in textos.items():
        if nome.endswith("-pt") and (en := textos.get(nome[:-3] + "-en")) is not None:
            if dif := numeros(pt) ^ numeros(en):
                avisos.append(f"{nome[:-3]}: números diferentes entre PT e EN: {', '.join(sorted(dif))}")

    if a.vaga and not (pasta / "NOTAS.md").is_file():
        avisos.append("falta NOTAS.md com as palavras-chave atendidas e ausentes")

    for e in erros:
        print("ERRO  ", e)
    for v in avisos:
        print("AVISO ", v)
    print(f"{len(arquivos)} arquivo(s), {len(erros)} erro(s), {len(avisos)} aviso(s)")
    sys.exit(bool(erros))


if __name__ == "__main__":
    main()
