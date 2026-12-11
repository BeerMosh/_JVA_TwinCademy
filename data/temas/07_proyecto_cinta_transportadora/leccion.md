# Lección 07 · Proyecto final: cinta transportadora completa

> **Objetivo:** juntar todo el curso en un proyecto con estructura profesional: capa de E/S con simulación, un FB con máquina de estados, alarmas memorizadas, contador de piezas y un plan de pruebas. Funciona en tu PC y está listo para enlazar a hardware real.
>
> **Curso:** TwinCAT 3 desde cero · **Duración:** unos 20 minutos · **Usa:** todo lo visto en las lecciones 01 a 06.

### 1. Qué tiene que hacer la cinta

| Función | Detalle |
|---|---|
| Arranque | Con **marcha**: bocina 3 s y después motor en marcha |
| Paro | Con **paro**: motor 2 s más para vaciar la cinta y luego parada |
| Piezas | Contar las piezas que pasan por el sensor mientras la cinta se mueve |
| Atasco | Sensor tapado más de 5 s con la cinta en marcha = alarma |
| Seguridad | **Seta** o **térmico** = fallo inmediato y motor parado |
| Alarmas | Se memorizan, se ven con una luz intermitente y se borran con **rearme** cuando la causa ha desaparecido |
| Simulación | Un interruptor permite probarlo todo sin hardware; en simulación, las piezas pasan solas |

### 2. Arquitectura

```mermaid
flowchart LR
    HW[GVL_IO: variables AT %I* y %Q*] --> L[PRG_IO_Leer]
    SIM[Simulación: piezas y pulsadores] --> L
    L --> P[GVL_Proceso: señales limpias]
    P --> C[PRG_Cinta con fbCinta : FB_Cinta]
    C --> P
    P --> E[PRG_IO_Escribir]
    E --> HW
```

MAIN solo llama, en este orden: `PRG_IO_Leer(); PRG_Cinta(); PRG_IO_Escribir();`

### 3. Estados de la cinta

```mermaid
stateDiagram-v2
    [*] --> PARADA
    PARADA --> ARRANCANDO: marcha
    ARRANCANDO --> PARADA: paro
    ARRANCANDO --> MARCHA: bocina 3 s
    MARCHA --> PARANDO: paro
    PARANDO --> PARADA: vaciado 2 s
    ARRANCANDO --> FALLO: alarma
    MARCHA --> FALLO: alarma
    PARANDO --> FALLO: alarma
    FALLO --> PARADA: rearme sin causa
```

### 4. Tipos (carpeta DUTs)

```st
{attribute 'qualified_only'}
{attribute 'strict'}
TYPE E_EstadoCinta :
(
    PARADA     := 0,
    ARRANCANDO := 1,
    MARCHA     := 2,
    PARANDO    := 3,
    FALLO      := 4
);
END_TYPE
```

```st
TYPE ST_AlarmasCinta :
STRUCT
    bSeta    : BOOL;
    bTermico : BOOL;
    bAtasco  : BOOL;
END_STRUCT
END_TYPE
```

### 5. Variables globales (carpeta GVLs)

```st
// GVL_IO: solo hardware. Se enlaza con los terminales.
{attribute 'qualified_only'}
VAR_GLOBAL
    bDI_Marcha      AT %I* : BOOL;   // NA
    bDI_Paro        AT %I* : BOOL;   // NC: TRUE = no pulsado
    bDI_Seta        AT %I* : BOOL;   // NC: TRUE = no pulsada
    bDI_Termico     AT %I* : BOOL;   // NC: TRUE = térmico bien
    bDI_Rearme      AT %I* : BOOL;   // NA
    bDI_SensorPieza AT %I* : BOOL;
    bDO_Motor       AT %Q* : BOOL;
    bDO_Bocina      AT %Q* : BOOL;
    bDO_LuzFallo    AT %Q* : BOOL;
END_VAR
```

```st
// GVL_Proceso: señales con sentido de proceso. TRUE = "está pasando".
{attribute 'qualified_only'}
VAR_GLOBAL
    bSimulacion  : BOOL := TRUE;   // FALSE con la máquina real
    // Entradas de proceso
    bMarcha, bParo, bSeta, bTermico, bRearme, bSensorPieza : BOOL;
    // Salidas de proceso
    bMotor, bBocina, bLuzFallo : BOOL;
END_VAR
```

### 6. Capa de E/S con simulación (carpeta POUs/IO)

