# =============================================================================
# censos-peru: Ejemplo de analisis con datos censales
# =============================================================================
#
# Este script muestra como cargar y analizar datos del Censo 2017
# usando las funciones del repositorio.
#
# Requiere: install.packages(c("arrow", "jsonlite", "dplyr", "ggplot2"))

library(dplyr)
library(ggplot2)

# Cargar funciones de lectura
source("leer_datos.R")

# ---- 1. Explorar el catalogo ------------------------------------------------

cat("=== Censos disponibles ===\n")
censos <- listar_censos()
print(censos)

# ---- 2. Cargar datos del CPV 2017 -------------------------------------------

cat("\n=== Cargando CPV 2017 - Personas ===\n")
personas <- cargar_censo("cpv-2017", tabla = "personas")

cat("Dimensiones:", nrow(personas), "filas x", ncol(personas), "columnas\n")
cat("Variables:", paste(names(personas)[1:10], collapse = ", "), "...\n")

# ---- 3. Analisis basico: Poblacion por departamento --------------------------

cat("\n=== Poblacion por departamento ===\n")

# Nota: ajustar el nombre de la columna segun el diccionario de variables
# del censo 2017 (ver docs/diccionarios/cpv_2017.md)
# Ejemplo con nombres hipoteticos:
if ("departamento" %in% names(personas)) {
  pob_depto <- personas %>%
    count(departamento, name = "poblacion") %>%
    arrange(desc(poblacion))

  print(head(pob_depto, 10))

  # Grafico
  p <- ggplot(pob_depto %>% head(15),
              aes(x = reorder(departamento, poblacion), y = poblacion)) +
    geom_col(fill = "steelblue") +
    coord_flip() +
    labs(
      title = "Poblacion por departamento - Censo 2017",
      x = NULL,
      y = "Poblacion",
      caption = "Fuente: INEI - XII Censo Nacional de Poblacion 2017"
    ) +
    theme_minimal()

  print(p)
}

# ---- 4. Distribucion por sexo y edad ----------------------------------------

cat("\n=== Distribucion por sexo ===\n")

if (all(c("sexo", "edad") %in% names(personas))) {
  # Piramide poblacional
  piramide <- personas %>%
    mutate(grupo_edad = cut(edad,
      breaks = seq(0, 100, by = 5),
      right = FALSE,
      labels = paste(seq(0, 95, by = 5), seq(4, 99, by = 5), sep = "-")
    )) %>%
    count(grupo_edad, sexo) %>%
    mutate(n = ifelse(sexo == 1, -n, n))  # Hombres a la izquierda

  p2 <- ggplot(piramide, aes(x = grupo_edad, y = n, fill = factor(sexo))) +
    geom_col() +
    coord_flip() +
    labs(
      title = "Piramide poblacional - Peru 2017",
      x = "Grupo de edad",
      y = "Poblacion",
      fill = "Sexo",
      caption = "Fuente: INEI - XII Censo Nacional de Poblacion 2017"
    ) +
    scale_fill_manual(values = c("1" = "steelblue", "2" = "coral"),
                      labels = c("1" = "Hombre", "2" = "Mujer")) +
    theme_minimal()

  print(p2)
}

cat("\n=== Analisis completado ===\n")
