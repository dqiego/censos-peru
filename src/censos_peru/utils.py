"""Utilidades generales."""

from __future__ import annotations

from pathlib import Path

DATA_DIR = Path.home() / ".censos_peru" / "data"


def ensure_data_dir() -> Path:
    """Crea el directorio de datos si no existe."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    return DATA_DIR


def format_size(size_bytes: int) -> str:
    """Formatea bytes a unidades legibles."""
    for unit in ["B", "KB", "MB", "GB"]:
        if size_bytes < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} TB"
