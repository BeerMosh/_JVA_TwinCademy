# Lección 02 · Variables, tipos de datos y organización del proyecto

> **Objetivo:** al terminar sabrás declarar variables de cualquier tipo, crear tus propios tipos (estructuras y enumeraciones) y organizar un proyecto para que crezca con orden.
>
> **Curso:** TwinCAT 3 desde cero · **Duración:** unos 15 minutos · **Partimos de:** el proyecto de la lección 01.

### 1. Declarar una variable

Toda variable se declara en un bloque `VAR ... END_VAR` con su nombre, su tipo y, si quieres, un valor inicial:

```st
VAR
    bMotorMarcha : BOOL;                // empieza en FALSE
    nPiezas      : UDINT := 0;          // valor inicial explícito
    fVelocidad   : REAL := 1.5;         // m/s
    tEspera      : TIME := T#2S;
    sMensaje     : STRING(40) := 'Listo';
END_VAR
```

- Si no das valor inicial, numéricos empiezan en 0, BOOL en FALSE y STRING vacío.
- Los textos van entre **comillas simples**.
- `STRING(40)` reserva 40 caracteres. Sin tamaño, un STRING tiene 80.

### 2. Tipos elementales

| Tipo | Tamaño | Rango o uso |
|---|---|---|
| `BOOL` | 1 bit lógico | TRUE / FALSE |
| `BYTE`, `WORD`, `DWORD` | 8, 16, 32 bits | Patrones de bits, no para hacer cuentas |
| `SINT`, `INT`, `DINT`, `LINT` | 8, 16, 32, 64 bits con signo | `INT`: −32 768 a 32 767 |
| `USINT`, `UINT`, `UDINT`, `ULINT` | 8, 16, 32, 64 bits sin signo | `UDINT`: 0 a 4 294 967 295 |
| `REAL`, `LREAL` | 32 y 64 bits | Decimales. `LREAL` para cálculos precisos |
| `TIME` | 32 bits | Duraciones: `T#1H2M3S`, `T#250MS` |
| `STRING`, `WSTRING` | Variable | Texto. `WSTRING` admite acentos y otros alfabetos |

> **Regla práctica:** contadores que nunca son negativos → `UDINT`. Valores que pueden ser negativos → `DINT`. Medidas con decimales → `LREAL`. Evita `INT` para contadores de piezas: se desborda en 32 767.

### 3. Convertir entre tipos

ST no mezcla tipos alegremente. Para pasar de uno a otro se usan funciones de conversión `ORIGEN_TO_DESTINO`:

```st
fMedia := UDINT_TO_LREAL(nPiezas) / 3.0;
nEntero := LREAL_TO_DINT(fMedia);      // redondea al entero más cercano
sTexto := UDINT_TO_STRING(nPiezas);
```

Si el compilador te avisa de una conversión implícita, no lo ignores: puede haber pérdida de datos o un desbordamiento.

### 4. Ámbito: dónde vive cada variable

| Bloque | Quién la ve | Cuándo usarlo |
|---|---|---|
| `VAR` | Solo su programa o bloque de función | Casi siempre |
| `VAR_INPUT` / `VAR_OUTPUT` | Quien llama al bloque de función | Interfaz de un FB (lección de FB) |
| `VAR_GLOBAL` en una **GVL** | Todo el proyecto | Pocas cosas, compartidas de verdad |
| `VAR CONSTANT` | Solo lectura | Límites y valores fijos |
| `VAR PERSISTENT` | Conserva el valor al reiniciar | Recetas, contadores totales |

> **Persistentes en TwinCAT:** se guardan en un fichero cuando el sistema se apaga de forma ordenada. Si la máquina puede perder tensión de golpe, hace falta un SAI o NOVRAM para no perderlas.

### 5. Tipos propios: enumeraciones

Una **enumeración** da nombre a estados, para no usar números mágicos. Se crea en la carpeta **DUTs**: clic derecho → **Add → DUT** → tipo **Enumeration**.

```st
{attribute 'qualified_only'}
{attribute 'strict'}
TYPE E_EstadoCinta :
(
    PARADA := 0,
    MARCHA := 1,
    FALLO  := 2
);
END_TYPE
```

