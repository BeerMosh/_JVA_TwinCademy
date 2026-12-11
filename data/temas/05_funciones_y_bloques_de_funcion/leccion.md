# Lección 05 · Funciones y bloques de función

> **Objetivo:** crear tus propias funciones y bloques de función para escribir la lógica una vez y usarla en todas las cintas, motores o cilindros de la máquina.
>
> **Curso:** TwinCAT 3 desde cero · **Duración:** unos 15 minutos · **Partimos de:** la máquina de estados de la lección 03.

### 1. Los tres tipos de POU

Todo el código vive en **POUs** (Program Organization Units). Hay tres tipos:

| Tipo | Memoria | Instancias | Para qué |
|---|---|---|---|
| `PROGRAM` | Sí | Una sola, la llama una tarea o MAIN | Organizar la máquina por zonas |
| `FUNCTION` | No: empieza de cero en cada llamada | No tiene | Cálculos: entra un valor, sale un resultado |
| `FUNCTION_BLOCK` | Sí | Tantas como declares | Equipos que se repiten: motores, cilindros, cintas |

Se crean igual: **POUs → Add → POU** y eliges el tipo.

### 2. Funciones: cálculos sin memoria

Una tarjeta analógica de Beckhoff suele entregar la medida como un entero de 0 a 32 767. Esta función lo pasa a unidades reales:

```st
FUNCTION F_Escalar : LREAL
VAR_INPUT
    nBruto  : INT;      // valor de la tarjeta
    fMin    : LREAL;    // valor real con 0
    fMax    : LREAL;    // valor real con 32767
END_VAR

F_Escalar := fMin + (INT_TO_LREAL(nBruto) / 32767.0) * (fMax - fMin);
```

- El resultado se devuelve **asignándolo al nombre de la función**.
- Se usa como cualquier expresión: `fPresion := F_Escalar(nBruto := nAI_Presion, fMin := 0.0, fMax := 10.0);`
- Como no tiene memoria, no puede contener un TON ni contar: para eso, un bloque de función.

### 3. Bloques de función: equipos con memoria

Un **FB** es una plantilla. Cada instancia es un equipo con su propio estado. Su interfaz:

| Sección | Qué es |
|---|---|
| `VAR_INPUT` | Lo que recibe: órdenes y sensores |
| `VAR_OUTPUT` | Lo que entrega: salidas y estado |
| `VAR_IN_OUT` | Una variable externa que el FB lee y modifica (se pasa por referencia) |
| `VAR` | Su memoria interna, invisible desde fuera |

### 4. FB_Motor: la máquina de estados de la lección 03, reutilizable

```st
FUNCTION_BLOCK FB_Motor
VAR_INPUT
    bMarcha    : BOOL;
    bParo      : BOOL;
    bTermico   : BOOL;    // TRUE = disparado
    bRearme    : BOOL;
END_VAR
VAR_OUTPUT
    bContactor : BOOL;
    bFallo     : BOOL;
    eEstado    : E_EstadoMotor;
END_VAR
VAR
    rtRearme   : R_TRIG;
END_VAR

rtRearme(CLK := bRearme);

IF bTermico THEN
    eEstado := E_EstadoMotor.FALLO;
END_IF

CASE eEstado OF
    E_EstadoMotor.PARADO:
        IF bMarcha AND NOT bParo THEN
            eEstado := E_EstadoMotor.MARCHA;
        END_IF

    E_EstadoMotor.MARCHA:
        IF bParo THEN
            eEstado := E_EstadoMotor.PARADO;
        END_IF

    E_EstadoMotor.FALLO:
        IF rtRearme.Q AND NOT bTermico THEN
            eEstado := E_EstadoMotor.PARADO;
        END_IF
END_CASE

bContactor := eEstado = E_EstadoMotor.MARCHA;
bFallo     := eEstado = E_EstadoMotor.FALLO;
```

