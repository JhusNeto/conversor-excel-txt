#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Conversor Excel → TXT inteligente.
Uso:
  python converter.py input.xlsx
  python converter.py input.xlsx --output saida.txt --sep "|"
"""

import argparse
from pathlib import Path

from src.parser import carregar_excel
from src.normalizer import normalizar_dataframe
from src.exporter import exportar_txt


def main() -> None:
    parser = argparse.ArgumentParser(description="Converte Excel para TXT delimitado")
    parser.add_argument("input", type=Path, help="Arquivo Excel (.xlsx)")
    parser.add_argument("-o", "--output", type=Path, default=None, help="Arquivo TXT de saída")
    parser.add_argument("-s", "--sep", choices=[";", "|"], default=";", help="Separador (default: ;)")
    args = parser.parse_args()

    if not args.input.exists():
        print(f"Erro: arquivo não encontrado: {args.input}")
        return

    output = args.output or args.input.with_suffix(".txt")

    df, info = carregar_excel(args.input)
    print(f"Colunas detectadas: {list(info.keys())}")
    print(f"Tipos: {info}")

    df = normalizar_dataframe(df, info)
    path = exportar_txt(df, output, sep=args.sep)
    print(f"Exportado: {path}")


if __name__ == "__main__":
    main()
