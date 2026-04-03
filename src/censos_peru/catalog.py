"""Catalogo de censos disponibles y carga de datos."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

import pandas as pd

CATALOG_PATH = Path(__file__).resolve().parents[2] / "data" / "catalog.json"

_catalog_cache: Optional[dict] = None


def _load_catalog() -> dict:
    global _catalog_cache
    if _catalog_cache is None:
        with open(CATALOG_PATH, encoding="utf-8") as f:
            _catalog_cache = json.load(f)
    return _catalog_cache


def list_censos(tipo: Optional[str] = None) -> pd.DataFrame:
    """Lista todos los censos disponibles.

    Args:
        tipo: Filtrar por tipo ('poblacion_vivienda', 'agropecuario',
              'economico', 'comunidades_indigenas', 'universitario').
              None para todos.

    Returns:
        DataFrame con el inventario de censos.
    """
    cat = _load_catalog()
    censos = cat["censos"]
    if tipo:
        censos = [c for c in censos if c["tipo"] == tipo]

    df = pd.DataFrame(censos)
    cols = ["id", "nombre", "anio", "tipo", "nivel_disponibilidad", "nivel_descripcion"]
    return df[cols].sort_values("anio").reset_index(drop=True)


def get_censo(censo_id: str) -> dict:
    """Obtiene la metadata completa de un censo por su ID.

    Args:
        censo_id: Identificador del censo (ej: 'cpv-2017').

    Returns:
        Diccionario con toda la metadata del censo.

    Raises:
        ValueError: Si el censo no existe.
    """
    cat = _load_catalog()
    for c in cat["censos"]:
        if c["id"] == censo_id:
            return c
    ids_validos = [c["id"] for c in cat["censos"]]
    raise ValueError(f"Censo '{censo_id}' no encontrado. IDs validos: {ids_validos}")


def load(
    censo_id: str,
    table: str = "personas",
    harmonized: bool = False,
    format: str = "parquet",
) -> pd.DataFrame:
    """Carga un dataset censal desde Hugging Face.

    Args:
        censo_id: Identificador del censo (ej: 'cpv-2017').
        table: Tabla a cargar ('personas', 'viviendas', 'hogares').
        harmonized: Si True, carga la version armonizada.
        format: 'parquet' o 'csv'.

    Returns:
        DataFrame con los datos.
    """
    censo = get_censo(censo_id)

    if censo["huggingface_repo"] is None:
        raise ValueError(
            f"El censo '{censo_id}' no tiene microdatos disponibles en Hugging Face. "
            f"Nivel de disponibilidad: {censo['nivel_descripcion']}. "
            f"Consulta la ficha en {censo['ficha']} para mas informacion."
        )

    repo = censo["huggingface_repo"]
    subfolder = "harmonized" if harmonized else "raw"
    ext = "parquet" if format == "parquet" else "csv"
    file_path = f"hf://datasets/{repo}/{subfolder}/{table}.{ext}"

    if format == "parquet":
        return pd.read_parquet(file_path)
    else:
        return pd.read_csv(file_path)


def available_tables(censo_id: str) -> list[str]:
    """Lista las tablas disponibles para un censo.

    Args:
        censo_id: Identificador del censo.

    Returns:
        Lista de nombres de tablas disponibles.
    """
    censo = get_censo(censo_id)
    if censo["huggingface_repo"] is None:
        return []

    from huggingface_hub import list_repo_files

    repo = censo["huggingface_repo"]
    files = list_repo_files(repo, repo_type="dataset")
    tables = set()
    for f in files:
        if f.startswith("raw/") and f.endswith(".parquet"):
            name = f.replace("raw/", "").replace(".parquet", "")
            tables.add(name)
    return sorted(tables)
