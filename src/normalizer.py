# -*- coding: utf-8 -*-
"""Normalização: remove caracteres proibidos e padroniza."""

import re
import pandas as pd
from typing import Dict


CARACTERES_PROIBIDOS = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]|\r\n|\r")


def limpar_texto(val: str) -> str:
    """Remove caracteres proibidos e normaliza espaços."""
    if pd.isna(val):
        return ""
    s = str(val).strip()
    s = CARACTERES_PROIBIDOS.sub(" ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def normalizar_valor(val, tipo: str) -> str:
    """Converte valor para string formatada conforme o tipo."""
    if pd.isna(val):
        return ""
    if tipo == "numero":
        try:
            s = str(val).replace(",", ".")
            n = float(s)
            return str(int(n)) if n == int(n) else str(n)
        except Exception:
            return limpar_texto(str(val))
    if tipo == "data":
        try:
            dt = pd.to_datetime(val)
            return dt.strftime("%Y-%m-%d")
        except Exception:
            return limpar_texto(str(val))
    return limpar_texto(str(val))


def normalizar_dataframe(df: pd.DataFrame, info_colunas: Dict[str, str]) -> pd.DataFrame:
    """Aplica normalização em todas as colunas."""
    df = df.copy()
    for col in df.columns:
        tipo = info_colunas.get(col, "string")
        df[col] = df[col].apply(lambda v, t=tipo: normalizar_valor(v, t))
    return df
