# Lección 06 · Tareas y entradas/salidas

> **Objetivo:** entender cómo TwinCAT reparte el tiempo entre tareas, y cómo se conectan las variables del programa con los sensores y actuadores reales, preparando el proyecto para simular sin hardware.
>
> **Curso:** TwinCAT 3 desde cero · **Duración:** unos 15 minutos · **Partimos de:** los FB de la lección 05.

### 1. Qué es una tarea

Una **tarea** ejecuta uno o varios programas de forma periódica. Se define con dos datos:

| Dato | Qué es | Ejemplo |
|---|---|---|
| **Tiempo de ciclo** | Cada cuánto se ejecuta. Se indica en *ticks* del tiempo base del sistema (por defecto 1 ms) | 10 ticks = 10 ms |
| **Prioridad** | Quién manda si dos tareas coinciden. **Número más bajo = más prioridad** | 20 manda sobre 21 |

La `PlcTask` que crea TwinCAT es una tarea de 10 ms. Para casi todo, basta con ella.

### 2. Cuándo añadir otra tarea

- **Algo rápido:** contar pulsos de un encoder o reaccionar en 1 ms → una tarea rápida con alta prioridad y **muy poco código**.
- **Algo lento y pesado:** registros, comunicaciones, cálculos de estadística → una tarea lenta (por ejemplo 50 ms) con baja prioridad, para no retrasar el control.

Cómo se hace:

1. En **SYSTEM → Tasks**, clic derecho → **Add New Item** → TwinCAT Task. Ajusta *Cycle ticks* y *Priority*.
2. En el proyecto PLC, clic derecho → **Add → Referenced Task** y elige la tarea nueva.
3. Asigna el programa a esa tarea: arrástralo desde POUs hasta la referencia de la tarea.

```mermaid
flowchart LR
    T1[TareaRapida 1 ms prioridad alta] --> P1[PRG_Encoder]
    T2[PlcTask 10 ms] --> P2[MAIN] --> P3[PRG_Cinta]
    T3[TareaLenta 50 ms prioridad baja] --> P4[PRG_Registro]
```

### 3. Reglas para no tener problemas entre tareas

1. **Cada variable la escribe una sola tarea.** Las demás solo la leen.
2. **Tareas rápidas, cortas.** Si una tarea tarda más que su ciclo, TwinCAT lo cuenta como exceso de ciclo (*exceed*) y el control se vuelve irregular.
3. **Mira la carga.** En **SYSTEM → Real-Time** ves la carga de CPU en tiempo real. Por debajo del 50-60 % vas holgado.

### 4. Entradas y salidas: AT %I* y AT %Q*

Para que una variable pueda conectarse a una entrada o salida física se declara con `AT`:

```st
VAR_GLOBAL
    // Entradas digitales
    bDI_Marcha        AT %I* : BOOL;
    bDI_Paro          AT %I* : BOOL;   // pulsador NC: TRUE = no pulsado
    bDI_SensorPieza   AT %I* : BOOL;
    // Salidas digitales
    bDO_MotorCinta    AT %Q* : BOOL;
    // Entrada analógica (0 a 32767)
    nAI_Presion       AT %I* : INT;
END_VAR
```

- `%I*` = entrada, `%Q*` = salida. El asterisco deja que TwinCAT asigne la dirección.
- Al compilar, estas variables aparecen en el árbol, bajo la **instancia del PLC**, en sus imágenes de entradas y salidas.

> **Pulsadores de paro:** en planta se cablean normalmente cerrados (NC), para que un cable cortado pare la máquina. En el PLC llegan como TRUE cuando *no* están pulsados. Tenlo en cuenta en el nombre o en la lógica.

### 5. Enlazar con el hardware (cuando lo tengas)

1. Con el PC conectado a los terminales EtherCAT, en **I/O → Devices**, clic derecho → **Scan**. TwinCAT encuentra el maestro EtherCAT y los terminales (por ejemplo, un EL1008 de 8 entradas o un EL2008 de 8 salidas).
2. Doble clic en una variable del PLC → **Linked to...** y elige el canal del terminal. También desde el canal: **Change Link**.
3. **Activate Configuration** y listo.

El enlace se guarda en el proyecto, no en el código: cambiar un sensor de terminal no obliga a tocar el programa.

### 6. Separar hardware y lógica: la capa de E/S

El código de la cinta **no debería usar directamente** las variables `AT %I*`. Mejor un programa intermedio que copia las E/S a variables lógicas. Ventajas:

- Cambiar el cableado (por ejemplo, un NC por un NA) se corrige en un solo sitio.
- Puedes **simular** la máquina sin hardware, con un interruptor.
- Los FB reciben señales limpias, con nombres de proceso, no de borna.

```st
PROGRAM PRG_IO
VAR
    bSimulacion : BOOL := TRUE;    // FALSE con la máquina real
END_VAR
VAR_OUTPUT
    bMarcha, bParo, bSensorPieza : BOOL;
END_VAR
VAR_INPUT
    bSimMarcha, bSimParo, bSimSensor : BOOL;   // se manejan con Write values
END_VAR

IF bSimulacion THEN
    bMarcha      := bSimMarcha;
    bParo        := bSimParo;
    bSensorPieza := bSimSensor;
ELSE
    bMarcha      := GVL_IO.bDI_Marcha;
    bParo        := NOT GVL_IO.bDI_Paro;     // NC: invertimos aquí, una sola vez
    bSensorPieza := GVL_IO.bDI_SensorPieza;
END_IF
```

Las salidas se copian al final del ciclo, por ejemplo `GVL_IO.bDO_MotorCinta := PRG_Cinta.bMotor;`. En MAIN, el orden es: **leer E/S → lógica → escribir E/S**.

### 7. Ejercicio

1. Crea `GVL_IO` con las E/S de la cinta: marcha, paro (NC), seta (NC), térmico, sensor de pieza y motor.
2. Crea `PRG_IO` con dos partes, lectura y escritura, y un modo simulación.
3. Haz que MAIN llame en este orden: `PRG_IO` lectura, `PRG_Cinta`, `PRG_IO` escritura.
4. Añade una tarea lenta de 100 ms con un programa que cuente los segundos de marcha de la cinta.

<details>
<summary>Ver una pista para la tarea lenta</summary>

La tarea lenta solo **lee** el estado de la cinta y **escribe** su propio contador, así se cumple la regla de una sola tarea escritora:

```st
PROGRAM PRG_Horas
VAR
    nDecimas  : UDINT;     // décimas de segundo en marcha
    fHoras    : LREAL;
END_VAR

// Esta tarea se ejecuta cada 100 ms
IF PRG_Cinta.eEstado = E_EstadoCinta.MARCHA THEN
    nDecimas := nDecimas + 1;
END_IF
fHoras := UDINT_TO_LREAL(nDecimas) / 36000.0;
```

Para no perder las horas al reiniciar, la variable iría en `VAR PERSISTENT` (lección 02).

</details>

### 8. Lo siguiente

En la lección 07 juntaremos todo el curso en un proyecto final: una cinta transportadora completa, lista para conectar a hardware real.
