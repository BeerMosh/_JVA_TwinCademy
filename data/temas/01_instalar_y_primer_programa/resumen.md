# Resumen · Lección 01

## Puntos clave
- **XAE** es el entorno de programación y **XAR** el runtime que ejecuta el PLC. Para aprender, los dos pueden estar en el mismo PC.
- El proyecto se crea con **TwinCAT XAE Project (XML format)** y el PLC con **Add New Item → Standard PLC Project**.
- Un PLC ejecuta el programa **cíclicamente**: lee entradas, ejecuta MAIN y escribe salidas. La **PlcTask** lo hace cada 10 ms por defecto.
- Nada "espera" dentro del código: para medir tiempo se usan temporizadores como `TON`.
- Para ejecutar en tu PC: destino **Local**, **Activate Configuration**, licencia de prueba de 7 días, **Run Mode**, **Login** y **Start**.

## Chuleta
| Concepto | Dónde / cómo |
|---|---|
| Crear proyecto | File → New → Project → TwinCAT XAE Project (XML format) |
| Añadir PLC | PLC → Add New Item → Standard PLC Project |
| Ciclo por defecto | PlcTask, 10 ms |
| Temporizador a la conexión | `TON`: entradas `IN`, `PT`; salidas `Q`, `ET` |
| Literal de tiempo | `T#500MS`, `T#2S`, `T#1M30S` |
| Licencia para practicar | Prueba de 7 días, se puede volver a generar |
| Cambiar un valor una vez | Write values (Ctrl+F7) |
| Mantener un valor fijo | Force values |
| Parar en una línea | Breakpoint (F9) |

## Patrón de la lección: pulso periódico
```st
tonParpadeo(IN := NOT tonParpadeo.Q, PT := T#500MS);
IF tonParpadeo.Q THEN
    bLuz := NOT bLuz;
END_IF
```
