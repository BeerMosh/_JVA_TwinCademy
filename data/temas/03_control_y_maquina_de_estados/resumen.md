# Resumen · Lección 03

## Puntos clave
- `IF ... ELSIF ... ELSE ... END_IF` decide; `CASE ... OF ... END_CASE` elige entre muchos valores (admite listas `1, 2` y rangos `3..9`).
- `FOR` recorre arrays; `WHILE` y `REPEAT` repiten con condición. **Nunca se espera una entrada dentro de un bucle**: las entradas solo cambian entre ciclos.
- Una **máquina de estados** guarda el paso actual en una variable (mejor una enumeración) y un `CASE` ejecuta solo lo de ese paso.
- Diseña primero el diagrama de estados (Mermaid `stateDiagram-v2`) y después programa.
- Reglas: fallos fuera del CASE y con prioridad, salidas escritas en un solo sitio a partir del estado, estados pequeños.
- La emergencia real la protege el circuito de seguridad (TwinSAFE o cableado), no el PLC estándar.

## Esqueleto de máquina de estados
```st
IF hayFallo THEN eEstado := E_Estado.FALLO; END_IF

CASE eEstado OF
    E_Estado.PARADA:     IF bMarcha THEN eEstado := E_Estado.MARCHA; END_IF
    E_Estado.MARCHA:     IF bParo THEN eEstado := E_Estado.PARADA; END_IF
    E_Estado.FALLO:      IF bRearme AND NOT hayFallo THEN eEstado := E_Estado.PARADA; END_IF
END_CASE

bMotor := eEstado = E_Estado.MARCHA;   // salidas en un solo sitio
```

## Diagrama de la cinta
```mermaid
stateDiagram-v2
    [*] --> PARADA
    PARADA --> ARRANCANDO: marcha
    ARRANCANDO --> MARCHA: 3 s
    MARCHA --> PARADA: paro
    MARCHA --> FALLO: seta o térmico
    FALLO --> PARADA: rearme
```
