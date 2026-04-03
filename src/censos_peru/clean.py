"""Limpieza y estandarizacion de microdatos censales."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

import pandas as pd


def process(
    input_dir: Path,
    censo_id: str,
    output_dir: Optional[Path] = None,
) -> dict[str, pd.DataFrame]:
    """Procesa los archivos crudos de un censo y genera DataFrames limpios.

    Args:
        input_dir: Directorio con los archivos descargados.
        censo_id: Identificador del censo.
        output_dir: Directorio de salida (opcional).

    Returns:
        Diccionario con DataFrames limpios {nombre_tabla: DataFrame}.
    """
    input_dir = Path(input_dir)
    files = _detect_files(input_dir)

    if not files:
        raise FileNotFoundError(
            f"No se encontraron archivos de datos en {input_dir}. "
            f"Formatos soportados: .csv, .sav, .dbf, .dat, .txt"
        )

    results = {}
    for name, path in files.items():
        df = _read_raw(path)
        df = _standardize_columns(df)
        df = _clean_missing(df, censo_id)
        df = _fix_encoding(df)
        results[name] = df

    if output_dir:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        for name, df in results.items():
            df.to_parquet(output_dir / f"{name}.parquet", index=False)

    return results


def _detect_files(directory: Path) -> dict[str, Path]:
    """Detecta archivos de datos en un directorio.

    Returns:
        Diccionario {nombre_tabla: ruta_archivo}.
    """
    extensions = {".csv", ".sav", ".dbf", ".dat", ".txt", ".xlsx", ".xls"}
    files = {}
    for f in directory.iterdir():
        if f.suffix.lower() in extensions:
            name = f.stem.lower()
            # Intentar identificar la tabla por el nombre
            if any(k in name for k in ["persona", "poblac", "pob"]):
                files["personas"] = f
            elif any(k in name for k in ["viviend", "viv"]):
                files["viviendas"] = f
            elif any(k in name for k in ["hogar", "hog"]):
                files["hogares"] = f
            else:
                files[name] = f
    return files


def _read_raw(path: Path) -> pd.DataFrame:
    """Lee un archivo crudo en cualquier formato soportado."""
    suffix = path.suffix.lower()

    if suffix == ".csv":
        for encoding in ["utf-8", "latin-1", "cp1252"]:
            try:
                return pd.read_csv(path, encoding=encoding, low_memory=False)
            except UnicodeDecodeError:
                continue
        raise ValueError(f"No se pudo leer {path} con ninguna codificacion")

    elif suffix == ".sav":
        return pd.read_spss(path)

    elif suffix == ".dbf":
        try:
            from dbfread import DBF
            table = DBF(str(path), encoding="latin-1")
            return pd.DataFrame(iter(table))
        except ImportError:
            raise ImportError("Instala dbfread: pip install dbfread")

    elif suffix in (".xlsx", ".xls"):
        return pd.read_excel(path)

    elif suffix in (".dat", ".txt"):
        for sep in ["|", "\t", ",", ";"]:
            try:
                df = pd.read_csv(path, sep=sep, encoding="latin-1", low_memory=False)
                if len(df.columns) > 1:
                    return df
            except Exception:
                continue
        return pd.read_fwf(path, encoding="latin-1")

    else:
        raise ValueError(f"Formato no soportado: {suffix}")


def _standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Estandariza nombres de columnas a snake_case."""
    import re

    def to_snake(name: str) -> str:
        name = name.strip()
        name = re.sub(r"[^\w\s]", "", name)
        name = re.sub(r"\s+", "_", name)
        name = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", name)
        name = re.sub(r"([a-z\d])([A-Z])", r"\1_\2", name)
        return name.lower().strip("_")

    df.columns = [to_snake(c) for c in df.columns]
    return df


def _clean_missing(df: pd.DataFrame, censo_id: str) -> pd.DataFrame:
    """Limpia valores faltantes (reemplaza codigos como 99, -1, etc.)."""
    # Valores comunes que representan "missing" en datos del INEI
    missing_values = {99, 999, 9999, 99999, -1, -2, 98, 998}

    for col in df.select_dtypes(include=["number"]).columns:
        unique_vals = set(df[col].dropna().unique())
        for mv in missing_values:
            if mv in unique_vals:
                max_val = df[col].dropna().max()
                if mv == max_val or mv == max_val - 1:
                    df[col] = df[col].replace(mv, pd.NA)

    return df


def _fix_encoding(df: pd.DataFrame) -> pd.DataFrame:
    """Corrige problemas de encoding en columnas de texto."""
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].str.strip()
    return df
