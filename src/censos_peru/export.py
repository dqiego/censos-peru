"""Exportacion de datos a multiples formatos."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def to_parquet(df: pd.DataFrame, path: Path) -> Path:
    """Exporta DataFrame a Parquet."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(path, index=False, engine="pyarrow")
    return path


def to_csv(df: pd.DataFrame, path: Path) -> Path:
    """Exporta DataFrame a CSV (UTF-8)."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, encoding="utf-8")
    return path


def to_stata(df: pd.DataFrame, path: Path) -> Path:
    """Exporta DataFrame a formato Stata (.dta).

    Nota: Stata tiene limitaciones con nombres de columnas largos
    y tipos de datos. Se aplican ajustes automaticos.
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    df_stata = df.copy()

    # Stata requiere nombres de columnas <= 32 caracteres
    df_stata.columns = [c[:32] for c in df_stata.columns]

    # Convertir columnas con pd.NA a tipos compatibles con Stata
    for col in df_stata.columns:
        if df_stata[col].dtype == "Int64":
            df_stata[col] = df_stata[col].astype("float64")
        elif df_stata[col].dtype == "string":
            df_stata[col] = df_stata[col].astype("object")

    df_stata.to_stata(path, write_index=False, version=118)
    return path


def export_all(
    df: pd.DataFrame,
    base_dir: Path,
    name: str,
    formats: list[str] | None = None,
) -> dict[str, Path]:
    """Exporta un DataFrame a todos los formatos soportados.

    Args:
        df: DataFrame a exportar.
        base_dir: Directorio base.
        name: Nombre del archivo (sin extension).
        formats: Lista de formatos ('parquet', 'csv', 'stata'). None para todos.

    Returns:
        Diccionario {formato: path}.
    """
    if formats is None:
        formats = ["parquet", "csv", "stata"]

    base_dir = Path(base_dir)
    results = {}

    exporters = {
        "parquet": (to_parquet, ".parquet"),
        "csv": (to_csv, ".csv"),
        "stata": (to_stata, ".dta"),
    }

    for fmt in formats:
        if fmt not in exporters:
            raise ValueError(f"Formato '{fmt}' no soportado. Usa: {list(exporters.keys())}")
        func, ext = exporters[fmt]
        path = base_dir / fmt / f"{name}{ext}"
        results[fmt] = func(df, path)

    return results
