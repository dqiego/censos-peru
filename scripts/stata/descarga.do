* =============================================================================
* censos-peru: Script de descarga de microdatos para Stata
* =============================================================================
*
* Este script descarga los datos censales del Peru desde Hugging Face
* y los guarda en formato .dta para Stata.
*
* Requisitos:
*   - Stata 14 o superior
*   - Conexion a internet
*
* Nota: Stata no puede leer Parquet directamente. Las opciones son:
*   1. Descargar archivos CSV desde Hugging Face
*   2. Usar Python para convertir Parquet a DTA (recomendado)
*   3. Usar el paquete censos-peru de Python: export.to_stata()
*
* =============================================================================

* --- Configuracion -----------------------------------------------------------

* Directorio de destino (modificar segun tu sistema)
global datadir "~/censos_peru/data"
capture mkdir "$datadir"

* URL base de Hugging Face
global hf_base "https://huggingface.co/datasets/censos-peru"

* --- Opcion 1: Descargar CSV directamente ------------------------------------

* CPV 2017 - Personas
capture mkdir "$datadir/cpv-2017"
copy "$hf_base/cpv-2017/resolve/main/csv/personas.csv" ///
     "$datadir/cpv-2017/personas.csv", replace

import delimited "$datadir/cpv-2017/personas.csv", clear encoding("utf-8")
save "$datadir/cpv-2017/personas.dta", replace

* CPV 2017 - Viviendas
copy "$hf_base/cpv-2017/resolve/main/csv/viviendas.csv" ///
     "$datadir/cpv-2017/viviendas.csv", replace

import delimited "$datadir/cpv-2017/viviendas.csv", clear encoding("utf-8")
save "$datadir/cpv-2017/viviendas.dta", replace

* --- Opcion 2: Usar Python para convertir (recomendado) ----------------------

* Si tienes Python instalado, es mas eficiente convertir desde Parquet:
*
* En la terminal:
*   pip install censos-peru
*   python -c "
*     from censos_peru import catalog, export
*     df = catalog.load('cpv-2017', table='personas')
*     export.to_stata(df, 'personas_2017.dta')
*   "
*
* Luego en Stata:
*   use "personas_2017.dta", clear

* --- Opcion 3: Descargar multiples censos ------------------------------------

* Macro para descargar un censo
program define descargar_censo
    args censo_id tabla

    local dir "$datadir/`censo_id'"
    capture mkdir "`dir'"

    display "Descargando `censo_id'/`tabla'..."

    capture copy "$hf_base/`censo_id'/resolve/main/csv/`tabla'.csv" ///
         "`dir'/`tabla'.csv", replace

    if _rc == 0 {
        import delimited "`dir'/`tabla'.csv", clear encoding("utf-8")
        save "`dir'/`tabla'.dta", replace
        display "Guardado: `dir'/`tabla'.dta (" _N " registros)"
    }
    else {
        display "Error descargando `censo_id'/`tabla'"
    }
end

* Ejemplo: descargar varios censos
* descargar_censo "cpv-2017" "personas"
* descargar_censo "cpv-2007" "personas"
* descargar_censo "cpv-1993" "personas"
* descargar_censo "cenagro-2012" "personas"

display "Script de descarga completado."
