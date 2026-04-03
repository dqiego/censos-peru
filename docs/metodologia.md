# Metodologia

## Principios

1. **Transparencia**: Cada transformacion esta documentada y es reproducible
2. **Fidelidad**: Los datos crudos se preservan sin modificar; las transformaciones se aplican en capas separadas
3. **Accesibilidad**: Multiples formatos y lenguajes para llegar a la mayor cantidad de investigadores

## Pipeline de procesamiento

```
Fuente original (INEI/IPUMS)
    |
    v
[1] Descarga (download.py)
    |
    v
[2] Limpieza (clean.py)
    - Deteccion de formato (SAV, CSV, DBF, etc.)
    - Correccion de encoding (Latin-1 -> UTF-8)
    - Estandarizacion de nombres de columnas (snake_case)
    - Limpieza de valores faltantes (99, 999 -> NA)
    - Eliminacion de espacios en blanco
    |
    v
[3] Exportacion (export.py)
    - Parquet (formato principal)
    - CSV (compatibilidad universal)
    - DTA (Stata)
    |
    v
[4] Armonizacion (harmonize.py)  [capa opcional]
    - Mapeo de variables entre censos
    - Columnas armonizadas con prefijo h_
    |
    v
[5] Publicacion en Hugging Face
```

## Limpieza de datos

### Nombres de columnas

- Se convierten a `snake_case`
- Se eliminan caracteres especiales
- Se preserva el idioma original (espanol)

### Valores faltantes

Los censos del INEI usan distintos codigos para valores faltantes:

| Codigo | Significado |
|--------|-------------|
| 99, 999, 9999 | No especificado / No aplica |
| 98, 998 | No sabe |
| -1, -2 | Sin informacion |
| Blanco | No respondio |

Todos se convierten a `NA`/`None` en los datos limpios.

**Criterio**: Solo se reemplaza un valor numerico si es el maximo o penultimo maximo de la variable, para evitar falsos positivos.

### Encoding

Los archivos originales del INEI suelen estar en Latin-1 o CP1252. Se convierten a UTF-8.

## Armonizacion

### Objetivo

Permitir comparaciones entre censos creando variables estandarizadas.

### Metodo

1. Se identifican variables conceptualmente equivalentes entre censos
2. Se crea una tabla de equivalencia (mapeo) de valores
3. Se genera una nueva columna con prefijo `h_` (ej: `h_educacion`)
4. Los valores originales se preservan intactos

### Variables armonizadas (version 0.1)

| Variable | Censos | Descripcion |
|----------|--------|-------------|
| `h_sexo` | 1940-2017 | Sexo (hombre/mujer) |
| `h_educacion` | 1993-2017 | Nivel educativo alcanzado |

Se agregaran mas variables en versiones futuras:
- Edad, estado civil, lengua materna
- Material de vivienda, servicios basicos
- Actividad economica, ocupacion

### Limitaciones

- Las categorias no son identicas entre censos; la armonizacion implica cierta perdida de granularidad
- Las muestras de IPUMS (1940-1981) no son comparables directamente con los censos completos (1993+)
- Cambios en definiciones del INEI entre censos pueden afectar la comparabilidad

## Niveles de disponibilidad

| Nivel | Descripcion | Que ofrecemos |
|-------|-------------|---------------|
| 1 | Microdatos completos | Datos individuales en Parquet/CSV/DTA + armonizacion |
| 2 | Microdatos (muestra) | Muestra IPUMS en Parquet/CSV/DTA + armonizacion |
| 3 | Tablas agregadas | Tabulados digitalizados por departamento/provincia |
| 4 | Solo referencia | Ficha historica, bibliografia, contexto |

## Control de calidad

Para cada censo procesado se verifica:

- [ ] Conteo total de registros coincide con cifras oficiales del INEI
- [ ] Distribucion por departamento es consistente
- [ ] Distribucion por sexo es aproximadamente 50/50
- [ ] No hay duplicados inesperados
- [ ] Todas las variables del diccionario estan presentes
