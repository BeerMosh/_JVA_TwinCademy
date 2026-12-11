# Lección 04 · Temporizadores, contadores y flancos

> **Objetivo:** dominar los bloques estándar con los que se construye casi todo en un PLC (TON, TOF, TP, R_TRIG, F_TRIG, CTU y CTD) y evitar los dos errores que más fallos causan con ellos.
>
> **Curso:** TwinCAT 3 desde cero · **Duración:** unos 15 minutos · **Librería:** Tc2_Standard, que ya viene en todo proyecto PLC.

### 1. Son bloques de función: tienen memoria

`TON`, `CTU` o `R_TRIG` no son funciones sueltas: son **bloques de función** (FB). Cada uno que declaras es una **instancia** con su propia memoria: el tiempo que lleva contado, el valor del contador, el estado anterior de la señal.

```st
VAR
    tonAtasco  : TON;      // una instancia
    tonPuerta  : TON;      // otra instancia, con su propia memoria
END_VAR
```

Por eso **cada temporizador necesita su propia instancia**. Usar la misma en dos sitios mezcla sus tiempos.

### 2. Los tres temporizadores

| Bloque | Qué hace | Ejemplo típico |
|---|---|---|
| `TON` (retardo a la conexión) | `Q` se activa cuando `IN` lleva `PT` activo. Se desactiva al caer `IN` | Detectar un atasco: sensor tapado más de 5 s |
| `TOF` (retardo a la desconexión) | `Q` se activa con `IN` y se mantiene `PT` después de que `IN` caiga | Ventilador que sigue 30 s tras apagar el motor |
| `TP` (pulso) | Con el flanco de subida de `IN`, `Q` da un pulso de duración `PT`. No se reinicia mientras dura | Activar un expulsor 200 ms |

Los tres tienen la salida `ET`, el tiempo transcurrido, útil para mostrarlo en una pantalla.

```st
tonAtasco(IN := bSensorTapado, PT := T#5S);
bAlarmaAtasco := tonAtasco.Q;

tofVentilador(IN := bMotor, PT := T#30S);
bVentilador := tofVentilador.Q;

tpExpulsor(IN := bPiezaMala, PT := T#200MS);
bExpulsor := tpExpulsor.Q;
```

### 3. Error número 1: llamar al temporizador dentro de un IF

```st
// MAL: si bAuto pasa a FALSE, el TON deja de llamarse y se queda congelado
IF bAuto THEN
    tonAtasco(IN := bSensorTapado, PT := T#5S);
END_IF
```

Un temporizador solo se entera de lo que pasa **cuando se le llama**. Si deja de llamarse, su `Q` se queda como estaba, aunque la condición haya desaparecido.

```st
// BIEN: se llama en cada ciclo y la condición va en IN
tonAtasco(IN := bAuto AND bSensorTapado, PT := T#5S);
```

**Regla:** llama a los temporizadores y contadores en **todos los ciclos**, fuera de IF y CASE, y pon la condición en su entrada.

### 4. Flancos: R_TRIG y F_TRIG

Un **flanco** es el instante en que una señal cambia. `R_TRIG` detecta la subida (FALSE → TRUE) y `F_TRIG` la bajada. Su salida `Q` está activa **un único ciclo**.

```st
rtPieza(CLK := bSensorPieza);
IF rtPieza.Q THEN
    nPiezas := nPiezas + 1;   // una vez por pieza, no una vez por ciclo
END_IF
```

Sin el flanco, mientras la pieza tapa el sensor sumarías 1 en **cada ciclo**: con 10 ms de ciclo, 100 piezas por segundo.

> **Error número 2:** contar o conmutar con el nivel de una señal en vez de con su flanco. Si algo debe pasar "una vez cuando...", necesitas un flanco.

### 5. Contadores: CTU y CTD

| Bloque | Entradas | Salidas |
|---|---|---|
| `CTU` (cuenta hacia arriba) | `CU` cuenta en cada flanco de subida, `RESET` pone a 0, `PV` es el objetivo | `Q` = alcanzado el objetivo, `CV` = cuenta actual |
| `CTD` (cuenta hacia abajo) | `CD` resta en cada flanco, `LOAD` carga `PV` | `Q` = ha llegado a 0, `CV` |

```st
ctuCaja(CU := bSensorPieza, RESET := bCajaCambiada, PV := 10);
bCajaLlena := ctuCaja.Q;
```

Los contadores detectan el flanco por dentro: no hace falta un `R_TRIG` delante.

> En Tc2_Standard, `PV` y `CV` de CTU y CTD son de tipo `WORD` (hasta 65 535). Para totales grandes, usa tu propio contador `UDINT` con un `R_TRIG`, como en el apartado 4.

### 6. Ejemplo completo: detector de atasco con aviso intermitente

```st
PROGRAM PRG_Atasco
VAR
    bSensorTapado : BOOL;
    bRearme       : BOOL;
    bAtasco       : BOOL;      // memoria de la alarma
    bLuzAlarma    : BOOL;
    tonAtasco     : TON;
    tonIntermit   : TON;
    bIntermit     : BOOL;
    rtRearme      : R_TRIG;
END_VAR

// 1. Detectar: sensor tapado más de 5 s
tonAtasco(IN := bSensorTapado, PT := T#5S);
IF tonAtasco.Q THEN
    bAtasco := TRUE;           // queda memorizada aunque el sensor se libere
END_IF

// 2. Rearmar con el flanco del pulsador y solo si ya no hay atasco
rtRearme(CLK := bRearme);
IF rtRearme.Q AND NOT bSensorTapado THEN
    bAtasco := FALSE;
END_IF

// 3. Luz intermitente a 1 Hz mientras haya alarma
tonIntermit(IN := NOT tonIntermit.Q, PT := T#500MS);
IF tonIntermit.Q THEN
    bIntermit := NOT bIntermit;
END_IF
bLuzAlarma := bAtasco AND bIntermit;
```

### 7. Ejercicio: paletizado

Una cinta lleva cajas a un palé. Programa:

1. Contar las cajas con el sensor `bSensorCaja`. Al llegar a 12, el palé está lleno.
2. Con el palé lleno, dar un pulso de 2 s a `bEmpujador` para sacarlo.
3. Cuando termine el pulso, poner la cuenta a cero para el palé siguiente.
4. Llevar en `nPalesTotales : UDINT` el total de palés hechos.

<details>
<summary>Ver una solución</summary>

```st
PROGRAM PRG_Palet
VAR
    bSensorCaja  : BOOL;
    bEmpujador   : BOOL;
    nPalesTotales: UDINT;
    ctuCajas     : CTU;
    tpEmpujar    : TP;
    ftEmpujar    : F_TRIG;
END_VAR

ctuCajas(CU := bSensorCaja, RESET := ftEmpujar.Q, PV := 12);

tpEmpujar(IN := ctuCajas.Q, PT := T#2S);
bEmpujador := tpEmpujar.Q;

// Al acabar el pulso (flanco de bajada): palé fuera, cuenta a cero
ftEmpujar(CLK := tpEmpujar.Q);
IF ftEmpujar.Q THEN
    nPalesTotales := nPalesTotales + 1;
END_IF
```

`RESET` usa `ftEmpujar.Q` del ciclo anterior, porque `ftEmpujar` se llama después. Es un ciclo de retraso, sin efecto práctico. Si quieres que todo pase en el mismo ciclo, mueve la llamada a `ftEmpujar` antes del `CTU`.

</details>

### 8. Lo siguiente

En la lección 05 crearás tus propias funciones y bloques de función, para no repetir el mismo código en cada cinta.
