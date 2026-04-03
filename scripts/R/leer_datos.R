# =============================================================================
# censos-peru: Funciones para leer datos censales desde Hugging Face
# =============================================================================

#' Requiere: install.packages(c("arrow", "jsonlite", "httr"))

library(arrow)
library(jsonlite)

# Ruta al catalogo local
CATALOG_PATH <- file.path(
  dirname(dirname(dirname(sys.frame(1)$ofile %||% "."))),
  "data", "catalog.json"
)

#' Lee el catalogo de censos disponibles
#'
#' @return data.frame con el inventario de censos
leer_catalogo <- function() {
  if (file.exists(CATALOG_PATH)) {
    cat <- fromJSON(CATALOG_PATH)
    return(as.data.frame(cat$censos))
  }

  # Si no hay catalogo local, intentar desde GitHub
  url <- "https://raw.githubusercontent.com/dqiego/censos-peru/main/data/catalog.json"
  cat <- fromJSON(url)
  as.data.frame(cat$censos)
}

#' Lista los censos disponibles
#'
#' @param tipo Filtrar por tipo (NULL para todos)
#' @return data.frame con censos
listar_censos <- function(tipo = NULL) {
  df <- leer_catalogo()
  if (!is.null(tipo)) {
    df <- df[df$tipo == tipo, ]
  }
  df[order(df$anio), c("id", "nombre", "anio", "tipo",
                        "nivel_disponibilidad", "nivel_descripcion")]
}

#' Carga un dataset censal desde Hugging Face
#'
#' @param censo_id Identificador del censo (ej: "cpv-2017")
#' @param tabla Nombre de la tabla ("personas", "viviendas", "hogares")
#' @param armonizado Si TRUE, carga la version armonizada
#' @param formato "parquet" o "csv"
#' @return data.frame con los datos
cargar_censo <- function(censo_id, tabla = "personas",
                         armonizado = FALSE, formato = "parquet") {

  cat <- leer_catalogo()
  censo <- cat[cat$id == censo_id, ]

  if (nrow(censo) == 0) {
    stop(paste("Censo no encontrado:", censo_id))
  }

  repo <- censo$huggingface_repo
  if (is.null(repo) || is.na(repo)) {
    stop(paste(
      "El censo", censo_id, "no tiene microdatos en Hugging Face.",
      "\nNivel:", censo$nivel_descripcion,
      "\nConsulta la ficha:", censo$ficha
    ))
  }

  subfolder <- ifelse(armonizado, "harmonized", "raw")
  ext <- ifelse(formato == "parquet", "parquet", "csv")

  url <- paste0(
    "https://huggingface.co/datasets/", repo,
    "/resolve/main/", subfolder, "/", tabla, ".", ext
  )

  message("Descargando: ", url)

  if (formato == "parquet") {
    # Descargar a archivo temporal y leer
    tmp <- tempfile(fileext = ".parquet")
    download.file(url, tmp, mode = "wb", quiet = TRUE)
    df <- read_parquet(tmp)
    unlink(tmp)
  } else {
    df <- read.csv(url, fileEncoding = "UTF-8")
  }

  message("Cargado: ", nrow(df), " registros, ", ncol(df), " variables")
  df
}

# =============================================================================
# Ejemplo de uso
# =============================================================================
if (FALSE) {
  # Ver censos disponibles
  listar_censos()

  # Solo censos de poblacion
  listar_censos(tipo = "poblacion_vivienda")

  # Cargar censo 2017
  personas <- cargar_censo("cpv-2017", tabla = "personas")
  head(personas)

  # Cargar version armonizada
  personas_h <- cargar_censo("cpv-2017", tabla = "personas", armonizado = TRUE)
}
