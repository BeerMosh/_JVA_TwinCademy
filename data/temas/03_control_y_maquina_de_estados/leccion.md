# Lección 03 · Instrucciones de control y tu primera máquina de estados

> **Objetivo:** al terminar sabrás usar IF, CASE y los bucles, y habrás programado una cinta con una máquina de estados: la forma profesional de controlar una secuencia.
>
> **Curso:** TwinCAT 3 desde cero · **Duración:** unos 15 minutos · **Partimos de:** los tipos de la lección 02.

### 1. IF: decidir

```st
IF fTemperatura > 80.0 THEN
    bVentilador := TRUE;
ELSIF fTemperatura < 70.0 THEN
    bVentilador := FALSE;
ELSE
    ;   // entre 70 y 80 no se toca: histéresis
END_IF
```

- Las condiciones se combinan con `AND`, `OR`, `XOR` y `NOT`.
- `AND_THEN` y `OR_ELSE` solo evalúan la segunda parte si hace falta. Útil para no leer un puntero nulo o un índice fuera de rango.

### 2. CASE: elegir entre muchos valores

```st
CASE nModo OF
    0:      sModo := 'Manual';
    1, 2:   sModo := 'Semiautomático';
    3..9:   sModo := 'Automático';
ELSE
    sModo := 'Desconocido';
END_CASE
```

Con una enumeración el CASE se lee solo: `CASE eEstado OF E_EstadoCinta.MARCHA: ...`.

### 3. Bucles

| Bucle | Cuándo usarlo |
|---|---|
| `FOR i := 1 TO 10 DO ... END_FOR` | Recorrer un array de tamaño conocido |
| `WHILE condición DO ... END_WHILE` | Repetir mientras se cumpla algo |
| `REPEAT ... UNTIL condición END_REPEAT` | Igual, pero se ejecuta al menos una vez |

> **Peligro:** un bucle que no termina bloquea la tarea y el PLC entra en fallo por exceso de ciclo. En un PLC **nunca se espera dentro de un bucle** a que cambie una entrada: las entradas solo cambian entre ciclos. Los bucles son para recorrer datos, no para esperar.

### 4. Por qué una máquina de estados

Una máquina real hace cosas en orden: esperar marcha, arrancar, trabajar, parar, gestionar fallos. Si lo programas con muchos IF sueltos, en un mes nadie sabe en qué paso está.

Una **máquina de estados** guarda en una variable el paso actual. En cada ciclo:

1. Un `CASE` ejecuta solo lo que toca en ese estado.
2. Cada estado decide si cambia al siguiente.

Así siempre sabes dónde está la máquina, y el diagnóstico es mirar una sola variable.

### 5. Diseñar antes de programar

Dibuja los estados y las transiciones. Para nuestra cinta:

```mermaid
stateDiagram-v2
    [*] --> PARADA
    PARADA --> ARRANCANDO: bMarcha
    ARRANCANDO --> MARCHA: aviso cumplido (3 s)
    ARRANCANDO --> PARADA: bParo
    MARCHA --> PARADA: bParo
    ARRANCANDO --> FALLO: bSeta
    MARCHA --> FALLO: bSeta o bTermico
    FALLO --> PARADA: bRearme y sin fallo
```

Este diagrama está escrito en Mermaid (ábrelo en "Ver el código Mermaid"). Guárdalo junto al proyecto como documentación: es texto, así que entra en Git y se actualiza igual que el código.

### 6. El código

Amplía la enumeración con el estado de arranque:

```st
{attribute 'qualified_only'}
{attribute 'strict'}
TYPE E_EstadoCinta :
(
    PARADA     := 0,
    ARRANCANDO := 1,
    MARCHA     := 2,
    FALLO      := 3
);
END_TYPE
```

Crea un programa nuevo, `PRG_Cinta` (POUs → Add → POU → Program), y llámalo desde MAIN con `PRG_Cinta();`:

```st
PROGRAM PRG_Cinta
VAR
    eEstado    : E_EstadoCinta := E_EstadoCinta.PARADA;
    bMarcha    : BOOL;     // pulsador de marcha
    bParo      : BOOL;     // pulsador de paro
    bSeta      : BOOL;     // TRUE = seta de emergencia pulsada
    bTermico   : BOOL;     // TRUE = disparo del térmico
    bRearme    : BOOL;
    bMotor     : BOOL;     // salida al contactor
    bBocina    : BOOL;     // aviso acústico de arranque
    tonAviso   : TON;
END_VAR

// Fallos: se comprueban en cualquier estado
IF (bSeta OR bTermico) AND eEstado <> E_EstadoCinta.FALLO THEN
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
        IF bParo THEN
            eEstado := E_EstadoCinta.PARADA;
        END_IF

    E_EstadoCinta.FALLO:
        IF bRearme AND NOT bSeta AND NOT bTermico THEN
            eEstado := E_EstadoCinta.PARADA;
        END_IF
END_CASE

// Salidas: se calculan a partir del estado, en un solo sitio
tonAviso(IN := eEstado = E_EstadoCinta.ARRANCANDO, PT := T#3S);
bBocina := eEstado = E_EstadoCinta.ARRANCANDO;
bMotor  := eEstado = E_EstadoCinta.MARCHA;
```

### 7. Tres reglas que hacen buena una máquina de estados

1. **Los fallos tienen prioridad** y se comprueban fuera del CASE, en cualquier estado.
2. **Las salidas se escriben en un único sitio**, a partir del estado. Nunca un `bMotor := TRUE` repartido por varios estados.
3. **Cada estado hace poco**: esperar una condición y decidir el siguiente paso.

> **Seguridad:** en una máquina real, la seta de emergencia corta la energía por un circuito de seguridad cableado o un PLC de seguridad (TwinSAFE en Beckhoff). El PLC estándar solo *se entera* de la emergencia para pasar a FALLO; no es la protección.

### 8. Ejercicio

1. Añade un estado `PARANDO` que, al pulsar paro, mantenga el motor 2 s más (para vaciar la cinta) antes de pasar a `PARADA`.
2. Cuenta en `nArranques : UDINT` cuántas veces ha llegado la cinta a `MARCHA`.
3. Actualiza el diagrama Mermaid con el nuevo estado.

<details>
<summary>Ver una solución</summary>

En la enumeración, añade `PARANDO := 4`. En las variables, `tonParada : TON;` y `nArranques : UDINT;`. Cambios en el código:

```st
    E_EstadoCinta.ARRANCANDO:
        IF bParo THEN
            eEstado := E_EstadoCinta.PARADA;
        ELSIF tonAviso.Q THEN
            eEstado := E_EstadoCinta.MARCHA;
            nArranques := nArranques + 1;
        END_IF

    E_EstadoCinta.MARCHA:
        IF bParo THEN
            eEstado := E_EstadoCinta.PARANDO;
        END_IF

    E_EstadoCinta.PARANDO:
        IF tonParada.Q THEN
            eEstado := E_EstadoCinta.PARADA;
        END_IF
```

Y en las salidas:

```st
tonParada(IN := eEstado = E_EstadoCinta.PARANDO, PT := T#2S);
bMotor := eEstado = E_EstadoCinta.MARCHA OR eEstado = E_EstadoCinta.PARANDO;
```

</details>

### 9. Lo siguiente

En la lección 04 veremos a fondo temporizadores, contadores y flancos, las piezas con las que se construye casi todo.
