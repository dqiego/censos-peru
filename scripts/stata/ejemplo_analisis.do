* =============================================================================
* censos-peru: Ejemplo de analisis con datos del Censo 2017
* =============================================================================
*
* Este script muestra ejemplos basicos de analisis con los datos censales.
*
* Prerequisito: ejecutar descarga.do primero, o tener los archivos .dta
* =============================================================================

clear all
set more off

* --- Configuracion -----------------------------------------------------------

global datadir "~/censos_peru/data"

* --- 1. Cargar datos ---------------------------------------------------------

display "=== Cargando CPV 2017 - Personas ==="
use "$datadir/cpv-2017/personas.dta", clear

describe, short
display "Registros: " _N

* --- 2. Estadisticas descriptivas --------------------------------------------

display _newline "=== Estadisticas descriptivas ==="

* Nota: Ajustar nombres de variables segun el diccionario del censo.
* Los nombres a continuacion son ilustrativos.
* Consultar: docs/diccionarios/cpv_2017.md

* Distribucion por sexo (si la variable existe)
capture confirm variable sexo
if _rc == 0 {
    tabulate sexo
}

* Distribucion por edad
capture confirm variable edad
if _rc == 0 {
    summarize edad
    histogram edad, frequency title("Distribucion por edad - Peru 2017") ///
        xtitle("Edad") ytitle("Frecuencia") ///
        note("Fuente: INEI - XII Censo Nacional de Poblacion 2017")
}

* --- 3. Poblacion por departamento -------------------------------------------

display _newline "=== Poblacion por departamento ==="

capture confirm variable departamento
if _rc == 0 {
    * Contar poblacion por departamento
    preserve
    contract departamento, freq(poblacion)
    gsort -poblacion
    list in 1/10
    restore
}

* --- 4. Nivel educativo ------------------------------------------------------

display _newline "=== Nivel educativo ==="

capture confirm variable nivel_educativo
if _rc == 0 {
    tabulate nivel_educativo
    tabulate nivel_educativo sexo, row
}

* --- 5. Comparacion intercensal (si se tienen multiples censos) ---------------

display _newline "=== Comparacion intercensal ==="
display "Para comparar censos, cargar datos armonizados (prefijo h_)"
display "o usar las tablas de equivalencia en docs/armonizacion/"

* Ejemplo: si tienes 1993 y 2017 con variables armonizadas
* use "$datadir/cpv-1993/personas.dta", clear
* gen anio = 1993
* append using "$datadir/cpv-2017/personas.dta"
* replace anio = 2017 if missing(anio)
* tabulate h_educacion anio, col

display _newline "=== Analisis completado ==="