```st
PROGRAM PRG_IO_Leer
VAR_INPUT
    // Simulación: se manejan con Write values
    bSimMarcha, bSimParo, bSimSeta, bSimTermico, bSimRearme : BOOL;
    bSimAtasco : BOOL;        // TRUE = tapa el sensor
END_VAR
VAR
    tonSimPieza : TON;
    tpSimPieza  : TP;
END_VAR

IF GVL_Proceso.bSimulacion THEN
    GVL_Proceso.bMarcha  := bSimMarcha;
    GVL_Proceso.bParo    := bSimParo;
    GVL_Proceso.bSeta    := bSimSeta;
    GVL_Proceso.bTermico := bSimTermico;
    GVL_Proceso.bRearme  := bSimRearme;
    // Con el motor en marcha pasa una pieza cada 2 s (pulso de 300 ms)
    tonSimPieza(IN := GVL_Proceso.bMotor AND NOT tonSimPieza.Q, PT := T#2S);
    tpSimPieza(IN := tonSimPieza.Q, PT := T#300MS);
    GVL_Proceso.bSensorPieza := tpSimPieza.Q OR bSimAtasco;
ELSE
    GVL_Proceso.bMarcha      := GVL_IO.bDI_Marcha;
    GVL_Proceso.bParo        := NOT GVL_IO.bDI_Paro;      // NC invertidos aquí
    GVL_Proceso.bSeta        := NOT GVL_IO.bDI_Seta;
    GVL_Proceso.bTermico     := NOT GVL_IO.bDI_Termico;
    GVL_Proceso.bRearme      := GVL_IO.bDI_Rearme;
    GVL_Proceso.bSensorPieza := GVL_IO.bDI_SensorPieza;
END_IF
```

```st
PROGRAM PRG_IO_Escribir

GVL_IO.bDO_Motor    := GVL_Proceso.bMotor;
GVL_IO.bDO_Bocina   := GVL_Proceso.bBocina;
GVL_IO.bDO_LuzFallo := GVL_Proceso.bLuzFallo;
```

### 7. El bloque de la cinta (carpeta POUs/Equipos)

```st
FUNCTION_BLOCK FB_Cinta
VAR_INPUT
    bMarcha, bParo, bRearme : BOOL;
    bSeta, bTermico         : BOOL;    // TRUE = activo (fallo)
    bSensorPieza            : BOOL;
    tAviso   : TIME := T#3S;
    tVaciado : TIME := T#2S;
    tAtasco  : TIME := T#5S;
END_VAR
VAR_OUTPUT
    eEstado      : E_EstadoCinta;
    bMotor       : BOOL;
    bBocina      : BOOL;
    bLuzFallo    : BOOL;
    stAlarmas    : ST_AlarmasCinta;
    nPiezas      : UDINT;
END_VAR
VAR
    tonAviso, tonVaciado, tonAtasco, tonIntermit : TON;
    rtPieza, rtRearme : R_TRIG;
    bIntermit, bHayFallo : BOOL;
END_VAR

// 1. Flancos y detección de atasco
rtPieza(CLK := bSensorPieza);
rtRearme(CLK := bRearme);
tonAtasco(IN := bSensorPieza AND eEstado = E_EstadoCinta.MARCHA, PT := tAtasco);

// 2. Alarmas: se memorizan y el rearme solo borra las que ya no tienen causa
IF bSeta THEN stAlarmas.bSeta := TRUE; END_IF
IF bTermico THEN stAlarmas.bTermico := TRUE; END_IF
IF tonAtasco.Q THEN stAlarmas.bAtasco := TRUE; END_IF
IF rtRearme.Q THEN
    stAlarmas.bSeta    := bSeta;
    stAlarmas.bTermico := bTermico;
    stAlarmas.bAtasco  := bSensorPieza;
END_IF
bHayFallo := stAlarmas.bSeta OR stAlarmas.bTermico OR stAlarmas.bAtasco;

// 3. Máquina de estados
IF bHayFallo THEN
    eEstado := E_EstadoCinta.FALLO;
END_IF

CASE eEstado OF
    E_EstadoCinta.PARADA:
        IF bMarcha AND NOT bParo THEN
            eEstado := E_EstadoCinta.ARRANCANDO;
        END_IF

    E_EstadoCinta.ARRANCANDO:
        IF bParo THEN
            eEstado := E_EstadoCinta.PARADA;
        ELSIF tonAviso.Q THEN
            eEstado := E_EstadoCinta.MARCHA;
        END_IF

    E_EstadoCinta.MARCHA:
        IF rtPieza.Q THEN
            nPiezas := nPiezas + 1;
        END_IF
        IF bParo THEN
            eEstado := E_EstadoCinta.PARANDO;
        END_IF

    E_EstadoCinta.PARANDO:
        IF rtPieza.Q THEN
            nPiezas := nPiezas + 1;
        END_IF
        IF tonVaciado.Q THEN
            eEstado := E_EstadoCinta.PARADA;
        END_IF

    E_EstadoCinta.FALLO:
        IF NOT bHayFallo THEN
            eEstado := E_EstadoCinta.PARADA;
        END_IF
END_CASE

// 4. Temporizadores de estado y salidas, en un solo sitio
tonAviso(IN := eEstado = E_EstadoCinta.ARRANCANDO, PT := tAviso);
tonVaciado(IN := eEstado = E_EstadoCinta.PARANDO, PT := tVaciado);
tonIntermit(IN := NOT tonIntermit.Q, PT := T#500MS);
IF tonIntermit.Q THEN
    bIntermit := NOT bIntermit;
END_IF

bMotor    := eEstado = E_EstadoCinta.MARCHA OR eEstado = E_EstadoCinta.PARANDO;
bBocina   := eEstado = E_EstadoCinta.ARRANCANDO;
bLuzFallo := eEstado = E_EstadoCinta.FALLO AND bIntermit;
```

