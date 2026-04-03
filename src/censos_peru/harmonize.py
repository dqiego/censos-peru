"""Armonizacion de variables entre censos."""

from __future__ import annotations

from typing import Optional

import pandas as pd

# Tablas de equivalencia para variables armonizadas.
# Cada variable mapea {censo_id: {valor_original: valor_armonizado}}.
# Estos mapeos se expandiran a medida que se procesen mas censos.

EDUCATION_MAP = {
    "cpv-1993": {
        1: "sin_nivel",
        2: "inicial",
        3: "primaria_incompleta",
        4: "primaria_completa",
        5: "secundaria_incompleta",
        6: "secundaria_completa",
        7: "superior_no_univ_incompleta",
        8: "superior_no_univ_completa",
        9: "superior_univ_incompleta",
        10: "superior_univ_completa",
    },
    "cpv-2007": {
        1: "sin_nivel",
        2: "inicial",
        3: "primaria_incompleta",
        4: "primaria_completa",
        5: "secundaria_incompleta",
        6: "secundaria_completa",
        7: "superior_no_univ_incompleta",
        8: "superior_no_univ_completa",
        9: "superior_univ_incompleta",
        10: "superior_univ_completa",
    },
    "cpv-2017": {
        1: "sin_nivel",
        2: "inicial",
        3: "primaria_incompleta",
        4: "primaria_completa",
        5: "secundaria_incompleta",
        6: "secundaria_completa",
        7: "basica_especial",
        8: "superior_no_univ_incompleta",
        9: "superior_no_univ_completa",
        10: "superior_univ_incompleta",
        11: "superior_univ_completa",
        12: "maestria_doctorado",
    },
}

SEX_MAP = {
    "cpv-1993": {1: "hombre", 2: "mujer"},
    "cpv-2007": {1: "hombre", 2: "mujer"},
    "cpv-2017": {1: "hombre", 2: "mujer"},
    "cpv-1940": {1: "hombre", 2: "mujer"},
    "cpv-1961": {1: "hombre", 2: "mujer"},
    "cpv-1972": {1: "hombre", 2: "mujer"},
    "cpv-1981": {1: "hombre", 2: "mujer"},
}

VARIABLE_MAPS = {
    "educacion": {
        "source_columns": {
            "cpv-1993": "p10_niv_edu",
            "cpv-2007": "p10_niv_edu",
            "cpv-2017": "c5_p10",
        },
        "map": EDUCATION_MAP,
        "description": "Nivel educativo alcanzado (armonizado)",
    },
    "sexo": {
        "source_columns": {
            "cpv-1993": "p05_sexo",
            "cpv-2007": "p05_sexo",
            "cpv-2017": "c5_p3",
        },
        "map": SEX_MAP,
        "description": "Sexo de la persona",
    },
}


def harmonize_variable(
    df: pd.DataFrame,
    variable: str,
    censo_id: str,
) -> pd.Series:
    """Armoniza una variable de un censo especifico.

    Args:
        df: DataFrame con los datos del censo.
        variable: Nombre de la variable armonizada (ej: 'educacion').
        censo_id: Identificador del censo.

    Returns:
        Series con los valores armonizados.
    """
    if variable not in VARIABLE_MAPS:
        raise ValueError(
            f"Variable '{variable}' no tiene mapeo de armonizacion. "
            f"Variables disponibles: {list(VARIABLE_MAPS.keys())}"
        )

    var_config = VARIABLE_MAPS[variable]

    if censo_id not in var_config["source_columns"]:
        raise ValueError(
            f"Variable '{variable}' no esta mapeada para el censo '{censo_id}'. "
            f"Censos disponibles: {list(var_config['source_columns'].keys())}"
        )

    source_col = var_config["source_columns"][censo_id]
    if source_col not in df.columns:
        raise KeyError(
            f"Columna '{source_col}' no encontrada en el DataFrame. "
            f"Columnas disponibles: {list(df.columns)}"
        )

    mapping = var_config["map"][censo_id]
    return df[source_col].map(mapping)


def harmonize_table(
    df: pd.DataFrame,
    censo_id: str,
    variables: Optional[list[str]] = None,
) -> pd.DataFrame:
    """Armoniza multiples variables de un DataFrame censal.

    Args:
        df: DataFrame original.
        censo_id: Identificador del censo.
        variables: Lista de variables a armonizar. None para todas las disponibles.

    Returns:
        DataFrame con columnas armonizadas agregadas (prefijo 'h_').
    """
    result = df.copy()

    if variables is None:
        variables = [
            v for v, config in VARIABLE_MAPS.items()
            if censo_id in config["source_columns"]
        ]

    for var in variables:
        try:
            result[f"h_{var}"] = harmonize_variable(result, var, censo_id)
        except (ValueError, KeyError) as e:
            print(f"Advertencia: No se pudo armonizar '{var}': {e}")

    return result


def list_harmonized_variables(censo_id: Optional[str] = None) -> pd.DataFrame:
    """Lista las variables armonizadas disponibles.

    Args:
        censo_id: Si se especifica, filtra por censo.

    Returns:
        DataFrame con las variables y sus descripciones.
    """
    rows = []
    for var, config in VARIABLE_MAPS.items():
        censos = list(config["source_columns"].keys())
        if censo_id and censo_id not in censos:
            continue
        rows.append({
            "variable": var,
            "variable_armonizada": f"h_{var}",
            "descripcion": config["description"],
            "censos_disponibles": ", ".join(censos),
        })
    return pd.DataFrame(rows)
