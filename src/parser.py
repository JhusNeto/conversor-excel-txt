# -*- coding: utf-8 -*-
"""Parser: lê Excel e detecta colunas e tipos."""

import pandas as pd
from pathlib import Path
from typing import Tuple


def detectar_tipo(series: pd.Series) -> str:
    """Detecta tipo: string, numero ou data."""
    if series.empty:
        return "string"
    # Tenta numérico
    try:
        s = series.dropna().astype(str).str.replace(",", ".", regex=False)
        if pd.to_numeric(s, errors="coerce").notna().any():
            return "numero"
    except Exception:
        pass
    # Tenta data
    try:
        if pd.to_datetime(series.dropna(), errors="coerce").notna().any():
            return "data"
    except Exception:
        pass
    return "string"


def carregar_excel(path: str | Path, aba: int | str = 0) -> Tuple[pd.DataFrame, dict]:
    """
    Carrega Excel e retorna (DataFrame, info_colunas).
    info_colunas = {nome_col: tipo}
    """
    path = Path(path)
    df = pd.read_excel(path, sheet_name=aba, engine="openpyxl")
    df.columns = [str(c).strip() for c in df.columns]
    info = {col: detectar_tipo(df[col]) for col in df.columns}
    return df, info
