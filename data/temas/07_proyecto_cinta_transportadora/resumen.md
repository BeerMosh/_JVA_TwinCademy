# Resumen · Lección 07 · Proyecto final

## Estructura del proyecto
| Carpeta | Contenido |
|---|---|
| DUTs | `E_EstadoCinta` (5 estados), `ST_AlarmasCinta` |
| GVLs | `GVL_IO` (solo hardware, `AT %I*` / `%Q*`), `GVL_Proceso` (señales limpias y `bSimulacion`) |
| POUs/IO | `PRG_IO_Leer` (con simulación de piezas), `PRG_IO_Escribir` |
| POUs/Equipos | `FB_Cinta` (máquina de estados, alarmas, contador) |
| POUs | `PRG_Cinta` (instancia y conexión), `MAIN` (solo llama) |

## Ideas clave del diseño
- Los contactos NC se invierten **una vez**, en `PRG_IO_Leer`. Después, TRUE siempre significa "está pasando".
- Las **alarmas se memorizan** y el rearme solo borra las que ya no tienen causa.
- Los **fallos se comprueban antes del CASE**; las **salidas se calculan después**, en un solo sitio.
- Los tiempos (`tAviso`, `tVaciado`, `tAtasco`) son entradas del FB con valor por defecto: se ajustan sin tocar el código.
- Un **plan de pruebas** escrito es parte del proyecto, igual que el código y los diagramas.

## Orden de MAIN
```st
PRG_IO_Leer();
PRG_Cinta();
PRG_IO_Escribir();
```

## Antes de la máquina real
1. Enlazar `GVL_IO` y comprobar entradas sin potencia.
2. `bSimulacion := FALSE` y repetir el plan de pruebas en vacío.
3. La seguridad real va por el circuito de seguridad.
4. Todo a Git.
