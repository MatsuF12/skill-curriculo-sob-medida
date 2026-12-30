#!/usr/bin/env python3
"""Cria a pasta de trabalho do currículo a partir do modelo. Não sobrescreve nada.

Ex.: python3 novo_projeto.py ~/meu-curriculo --variantes geral lideranca --idiomas pt en
"""
import argparse
import shutil
import sys
from pathlib import Path

from comum import slug, usar_utf8

MODELO = Path(__file__).resolve().parent.parent / "assets" / "modelo"


def main():
    usar_utf8()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("destino", type=Path)
    p.add_argument("--variantes", nargs="+", default=["geral"], help="focos do currículo (padrão: geral)")
    p.add_argument("--idiomas", nargs="+", default=["pt"], choices=["pt", "en"])
    a = p.parse_args()

    variantes = [slug(v) for v in a.variantes]
    if not all(variantes):
        sys.exit("ERRO: cada variante precisa ter ao menos uma letra ou número.")
    destino = a.destino.expanduser().resolve()

    copias = [(f, destino / f.relative_to(MODELO)) for f in sorted(MODELO.rglob("*"))
              if f.is_file() and f.parent.name != "curriculos"]
    copias = [(o, d.with_name(".gitignore") if d.name == "gitignore" else d) for o, d in copias]
    copias += [(MODELO / "curriculos" / f"base-{i}.tex", destino / "curriculos" / f"{v}-{i}.tex")
               for v in variantes for i in a.idiomas]

    for origem, alvo in copias:
        if alvo.exists():
            print(f"mantido  {alvo.relative_to(destino)}")
            continue
        alvo.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(origem, alvo)
        print(f"criado   {alvo.relative_to(destino)}")
    (destino / "vagas").mkdir(exist_ok=True)
    print(f"\nProjeto em {destino}. Próximo passo: preencher dados/*.tex.")


if __name__ == "__main__":
    main()
