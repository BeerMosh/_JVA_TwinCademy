# Lección 01 · Instalar TwinCAT 3 y tu primer programa

> **Objetivo:** al terminar tendrás TwinCAT 3 instalado en tu PC y un programa en Structured Text funcionando en simulación, sin hardware.
>
> **Curso:** TwinCAT 3 desde cero · **Duración:** unos 15 minutos · **Necesitas:** un PC con Windows 10 u 11 de 64 bits.

### 1. Qué es TwinCAT 3

TwinCAT 3 es el entorno de Beckhoff para programar y ejecutar control de máquinas en un PC industrial. Tiene dos partes:

| Parte | Qué es | Dónde se usa |
|---|---|---|
| **XAE** (eXtended Automation Engineering) | El entorno de programación, basado en Visual Studio | En tu PC de desarrollo |
| **XAR** (eXtended Automation Runtime) | El "PLC" que ejecuta el programa en tiempo real | En el PC industrial (o en tu propio PC para simular) |

La ventaja para aprender es que **el mismo PC puede ser el programador y el PLC**. No hace falta comprar hardware para seguir el curso.

### 2. Descargar e instalar

1. Entra en la web de Beckhoff, sección de descargas de **TwinCAT 3**. La descarga es gratuita, aunque puede pedirte crear una cuenta.
2. En las versiones actuales (build 4026 y posteriores) la instalación se hace con **TwinCAT Package Manager**: instalas el gestor y desde él eliges el paquete de ingeniería (XAE) y el runtime (XAR). En la build 4024 había un instalador clásico todo en uno.
3. Si no tienes Visual Studio, el paquete instala **TwinCAT XAE Shell**, que es el mismo entorno ya preparado.
4. Reinicia el PC al terminar.

> **Consejo:** usa un PC o una máquina virtual dedicada a TwinCAT. El runtime en tiempo real toca la configuración del sistema y conviene tenerlo separado de tu equipo de trabajo.

> **Si el runtime no arranca:** algunas funciones de Windows (Hyper-V, aislamiento del núcleo) chocan con el tiempo real de TwinCAT. Las versiones 4026 ofrecen un runtime en modo usuario pensado para simular sin tiempo real. Comprueba en la documentación de Beckhoff la opción de tu versión.

### 3. Crear el proyecto

1. Abre TwinCAT XAE (o XAE Shell).
2. **File → New → Project** y elige **TwinCAT XAE Project (XML format)**.
3. Ponle nombre, por ejemplo `Leccion01`, y pulsa **Create**.
4. En el **Solution Explorer**, haz clic derecho sobre **PLC → Add New Item** y elige **Standard PLC Project**. Llámalo `Plc`.

TwinCAT crea solo tres cosas importantes:

- El programa **MAIN**, donde escribiremos el código.
- La tarea **PlcTask**, que ejecuta MAIN de forma cíclica, por defecto **cada 10 ms**.
- La lista de librerías básicas, donde está, por ejemplo, el temporizador `TON`.

### 4. El ciclo del PLC

Un PLC no ejecuta el programa una vez y termina: lo ejecuta **una y otra vez**, en cada ciclo de la tarea. En cada ciclo:

1. Lee las entradas.
2. Ejecuta MAIN de arriba abajo.
3. Escribe las salidas.

Por eso el código nunca se queda "esperando". Si algo tiene que durar medio segundo, se usa un temporizador que se consulta en cada ciclo.

### 5. Tu primer programa: una luz que parpadea

Abre **MAIN (PRG)** y escribe esto. Arriba van las variables y abajo el código:

```st
PROGRAM MAIN
VAR
    tonParpadeo : TON;      // temporizador con retardo a la conexión
    bLuz        : BOOL;     // nuestra "lámpara"
    nContador   : UDINT;    // cuántas veces ha cambiado
END_VAR

// El temporizador se reinicia solo: cuando Q se activa, IN pasa a FALSE
tonParpadeo(IN := NOT tonParpadeo.Q, PT := T#500MS);

IF tonParpadeo.Q THEN
    bLuz := NOT bLuz;              // cambia de estado cada 500 ms
    nContador := nContador + 1;
END_IF
```

Qué hace cada parte:

- `TON` es un bloque de función: tiene entradas (`IN`, `PT`) y salidas (`Q`, `ET`). Cuando `IN` lleva `PT` tiempo activo, `Q` se pone a TRUE.
- Al conectar `IN := NOT tonParpadeo.Q`, en el ciclo en que `Q` se activa el temporizador se resetea en el siguiente. Así obtenemos un pulso cada 500 ms.
- `T#500MS` es un literal de tiempo. También valen `T#2S`, `T#1M30S`, etc.

### 6. Activar y ejecutar

1. Compila con **Build → Build Solution**. No debe haber errores.
2. Arriba, elige el destino **Local** (tu propio PC).
3. Pulsa **Activate Configuration**. Te pedirá generar una **licencia de prueba de 7 días**: acepta e introduce el código de seguridad. Cuando caduque, se puede volver a generar.
4. Acepta reiniciar TwinCAT en **Run Mode**. El icono de TwinCAT en la barra de Windows se pone verde.
5. Pulsa **Login** y después **Start** en la barra del PLC.

Ahora MAIN se ve "en línea": junto a cada variable aparece su valor real. Verás `bLuz` alternando entre TRUE y FALSE y `nContador` subiendo.

### 7. Herramientas de depuración que usarás siempre

| Herramienta | Para qué sirve |
|---|---|
| Vista online del código | Ver el valor de cada variable en tiempo real |
| **Write values** (Ctrl+F7) | Cambiar el valor de una variable una vez, desde el PC |
| **Force values** | Fijar un valor y mantenerlo aunque el programa lo cambie |
| **Breakpoint** (F9) | Parar el programa en una línea para inspeccionar |
| Ventana **Watch** | Agrupar las variables que te interesan |

> **Cuidado en una máquina real:** forzar y poner breakpoints detiene o altera el control. En simulación no pasa nada; en planta, solo con la máquina en condiciones seguras.

### 8. Ejercicio

Modifica el programa para que:

1. La luz solo parpadee si una variable `bMarcha` está a TRUE.
2. Una variable `bReset` ponga `nContador` a cero.
3. Si `nContador` llega a 20, la luz se quede apagada y se pare el parpadeo.

Prueba los cambios con **Write values** sobre `bMarcha` y `bReset`.

<details>
<summary>Ver una solución</summary>

```st
PROGRAM MAIN
VAR
    tonParpadeo : TON;
    bLuz        : BOOL;
    nContador   : UDINT;
    bMarcha     : BOOL;
    bReset      : BOOL;
END_VAR

IF bReset THEN
    nContador := 0;
END_IF

tonParpadeo(IN := bMarcha AND nContador < 20 AND NOT tonParpadeo.Q, PT := T#500MS);

IF tonParpadeo.Q THEN
    bLuz := NOT bLuz;
    nContador := nContador + 1;
END_IF

IF NOT bMarcha OR nContador >= 20 THEN
    bLuz := FALSE;
END_IF
```

</details>

### 9. Lo siguiente

En la lección 02 veremos los tipos de datos, las variables y cómo organizar un proyecto para que crezca sin volverse un lío.
