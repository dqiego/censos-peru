# Guia de Contribucion

Gracias por tu interes en contribuir a este proyecto. Las contribuciones de la comunidad academica e investigadora son fundamentales para hacer estos datos mas accesibles.

## Como contribuir

### Reportar errores o sugerencias

Abre un [issue](https://github.com/dqiego/censos-peru/issues) describiendo:

- El censo afectado
- La variable o tabla con el problema
- Una descripcion clara del error o la mejora sugerida

### Contribuir datos

Si tienes acceso a microdatos o tablas de censos que no estan en el repositorio:

1. Abre un issue describiendo que datos tienes
2. Indica la fuente y las condiciones de uso
3. Coordinaremos la mejor forma de integrarlos

Datos especialmente valiosos:

- Tablas digitalizadas de censos del siglo XIX (1836, 1850, 1862, 1876)
- Microdatos de censos economicos o agropecuarios antiguos
- Codebooks o manuales del censista originales

### Contribuir codigo

1. Haz fork del repositorio
2. Crea una rama: `git checkout -b mi-contribucion`
3. Instala en modo desarrollo: `pip install -e ".[dev]"`
4. Haz tus cambios
5. Ejecuta los tests: `pytest`
6. Abre un pull request

### Contribuir documentacion

- Correcciones a diccionarios de variables
- Traducciones (ingles, quechua, aymara)
- Fichas historicas de censos
- Nuevos notebooks de ejemplo

## Convenciones

### Nombres de archivos

- Censos de poblacion: `cpv_YYYY` (ej: `cpv_2017`)
- Censos agropecuarios: `cenagro_YYYY` (ej: `cenagro_2012`)
- Censos economicos: `cenec_YYYY` (ej: `cenec_2008`)

### Formato de datos

- Nombres de columnas en `snake_case` y en espanol
- Valores faltantes como `None`/`NA` (no como -1, 99, etc.)
- Encoding UTF-8
- Parquet como formato principal

### Estilo de codigo

- Python: seguir PEP 8
- R: seguir tidyverse style guide
- Stata: comentar ampliamente los do-files

## Codigo de conducta

Este proyecto sigue el [Contributor Covenant](https://www.contributor-covenant.org/es/version/2/0/code_of_conduct/).
Esperamos un ambiente respetuoso y colaborativo.

## Contacto

Para preguntas sobre contribuciones, abre un issue o contacta a d.quispeo@pucp.edu.pe.