Con su enumeración `E_EstadoMotor` (`PARADO := 0, MARCHA := 1, FALLO := 2`), con los mismos atributos que en la lección 02.

### 5. Usar el FB: instancias y llamadas

```st
PROGRAM PRG_Motores
VAR
    fbBomba      : FB_Motor;
    aCintas      : ARRAY[1..3] OF FB_Motor;
    bMarchaGeneral, bParoGeneral, bRearmeGeneral : BOOL;
    aTermicos    : ARRAY[1..3] OF BOOL;
    aContactores : ARRAY[1..3] OF BOOL;
    bTermicoBomba, bContactorBomba : BOOL;
    i            : INT;
END_VAR

// Una instancia suelta: entradas con :=, salidas con =>
fbBomba(bMarcha := bMarchaGeneral, bParo := bParoGeneral,
        bTermico := bTermicoBomba, bRearme := bRearmeGeneral,
        bContactor => bContactorBomba);

// Tres cintas iguales, en un bucle
FOR i := 1 TO 3 DO
    aCintas[i](bMarcha := bMarchaGeneral, bParo := bParoGeneral,
               bTermico := aTermicos[i], bRearme := bRearmeGeneral);
    aContactores[i] := aCintas[i].bContactor;
END_FOR
```

- Las entradas se pasan con `:=` y las salidas se recogen con `=>`, o después con `instancia.salida`.
- Un array de FB es la forma limpia de manejar equipos iguales.
- Igual que con los temporizadores: **llama a cada instancia en todos los ciclos**.

### 6. Buenas prácticas

1. **Un FB, un equipo.** FB_Motor no sabe nada de la cinta ni de la receta.
2. **Interfaz pequeña y clara.** Si un FB tiene 30 entradas, probablemente son dos FB.
3. **Sin globales dentro del FB.** Todo entra por `VAR_INPUT` y sale por `VAR_OUTPUT`. Así puedes probarlo solo y reutilizarlo en otra máquina.
4. **Prefijo `FB_` y carpeta propia** (`POUs/Equipos`), para encontrarlos y, más adelante, pasarlos a una librería.

### 7. Ejercicio: FB_Cilindro

Un cilindro neumático con una electroválvula monoestable y dos finales de carrera:

- Entradas: `bExtender` (orden), `bFinExtendido`, `bFinRetraido`, `tTimeout` (por ejemplo `T#3S`).
- Salidas: `bValvula`, `bExtendido`, `bRetraido`, `bFallo`.
- `bFallo` se activa si tras dar la orden el cilindro no llega a su final de carrera en `tTimeout`.

Crea tres instancias y pruébalas con **Write values**.

<details>
<summary>Ver una solución</summary>

```st
FUNCTION_BLOCK FB_Cilindro
VAR_INPUT
    bExtender     : BOOL;
    bFinExtendido : BOOL;
    bFinRetraido  : BOOL;
    tTimeout      : TIME := T#3S;
END_VAR
VAR_OUTPUT
    bValvula      : BOOL;
    bExtendido    : BOOL;
    bRetraido     : BOOL;
    bFallo        : BOOL;
END_VAR
VAR
    tonExtender   : TON;
    tonRetraer    : TON;
END_VAR

bValvula   := bExtender;
bExtendido := bFinExtendido AND NOT bFinRetraido;
bRetraido  := bFinRetraido AND NOT bFinExtendido;

tonExtender(IN := bExtender AND NOT bExtendido, PT := tTimeout);
tonRetraer(IN := NOT bExtender AND NOT bRetraido, PT := tTimeout);
bFallo := tonExtender.Q OR tonRetraer.Q;
```

El fallo se quita solo en cuanto el cilindro llega. Como mejora, memorízalo y añade un rearme, como en la lección 04.

</details>

### 8. Lo siguiente

En la lección 06 veremos las tareas y cómo conectar las variables del programa con entradas y salidas reales.