### 8. El programa de la cinta y MAIN

```st
PROGRAM PRG_Cinta
VAR
    fbCinta : FB_Cinta;
END_VAR

fbCinta(
    bMarcha      := GVL_Proceso.bMarcha,
    bParo        := GVL_Proceso.bParo,
    bRearme      := GVL_Proceso.bRearme,
    bSeta        := GVL_Proceso.bSeta,
    bTermico     := GVL_Proceso.bTermico,
    bSensorPieza := GVL_Proceso.bSensorPieza,
    bMotor       => GVL_Proceso.bMotor,
    bBocina      => GVL_Proceso.bBocina,
    bLuzFallo    => GVL_Proceso.bLuzFallo);
```

```st
PROGRAM MAIN

PRG_IO_Leer();
PRG_Cinta();
PRG_IO_Escribir();
```

### 9. Plan de pruebas

Un proyecto no está terminado hasta que se prueba. Con `bSimulacion := TRUE`, comprueba cada punto con **Write values** sobre las variables `bSim...` de `PRG_IO_Leer`, y marca los que pasen:

- [ ] Marcha → la bocina suena 3 s → el motor arranca.
- [ ] Paro durante la bocina → vuelve a PARADA sin arrancar el motor.
- [ ] En marcha, `nPiezas` sube una vez cada 2 s.
- [ ] Paro en marcha → el motor sigue 2 s y para.
- [ ] Seta en cualquier estado → FALLO, motor parado, luz intermitente.
- [ ] Rearme con la seta aún pulsada → sigue en FALLO.
- [ ] Soltar seta y rearmar → PARADA.
- [ ] `bSimAtasco` en marcha más de 5 s → FALLO con `stAlarmas.bAtasco`.
- [ ] Térmico → FALLO con `stAlarmas.bTermico`.
- [ ] Marcha y paro pulsados a la vez → no arranca.

### 10. Antes de conectarlo a una máquina real

1. Enlaza cada variable de `GVL_IO` con su canal (lección 06) y comprueba el cableado **con la máquina sin energía de potencia**, mirando cada entrada en vista online.
2. Pon `bSimulacion := FALSE` y vuelve a pasar el plan de pruebas, primero en vacío.
3. Recuerda: la seta debe cortar la energía por el **circuito de seguridad**. El programa solo informa.
4. Guarda el proyecto en **Git**: código, diagramas Mermaid y este plan de pruebas juntos.

### 11. Retos para seguir practicando

- Convertir `nPiezas` en un total persistente que no se pierda al reiniciar.
- Añadir un modo manual con pulsador de impulsos (el motor solo gira mientras se pulsa).
- Gestionar tres cintas en serie con un array de `FB_Cinta`: cada una solo arranca si la siguiente está en marcha.

### 12. Enhorabuena

Has terminado **TwinCAT 3 desde cero**. Ya sabes instalar TwinCAT, programar en ST, diseñar máquinas de estados, crear tus propios bloques, organizar tareas y E/S, y probar un proyecto completo en simulación.

El siguiente curso, **Structured Text práctico**, entra en profundidad en la programación orientada a objetos, la gestión de alarmas profesional y los patrones de diseño de una máquina real.
