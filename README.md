# NOMBRE-APP — una línea con lo que hace

**Versión vigente:** ver `VERSION`. **Nivel:** L / T (borrar el que no aplique).

## Para qué sirve y para qué no
...

## Uso
1. Descargar el paquete de la última *release*, o abrir `D:\Dropbox\0_SOFTWARE\00_APPS_IA\NOMBRE-APP\vigente\`.
2. Abrir `NOMBRE-APP.html` y pulsar «Cargar ejemplo».

## Estructura
| Ruta | Contenido |
|---|---|
| `app/src/` | Código fuente |
| `app/build.py` | Ensambla `app/dist/NOMBRE-APP.html` en un solo archivo e inyecta versión, commit y fecha |
| `examples/` | Ejemplos con cabecera `app`, `app_version`, `esquema` y su resultado esperado |
| `tests/` | Regresión y validación con casos publicados (nivel T) |
| `docs/manual/` | Manual con el índice común (7 apartados) |
| `docs/decisiones/` | ADR: una decisión técnica por archivo |
| `docs/usos.md` | Registro de usos reales |
| `normativa/MANIFIESTO.md` | Normas aplicadas, ruta en `0_BIBLIOTECA` y SHA-256 (nivel T) |
| `PENDIENTES.md` | Limitaciones y dudas abiertas |

## Publicar una versión
Seguir `METODOLOGIA.md` del repositorio `PacoQuintilla/apps-indice` y la lista de cierre del pull request.

## Conocimiento asociado (Crisol)
Fichas PRY/HER/MET/CRI/LEC/CAS: ...
