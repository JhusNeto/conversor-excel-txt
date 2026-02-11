# -*- coding: utf-8 -*-
"""Exportação: DataFrame para TXT delimitado."""

import pandas as pd
from pathlib import Path


def exportar_txt(df: pd.DataFrame, path: str | Path, sep: str = ";") -> Path:
    """
    Exporta DataFrame para TXT com separador configurável.
    sep: ';' ou '|'
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, sep=sep, index=False, encoding="utf-8", lineterminator="\n")
    return path
