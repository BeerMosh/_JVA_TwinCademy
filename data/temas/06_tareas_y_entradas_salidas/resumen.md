# Resumen · Lección 06

## Puntos clave
- Una **tarea** ejecuta programas periódicamente. Se define por su tiempo de ciclo (en ticks del tiempo base) y su prioridad (**número más bajo = más prioridad**).
- Con la PlcTask de 10 ms basta para casi todo. Añade una tarea rápida (poco código) o una lenta (registros, comunicaciones) solo si hace falta.
- Cada variable la escribe **una sola tarea**. Vigila los excesos de ciclo y la carga en SYSTEM → Real-Time.
- Las E/S se declaran con `AT %I*` (entradas) y `AT %Q*` (salidas) y se **enlazan** a los canales de los terminales; el enlace se guarda en el proyecto, no en el código.
- Con hardware: I/O → Devices → **Scan**, y después **Linked to...** en cada variable.
- Pulsadores de paro y setas suelen ser **NC**: llegan TRUE cuando no están pulsados.
- Usa una **capa de E/S** (`PRG_IO`): separa hardware y lógica, centraliza inversiones y permite **simular**.
- Orden en MAIN: leer E/S → lógica → escribir E/S.

## Chuleta
| Necesito | Uso |
|---|---|
| Entrada digital | `bDI_Sensor AT %I* : BOOL;` |
| Salida digital | `bDO_Motor AT %Q* : BOOL;` |
| Entrada analógica | `nAI_Presion AT %I* : INT;` y `F_Escalar` (lección 05) |
| Nueva tarea | SYSTEM → Tasks → Add New Item |
| Usarla en el PLC | Proyecto PLC → Add → Referenced Task, y arrastrar el programa |
| Buscar terminales | I/O → Devices → Scan |
| Enlazar | Variable → Linked to... / canal → Change Link |

```mermaid
flowchart LR
    HW[Terminales EtherCAT] --> IO1[PRG_IO lectura]
    IO1 --> L[Lógica: PRG_Cinta y FB]
    L --> IO2[PRG_IO escritura]
    IO2 --> HW
    SIM[Modo simulación] -.-> IO1
```
