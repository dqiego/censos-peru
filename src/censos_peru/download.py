"""Descarga de microdatos censales desde INEI e IPUMS."""

from __future__ import annotations

import zipfile
from pathlib import Path
from typing import Optional

import requests
from tqdm import tqdm

from censos_peru.catalog import get_censo

DEFAULT_DATA_DIR = Path.home() / ".censos_peru" / "data"

# URLs conocidas del INEI (pueden cambiar, actualizar segun sea necesario)
INEI_URLS = {
    "cpv-1993": "http://iinei.inei.gob.pe/microdatos/Consulta_por_Encuesta.asp",
    "cpv-2007": "http://iinei.inei.gob.pe/microdatos/Consulta_por_Encuesta.asp",
    "cpv-2017": "http://iinei.inei.gob.pe/microdatos/Consulta_por_Encuesta.asp",
    "cenagro-2012": "http://iinei.inei.gob.pe/microdatos/Consulta_por_Encuesta.asp",
}

IPUMS_CENSOS = ["cpv-1940", "cpv-1961", "cpv-1972", "cpv-1981", "cpv-1993", "cpv-2007"]


def fetch(
    censo_id: str,
    output_dir: Optional[Path] = None,
    source: str = "auto",
) -> Path:
    """Descarga los microdatos de un censo.

    Args:
        censo_id: Identificador del censo (ej: 'cpv-2017').
        output_dir: Directorio de destino. Por defecto ~/.censos_peru/data/.
        source: 'inei', 'ipums', o 'auto' (elige la mejor fuente).

    Returns:
        Path al directorio con los datos descargados.
    """
    censo = get_censo(censo_id)
    if output_dir is None:
        output_dir = DEFAULT_DATA_DIR / censo_id
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    if source == "auto":
        if censo_id in INEI_URLS:
            source = "inei"
        elif censo_id in IPUMS_CENSOS:
            source = "ipums"
        else:
            raise ValueError(
                f"No hay fuente automatica para '{censo_id}'. "
                f"Nivel: {censo['nivel_descripcion']}. "
                f"Consulta docs/acceso_datos.md para opciones."
            )

    if source == "inei":
        return _fetch_inei(censo_id, output_dir)
    elif source == "ipums":
        return _fetch_ipums(censo_id, output_dir)
    else:
        raise ValueError(f"Fuente '{source}' no reconocida. Usa 'inei', 'ipums' o 'auto'.")


def _fetch_inei(censo_id: str, output_dir: Path) -> Path:
    """Descarga desde la plataforma de microdatos del INEI.

    Nota: La plataforma del INEI requiere navegacion manual para obtener
    los enlaces de descarga directa. Este metodo proporciona instrucciones.
    """
    print(f"=== Descarga desde INEI: {censo_id} ===")
    print()
    print("La plataforma de microdatos del INEI requiere acceso manual:")
    print(f"  1. Visita: {INEI_URLS.get(censo_id, 'http://iinei.inei.gob.pe/microdatos/')}")
    print("  2. Selecciona el censo correspondiente")
    print("  3. Descarga los archivos (SAV, CSV o DBF)")
    print(f"  4. Coloca los archivos descargados en: {output_dir}")
    print()
    print("Si tienes los archivos descargados, usa clean.process() para procesarlos.")
    return output_dir


def _fetch_ipums(censo_id: str, output_dir: Path) -> Path:
    """Instrucciones para obtener datos de IPUMS International.

    IPUMS requiere registro y aceptar terminos de uso, por lo que
    no podemos automatizar la descarga completamente.
    """
    print(f"=== Descarga desde IPUMS International: {censo_id} ===")
    print()
    print("IPUMS requiere registro gratuito y aceptar terminos de uso:")
    print("  1. Registrate en: https://international.ipums.org/international/")
    print("  2. Selecciona 'Peru' como pais")
    print(f"  3. Selecciona el censo: {censo_id.replace('cpv-', '')}")
    print("  4. Selecciona las variables deseadas")
    print("  5. Descarga en formato CSV o fixed-width")
    print(f"  6. Coloca los archivos en: {output_dir}")
    print()
    print("Nota: Las muestras de IPUMS son del 5-10% de la poblacion,")
    print("anonimizadas y estandarizadas internacionalmente.")
    return output_dir


def download_file(url: str, dest: Path, chunk_size: int = 8192) -> Path:
    """Descarga un archivo con barra de progreso.

    Args:
        url: URL del archivo.
        dest: Ruta de destino.
        chunk_size: Tamano de los chunks de descarga.

    Returns:
        Path al archivo descargado.
    """
    response = requests.get(url, stream=True)
    response.raise_for_status()
    total = int(response.headers.get("content-length", 0))

    with open(dest, "wb") as f, tqdm(total=total, unit="B", unit_scale=True) as bar:
        for chunk in response.iter_content(chunk_size=chunk_size):
            f.write(chunk)
            bar.update(len(chunk))

    return dest


def extract_zip(zip_path: Path, dest_dir: Path) -> Path:
    """Extrae un archivo ZIP.

    Args:
        zip_path: Ruta al archivo ZIP.
        dest_dir: Directorio de destino.

    Returns:
        Path al directorio con los archivos extraidos.
    """
    with zipfile.ZipFile(zip_path, "r") as z:
        z.extractall(dest_dir)
    return dest_dir


def list_sources(censo_id: str) -> dict:
    """Lista las fuentes disponibles para un censo.

    Args:
        censo_id: Identificador del censo.

    Returns:
        Diccionario con fuentes disponibles y sus URLs/instrucciones.
    """
    censo = get_censo(censo_id)
    sources = {}

    if censo_id in INEI_URLS:
        sources["inei"] = {
            "url": INEI_URLS[censo_id],
            "tipo": "microdatos_completos" if censo["nivel_disponibilidad"] == 1 else "verificar",
        }

    if censo_id in IPUMS_CENSOS:
        sources["ipums"] = {
            "url": "https://international.ipums.org/international/",
            "tipo": "muestra",
            "nota": "Requiere registro gratuito",
        }

    if not sources:
        sources["no_disponible"] = {
            "nota": f"Nivel de disponibilidad: {censo['nivel_descripcion']}",
            "accion": "Consulta docs/acceso_datos.md para solicitar datos",
        }

    return sources
