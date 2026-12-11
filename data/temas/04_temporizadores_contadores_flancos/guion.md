# Guion · Lección 04 · Temporizadores, contadores y flancos

Notas para el montaje (esta parte no se lee): cada sección `##` es un audio. En "Error número uno", enseña en pantalla el TON congelado en vista online. Duración aproximada: 13 minutos.

## Bienvenida

Hola, y bienvenido a la lección cuatro de TwinCademy.

Hoy vamos a dominar las piezas con las que se construye casi todo en un PLC: temporizadores, flancos y contadores. Y, sobre todo, vamos a ver los dos errores que más fallos causan con ellos.

## Bloques con memoria

Lo primero que hay que entender es que un temporizador no es una función cualquiera. Es un bloque de función, y cada uno que declaras tiene su propia memoria: el tiempo que lleva contado, o el valor del contador.

Por eso, cada temporizador necesita su propia instancia. Si usas la misma en dos sitios, sus tiempos se mezclan.

## Los tres temporizadores

TON retrasa la activación. Su salida se activa cuando la entrada lleva activa el tiempo indicado. Por ejemplo, para detectar un atasco: el sensor tapado más de cinco segundos.

TOF retrasa la desactivación. La salida se activa con la entrada, pero se mantiene un tiempo después de que la entrada caiga. Por ejemplo, un ventilador que sigue treinta segundos tras parar el motor.

Y TP da un pulso de duración fija. Por ejemplo, activar un expulsor doscientos milisegundos.

## Error número uno

El error más típico es llamar al temporizador dentro de un IF.

Fíjate en la pantalla. Cuando la condición del IF deja de cumplirse, el temporizador deja de llamarse. Y un bloque que no se llama, no se entera de nada. Se queda congelado, con la salida como estaba.

La regla es sencilla: llama a temporizadores y contadores en todos los ciclos, fuera de IF y de CASE. Y la condición, ponla en su entrada.

## Flancos

Un flanco es el instante en que una señal cambia. R TRIG detecta cuando pasa de falso a verdadero, y F TRIG cuando pasa de verdadero a falso. Su salida dura un solo ciclo.

Y aquí está el error número dos: contar con el nivel de la señal en vez de con su flanco.

Si sumas uno mientras el sensor está tapado, sumas uno en cada ciclo. Con un ciclo de diez milisegundos, eso son cien piezas por segundo. Si algo tiene que pasar una sola vez cuando algo ocurre, necesitas un flanco.

## Contadores

CTU cuenta hacia arriba en cada flanco de subida. Le das un objetivo, y su salida se activa cuando lo alcanza. Con la entrada de reset vuelve a cero.

CTD hace lo mismo hacia abajo.

Un detalle importante: en la librería estándar, estos contadores son de tipo WORD, y llegan como mucho a sesenta y cinco mil quinientos treinta y cinco. Para totales grandes, usa tu propio contador de tipo UDINT, con un R TRIG.

## Ejemplo: detector de atasco

Juntemos todo en un ejemplo real.

Un TON detecta que el sensor lleva tapado más de cinco segundos, y memorizamos la alarma, para que no desaparezca sola cuando se libere el sensor.

El rearme se hace con el flanco del pulsador, y solo si el atasco ya no existe.

Y una luz parpadea una vez por segundo mientras haya alarma, con el mismo truco de la lección uno.

## Ejercicio y despedida

El ejercicio: un paletizado. Cuenta doce cajas. Con el palé lleno, da un pulso de dos segundos al empujador. Al terminar el pulso, pon la cuenta a cero. Y lleva el total de palés.

La solución está en la lección escrita.

En la próxima lección crearás tus propias funciones y bloques de función. Nos vemos en TwinCademy.
