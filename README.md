# Censos del Peru

Repositorio abierto con microdatos, tablas agregadas y documentacion de **todos los censos realizados en la historia del Peru** (poblacion, vivienda, agropecuario, economico y comunitario).

El objetivo es facilitar el acceso a datos censales para investigadores, ofreciendo datos limpios, armonizados y en formatos modernos.

## Contenido

| Tipo | Censos | Datos disponibles |
|------|--------|-------------------|
| Poblacion y Vivienda | 1836, 1850, 1862, 1876, 1940, 1961, 1972, 1981, 1993, 2005, 2007, 2017 | Microdatos (1940+), tablas agregadas, fichas historicas |
| Agropecuario (CENAGRO) | 1961, 1972, 1994, 2012 | Microdatos (1994+), tabulados |
| Economico (CENEC) | 1963, 1974, 1993-94, 2008 | Verificando disponibilidad |
| Comunidades Indigenas | 1993, 2007, 2017 | Microdatos (2017), verificando anteriores |
| Universitario (CENAUN) | 2010 | Verificando disponibilidad |

> Para censos donde no existen microdatos publicos, el repositorio incluye fichas descriptivas, referencias bibliograficas y plantillas de solicitud de acceso a datos.

## Niveles de disponibilidad

Cada censo esta clasificado segun el nivel de datos que ofrecemos:

- **Nivel 1**: Microdatos completos (registros individuales)
- **Nivel 2**: Microdatos (muestra representativa, ej: IPUMS 5-10%)
- **Nivel 3**: Tablas agregadas (por departamento/provincia/distrito)
- **Nivel 4**: Solo referencia (ficha historica, bibliografia, contexto)

Consulta la ficha de cada censo en [`docs/censos/`](docs/censos/) para mas detalles.

## Datos

Los microdatos procesados estan alojados en **Hugging Face Datasets**:

```python
# Python
from datasets import load_dataset

# Censo de Poblacion y Vivienda 2017 - Personas
ds = load_dataset("censos-peru/cpv-2017", data_files="raw/personas.parquet")
```

```r
# R
library(arrow)

personas <- read_parquet("hf://datasets/censos-peru/cpv-2017/raw/personas.parquet")
```

```stata
* Stata (requiere descarga previa)
* Ver scripts/stata/ para instrucciones
```

### Formatos disponibles

| Formato | Uso recomendado |
|---------|----------------|
| Parquet | Analisis en Python/R (rapido, comprimido, con tipos) |
| CSV | Compatibilidad universal |
| DTA | Stata |

## Estructura del repositorio

```
censos-peru/
├── docs/
│   ├── censos/           # Ficha detallada de cada censo
│   ├── diccionarios/     # Diccionario de variables por censo
│   ├── armonizacion/     # Equivalencia de variables entre censos
│   ├── fuentes.md        # Fuentes originales
│   ├── metodologia.md    # Metodologia de limpieza y armonizacion
│   └── acceso_datos.md   # Como solicitar datos no disponibles
│
├── src/censos_peru/      # Paquete Python
├── scripts/R/            # Scripts para R
├── scripts/stata/        # Scripts para Stata
├── notebooks/            # Ejemplos de analisis
├── data/                 # Catalogo y metadatos
└── tests/
```

## Instalacion

```bash
pip install censos-peru
```

O para desarrollo:

```bash
git clone https://github.com/dqiego/censos-peru.git
cd censos-peru
pip install -e ".[dev]"
```

## Uso rapido

```python
import censos_peru as cp

# Ver censos disponibles
cp.catalog.list_censos()

# Descargar un censo
cp.download.fetch("cpv-2017")

# Cargar datos
df = cp.catalog.load("cpv-2017", table="personas")
```

## Armonizacion

El repositorio incluye una capa de variables armonizadas que permite comparar datos entre censos. Por ejemplo, la variable `educacion` esta estandarizada para ser comparable entre 1993, 2007 y 2017.

```python
# Cargar datos armonizados
df = cp.catalog.load("cpv-2017", table="personas", harmonized=True)
```

Consulta [`docs/armonizacion/`](docs/armonizacion/) para ver las tablas de equivalencia.

## Datos no disponibles

Para censos cuyos microdatos no son publicos, proveemos:

- Plantillas de solicitud de acceso (Ley de Transparencia N 27806)
- Directorio de entidades (INEI, Archivo General de la Nacion, Biblioteca Nacional, universidades)
- Tracker publico de solicitudes realizadas

Ver [`docs/acceso_datos.md`](docs/acceso_datos.md) para mas detalles.

## Contribuir

Las contribuciones son bienvenidas. En particular:

- Digitalizacion de tablas de censos antiguos
- Correccion de diccionarios de variables
- Nuevos scripts de analisis
- Datos de censos que no esten disponibles publicamente

Ver [`CONTRIBUTING.md`](CONTRIBUTING.md) para la guia de contribucion.

## Fuentes

- [INEI - Microdatos](http://iinei.inei.gob.pe/microdatos/)
- [IPUMS International](https://international.ipums.org/international/)
- [INEI - Censos Nacionales](https://www.inei.gob.pe/)

## Citar

Si usas estos datos en tu investigacion, por favor cita:

```bibtex
@misc{censos_peru,
  title={Censos del Peru: Repositorio de Microdatos Censales},
  author={Quispe Ortogorin, Diego},
  year={2026},
  url={https://github.com/dqiego/censos-peru}
}
```

## Licencia

- **Codigo**: MIT License
- **Datos procesados**: CC-BY 4.0
- **Datos originales**: Sujetos a los terminos del INEI e IPUMS
