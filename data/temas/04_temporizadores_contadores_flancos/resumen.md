# Resumen · Lección 04

## Puntos clave
- Temporizadores, contadores y flancos son **bloques de función**: cada instancia tiene su propia memoria. Una instancia por uso.
- `TON` retrasa la activación, `TOF` retrasa la desactivación, `TP` da un pulso de duración fija.
- **Error 1:** llamar al bloque dentro de un IF. Si deja de llamarse, se congela. Llámalo en todos los ciclos y pon la condición en `IN`.
- `R_TRIG` y `F_TRIG` detectan subida y bajada; su `Q` dura **un ciclo**.
- **Error 2:** contar o conmutar con el nivel de la señal en vez de con su flanco.
- `CTU` y `CTD` detectan el flanco por dentro; su `PV` y `CV` son `WORD` (hasta 65 535). Para totales grandes, contador propio `UDINT` + `R_TRIG`.

## Chuleta
| Necesito | Uso |
|---|---|
| Algo pasa si una señal dura más de X | `TON` |
| Algo sigue X después de apagarse | `TOF` |
| Un pulso de X al detectar algo | `TP` |
| Hacer algo una sola vez cuando una señal se activa | `R_TRIG` |
| … cuando se desactiva | `F_TRIG` |
| Contar hasta un objetivo | `CTU` con `PV` |
| Intermitencia | `ton(IN := NOT ton.Q, PT := T#500MS)` y conmutar con `ton.Q` |
| Alarma memorizada | `IF ton.Q THEN bAlarma := TRUE; END_IF` + rearme con flanco |

## Patrón correcto
```st
tonAtasco(IN := bAuto AND bSensorTapado, PT := T#5S);   // siempre llamado
rtPieza(CLK := bSensorPieza);
IF rtPieza.Q THEN nPiezas := nPiezas + 1; END_IF          // una vez por pieza
```