- `qualified_only` obliga a escribir `E_EstadoCinta.MARCHA`, que se lee mejor y evita choques de nombres.
- `strict` impide asignar números sueltos a una variable de este tipo.

### 6. Tipos propios: estructuras

Una **estructura** agrupa varios datos de una misma cosa. **Add → DUT** → tipo **Structure**:

```st
TYPE ST_Cinta :
STRUCT
    sNombre    : STRING(20);
    eEstado    : E_EstadoCinta;
    fVelocidad : LREAL;      // m/s
    nPiezas    : UDINT;
END_STRUCT
END_TYPE
```

Y un **array** guarda varias del mismo tipo: `aCintas : ARRAY[1..3] OF ST_Cinta;`. Se accede con `aCintas[2].nPiezas`.

### 7. Variables globales con orden

Las globales van en una **GVL** (Global Variable List): clic derecho en **GVLs → Add → Global Variable List**. TwinCAT la crea con `qualified_only`, así que se usa como `GVL_Planta.aCintas`:

```st
{attribute 'qualified_only'}
VAR_GLOBAL
    aCintas : ARRAY[1..3] OF ST_Cinta;
END_VAR

VAR_GLOBAL CONSTANT
    NUM_CINTAS : INT := 3;
END_VAR
```

Usa las globales con moderación: si todo el proyecto escribe en las mismas variables, encontrar un fallo es una pesadilla.

### 8. Convenio de nombres

Un prefijo en cada nombre te dice el tipo sin buscarlo. Es el estilo más habitual en proyectos Beckhoff:

| Prefijo | Para | Ejemplo |
|---|---|---|
| `b` | BOOL | `bMarcha` |
| `n` | Enteros | `nPiezas` |
| `f` | REAL / LREAL | `fVelocidad` |
| `s` | STRING | `sNombre` |
| `t` | TIME | `tEspera` |
| `e` / `st` / `a` | Enum, estructura, array | `eEstado`, `stCinta`, `aCintas` |
| `E_`, `ST_`, `FB_`, `GVL_` | Nombres de tipos y listas | `E_EstadoCinta`, `GVL_Planta` |

Lo importante no es este convenio concreto, sino usar **uno** y en todo el proyecto.

### 9. Organizar el proyecto

Dentro del proyecto PLC, separa por función y no metas todo en MAIN:

- **DUTs**: enumeraciones y estructuras.
- **GVLs**: variables globales y constantes.
- **POUs**: programas y bloques de función, en subcarpetas por zona de máquina (`Cintas`, `Robot`, `Comunes`...).

Una regla que te ahorrará disgustos: **MAIN solo llama a otros programas**. La lógica vive en sus propios POUs.

### 10. Ejercicio

1. Crea `E_EstadoCinta` y `ST_Cinta` como arriba.
2. Crea `GVL_Planta` con un array de 3 cintas.
3. En MAIN, simula un sensor con una variable `bSensorPieza`: cada vez que pase de FALSE a TRUE, suma una pieza a la cinta 1, pero solo si está en MARCHA.
4. Calcula el total de piezas de las 3 cintas en `nTotalPiezas`.

Pista: para detectar el paso de FALSE a TRUE se usa el bloque `R_TRIG` (flanco de subida).

<details>
<summary>Ver una solución</summary>

```st
PROGRAM MAIN
VAR
    rtSensor     : R_TRIG;
    bSensorPieza : BOOL;     // simula el sensor de la cinta 1
    nTotalPiezas : UDINT;
    i            : INT;
END_VAR

rtSensor(CLK := bSensorPieza);
IF rtSensor.Q AND GVL_Planta.aCintas[1].eEstado = E_EstadoCinta.MARCHA THEN
    GVL_Planta.aCintas[1].nPiezas := GVL_Planta.aCintas[1].nPiezas + 1;
END_IF

nTotalPiezas := 0;
FOR i := 1 TO GVL_Planta.NUM_CINTAS DO
    nTotalPiezas := nTotalPiezas + GVL_Planta.aCintas[i].nPiezas;
END_FOR
```

Pruébalo con **Write values**: pon la cinta 1 en `E_EstadoCinta.MARCHA` y cambia `bSensorPieza` varias veces.

</details>

### 11. Lo siguiente

En la lección 03 veremos las instrucciones de control (IF, CASE, bucles) y construiremos la primera máquina de estados de una cinta.
