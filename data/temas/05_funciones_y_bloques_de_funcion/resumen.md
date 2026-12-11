# Resumen · Lección 05

## Puntos clave
- Tres tipos de POU: `PROGRAM` (una instancia), `FUNCTION` (sin memoria, devuelve un valor) y `FUNCTION_BLOCK` (plantilla con memoria, tantas instancias como quieras).
- Una función devuelve el resultado asignándolo a su propio nombre. No puede contener temporizadores ni contar.
- Interfaz de un FB: `VAR_INPUT` (recibe), `VAR_OUTPUT` (entrega), `VAR_IN_OUT` (variable externa por referencia), `VAR` (memoria interna).
- Al llamar: entradas con `:=`, salidas con `=>` o luego con `instancia.salida`.
- Equipos iguales → `ARRAY[1..n] OF FB_...` y un `FOR`.
- Llama a cada instancia en todos los ciclos. Un FB, un equipo. Sin globales dentro.

## Chuleta
| Necesito | Uso |
|---|---|
| Escalar, convertir, calcular | `FUNCTION` |
| Motor, cilindro, válvula, cinta | `FUNCTION_BLOCK` |
| Zona de máquina que llama a sus equipos | `PROGRAM` |
| Llamada a una función | `fPresion := F_Escalar(nBruto := nAI, fMin := 0.0, fMax := 10.0);` |
| Llamada a un FB | `fbBomba(bMarcha := bM, bContactor => bQ);` |
| Varios equipos iguales | `aCintas : ARRAY[1..3] OF FB_Motor;` |

```mermaid
flowchart LR
    MAIN --> PRG_Motores
    PRG_Motores --> fbBomba[fbBomba : FB_Motor]
    PRG_Motores --> c1[aCintas 1 : FB_Motor]
    PRG_Motores --> c2[aCintas 2 : FB_Motor]
    PRG_Motores --> c3[aCintas 3 : FB_Motor]
```
