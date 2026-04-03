"""Tests para el modulo catalog."""

import pytest

from censos_peru import catalog


def test_list_censos_returns_dataframe():
    df = catalog.list_censos()
    assert len(df) > 0
    assert "id" in df.columns
    assert "anio" in df.columns


def test_list_censos_filter_by_tipo():
    df = catalog.list_censos(tipo="poblacion_vivienda")
    assert len(df) > 0
    assert all(df["tipo"] == "poblacion_vivienda")


def test_get_censo_valid():
    censo = catalog.get_censo("cpv-2017")
    assert censo["id"] == "cpv-2017"
    assert censo["anio"] == 2017


def test_get_censo_invalid():
    with pytest.raises(ValueError, match="no encontrado"):
        catalog.get_censo("censo-inexistente")


def test_catalog_has_all_types():
    df = catalog.list_censos()
    tipos = set(df["tipo"])
    assert "poblacion_vivienda" in tipos
    assert "agropecuario" in tipos


def test_catalog_sorted_by_year():
    df = catalog.list_censos()
    years = df["anio"].tolist()
    assert years == sorted(years)
