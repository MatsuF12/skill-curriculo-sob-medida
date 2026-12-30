"""Funções compartilhadas pelos scripts da skill. Só biblioteca padrão."""
import re
import sys
import unicodedata
from pathlib import Path

DADOS = ("pessoal", "experiencia", "formacao", "habilidades")
MARCADOR = "PREENCHER"


def usar_utf8():
    """Evita erro de acento no terminal do Windows."""
    for fluxo in (sys.stdout, sys.stderr):
        fluxo.reconfigure(encoding="utf-8", errors="replace")


def slug(texto):
    ascii_ = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", ascii_.lower()).strip("-")


def sem_comentarios(tex):
    return re.sub(r"(?<!\\)%.*", "", tex)


def ler(caminho):
    return Path(caminho).read_text(encoding="utf-8")


def exigir_projeto(pasta):
    pasta = Path(pasta).resolve()
    if not (pasta / "dados" / "pessoal.tex").is_file():
        sys.exit(f"ERRO: {pasta} não é um projeto de currículo (falta dados/pessoal.tex). "
                 "Crie um com novo_projeto.py ou passe --projeto.")
    return pasta


def macros(tex):
    """Lê \\newcommand{\\nome}{valor} sem argumentos, respeitando chaves aninhadas."""
    tex, achados = sem_comentarios(tex), {}
    for m in re.finditer(r"\\newcommand\{\\([A-Za-z]+)\}\{", tex):
        nivel, i = 1, m.end()
        while i < len(tex) and nivel:
            if tex[i] in "{}" and tex[i - 1] != "\\":
                nivel += 1 if tex[i] == "{" else -1
            i += 1
        achados[m.group(1)] = tex[m.end():i - 1]
    return achados


def macros_do_projeto(projeto):
    achados = {}
    for nome in DADOS:
        achados.update(macros(ler(projeto / "dados" / f"{nome}.tex")))
    return achados


def expandir(tex, tabela):
    """Troca os macros de dados pelos valores, para comparar o texto final."""
    for _ in range(5):
        novo = re.sub(r"\\([A-Za-z]+)(?:\{\})?",
                      lambda m: tabela.get(m.group(1), m.group(0)), tex)
        if novo == tex:
            break
        tex = novo
    return tex


def nome_pdf(tabela, arquivo):
    """geral-pt.tex -> Ana_Souza_Geral_PT.pdf (primeiro e último nome)."""
    partes = slug(tabela.get("nomeCompleto", "")).split("-")
    pessoa = [p.capitalize() for p in dict.fromkeys((partes[0], partes[-1])) if p]
    variante, _, idioma = Path(arquivo).stem.rpartition("-")
    variante = "_".join(p.capitalize() for p in variante.split("-") if p)
    return "_".join([*(pessoa or ["Curriculo"]), variante, idioma.upper()]) + ".pdf"
