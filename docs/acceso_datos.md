# Acceso a datos no disponibles publicamente

Muchos censos historicos del Peru no tienen microdatos publicados en plataformas digitales. Este documento describe como solicitar acceso a esos datos y como contribuir si ya los tienes.

## Ley de Transparencia y Acceso a la Informacion Publica

La **Ley N 27806** garantiza el derecho de toda persona a solicitar informacion publica a cualquier entidad del Estado peruano. Los datos censales, al ser producidos con recursos publicos, estan sujetos a esta ley.

### Como hacer una solicitud

1. Redacta una solicitud dirigida al INEI (ver plantilla abajo)
2. Presentala por Mesa de Partes del INEI o por correo electronico
3. El INEI tiene 7 dias habiles para responder (prorrogable a 5 dias mas)
4. Si es denegada, puedes apelar ante el Tribunal de Transparencia

### Contacto INEI

- **Direccion**: Av. General Garzon 654-658, Jesus Maria, Lima
- **Telefono**: (01) 203-2640
- **Web**: https://www.inei.gob.pe/
- **Mesa de Partes Virtual**: https://www.inei.gob.pe/mesa-de-partes/

## Plantilla de solicitud

```
SOLICITUD DE ACCESO A INFORMACION PUBLICA
(Ley N 27806 - TUO aprobado por D.S. N 021-2019-JUS)

Senores
INSTITUTO NACIONAL DE ESTADISTICA E INFORMATICA - INEI

Yo, [NOMBRE COMPLETO], identificado/a con DNI/Pasaporte N [NUMERO],
con domicilio en [DIRECCION], correo electronico [EMAIL],
solicito acceso a la siguiente informacion:

INFORMACION SOLICITADA:
Microdatos (registros individuales anonimizados) del [NOMBRE DEL CENSO],
realizado en el anio [ANIO]. Especificamente:
- Base de datos de [personas/viviendas/hogares/unidades agropecuarias]
- Diccionario de variables (codebook)
- Manual del censista (si esta disponible)

FORMATO SOLICITADO:
Archivo digital en formato [CSV/SAV/DBF/cualquier formato disponible],
entregado por correo electronico o enlace de descarga.

FINALIDAD:
Investigacion academica sobre [TEMA]. Los datos seran utilizados
exclusivamente para fines de investigacion y se citara al INEI
como fuente.

Adjunto copia de mi documento de identidad.

Atentamente,

[NOMBRE]
[FECHA]
[FIRMA]
```

## Otras entidades a contactar

### Archivo General de la Nacion
- **Que pedir**: Documentos originales de censos del siglo XIX (1836, 1850, 1862, 1876)
- **Direccion**: Jr. Camana 125, Cercado de Lima
- **Web**: https://www.agn.gob.pe/

### Biblioteca Nacional del Peru
- **Que pedir**: Publicaciones impresas de censos historicos
- **Direccion**: Av. De la Poesia 160, San Borja, Lima
- **Web**: https://www.bnp.gob.pe/
- **Nota**: Los tomos del Censo de 1876 pueden estar en la Sala de Investigaciones

### Universidades

| Universidad | Contacto | Que pueden tener |
|-------------|----------|------------------|
| PUCP | CISEPA - cisepa@pucp.edu.pe | Bases de datos historicas, censos procesados |
| UNMSM | Biblioteca Central | Publicaciones censales impresas |
| UP | CIUP - ciup@up.edu.pe | Datos economicos procesados |
| UNI | Biblioteca Central | Censos economicos |

### Organismos internacionales

| Organizacion | Que pueden tener |
|-------------|------------------|
| CEPAL | Datos censales de America Latina (CELADE) |
| Banco Mundial | Microdatos de censos via su plataforma |
| UN Data | Tabulados censales estandarizados |

## Tracker de solicitudes

Mantenemos un registro publico de las solicitudes realizadas en [`docs/solicitudes_pendientes.md`](solicitudes_pendientes.md).

Si has hecho una solicitud o tienes datos que puedas compartir, abre un issue en el repositorio.

## Contribuir datos

Si tienes acceso a microdatos o tablas de censos que no estan en el repositorio:

1. Abre un issue describiendo que datos tienes
2. Indica la fuente original y las condiciones de uso
3. Verificaremos la calidad y los integraremos al repositorio
4. Te daremos credito como contribuidor

Datos especialmente buscados:
- Tabulados digitalizados del Censo de 1876
- Cualquier dato del Censo de 1836 o 1850
- Microdatos de censos economicos (1963, 1974)
- Microdatos de CENAGRO 1961 y 1972
