# =============================================================================
# censos-peru: Script de descarga de microdatos
# =============================================================================
#
# Descarga los datos censales desde Hugging Face y los guarda localmente.
#
# Requiere: install.packages(c("arrow", "jsonlite"))

source("leer_datos.R")

# Directorio de destino
DATA_DIR <- file.path(Sys.getenv("HOME"), ".censos_peru", "data")
dir.create(DATA_DIR, recursive = TRUE, showWarnings = FALSE)

#' Descarga un censo completo a disco
#'
#' @param censo_id Identificador del censo
#' @param tablas Tablas a descargar (NULL para todas las disponibles)
#' @param formatos Formatos a descargar ("parquet", "csv", o ambos)
#' @param destino Directorio de destino
descargar_censo <- function(censo_id,
                            tablas = c("personas", "viviendas", "hogares"),
                            formatos = "parquet",
                            destino = DATA_DIR) {

  dest_dir <- file.path(destino, censo_id)
  dir.create(dest_dir, recursive = TRUE, showWarnings = FALSE)

  for (tabla in tablas) {
    for (fmt in formatos) {
      message("Descargando ", censo_id, "/", tabla, ".", fmt, "...")
      tryCatch({
        df <- cargar_censo(censo_id, tabla = tabla, formato = fmt)

        if (fmt == "parquet") {
          out_path <- file.path(dest_dir, paste0(tabla, ".parquet"))
          write_parquet(df, out_path)
        } else {
          out_path <- file.path(dest_dir, paste0(tabla, ".csv"))
          write.csv(df, out_path, row.names = FALSE, fileEncoding = "UTF-8")
        }

        message("  Guardado: ", out_path, " (", nrow(df), " registros)")
      }, error = function(e) {
        message("  Error descargando ", tabla, ": ", e$message)
      })
    }
  }

  message("Descarga completada en: ", dest_dir)
  invisible(dest_dir)
}

# =============================================================================
# Ejemplo: descargar censos disponibles
# =============================================================================
if (FALSE) {
  # Descargar CPV 2017
  descargar_censo("cpv-2017")

  # Descargar CPV 2007 en parquet y csv
  descargar_censo("cpv-2007", formatos = c("parquet", "csv"))

  # Descargar solo personas del CPV 1993
  descargar_censo("cpv-1993", tablas = "personas")

  # Descargar CENAGRO 2012
  descargar_censo("cenagro-2012")
}
