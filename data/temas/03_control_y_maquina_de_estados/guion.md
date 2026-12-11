# Guion · Lección 03 · Instrucciones de control y máquina de estados

Notas para el montaje (esta parte no se lee): cada sección `##` es un audio. Muestra el diagrama de estados en pantalla mientras suena "Diseñar antes de programar". Duración aproximada: 14 minutos.

## Bienvenida

Hola, y bienvenido a la lección tres de TwinCademy.

Hoy damos un salto importante. Vamos a ver cómo tomar decisiones en el código, y con eso vamos a construir nuestra primera máquina de estados. Es la forma en que se programan las máquinas de verdad.

## IF y CASE

Empezamos por IF. Si se cumple una condición, haces algo. Si no, puedes comprobar otra condición, o hacer otra cosa. Y siempre se cierra con END IF.

Cuando tienes que elegir entre muchos valores, usa CASE. Escribes la variable, y debajo, para cada valor, lo que hay que hacer. Admite listas de valores y rangos, por ejemplo del tres al nueve.

Y si la variable es una enumeración, el CASE se lee casi como una frase.

## Bucles, y el error más típico

Los bucles repiten código. FOR, para recorrer un array. WHILE y REPEAT, para repetir mientras se cumpla algo.

Ahora, el error más típico de quien viene de programar ordenadores. En un PLC, nunca esperes dentro de un bucle a que cambie una entrada.

Recuerda el ciclo: las entradas se leen al principio. Dentro del bucle no cambian. Así que el bucle nunca termina, la tarea se pasa de tiempo, y el PLC entra en fallo.

Los bucles son para recorrer datos. Para esperar, usamos estados y temporizadores.

## Qué es una máquina de estados

Una máquina hace las cosas en orden. Espera la marcha, avisa, arranca, trabaja, para, y gestiona los fallos.

Si programas eso con muchos IF sueltos, en un mes nadie sabe en qué punto está la máquina.

La solución es una máquina de estados. Una variable guarda el paso actual. En cada ciclo, un CASE ejecuta solo lo que toca en ese paso, y ese paso decide cuándo pasar al siguiente.

La gran ventaja: para saber qué está haciendo la máquina, miras una sola variable.

## Diseñar antes de programar

Antes de escribir código, dibuja el diagrama.

Nuestra cinta tiene cuatro estados. Parada. Arrancando, que hace sonar una bocina tres segundos. Marcha. Y fallo.

Con marcha pasamos a arrancando. Pasados los tres segundos, a marcha. Con paro, volvemos a parada. Con la seta o el térmico, a fallo. Y desde fallo, solo se sale con rearme y cuando el fallo ha desaparecido.

Este diagrama lo escribimos en Mermaid, en texto. Así lo guardamos con el proyecto, y se actualiza igual que el código.

## El código

Ampliamos la enumeración con el estado arrancando, y creamos un programa nuevo para la cinta, que llamamos desde MAIN.

Primero, los fallos. Fuera del CASE, si hay seta o térmico, pasamos a fallo, estemos donde estemos.

Después, el CASE. En parada, esperamos la marcha. En arrancando, esperamos a que termine el temporizador. En marcha, esperamos el paro. Y en fallo, esperamos el rearme.

Y al final, las salidas. El motor está activo si el estado es marcha. La bocina, si el estado es arrancando. Cada salida se escribe en un único sitio.

## Tres reglas de oro

Primera: los fallos tienen prioridad, y se comprueban fuera del CASE.

Segunda: las salidas se escriben en un solo sitio, a partir del estado.

Tercera: cada estado hace poco. Espera una condición y decide el siguiente paso.

Y un aviso de seguridad. En una máquina real, la seta de emergencia corta la energía por un circuito de seguridad. El programa solo se entera, para pasar a fallo. Nunca confíes la seguridad de las personas a un PLC estándar.

## Ejercicio y despedida

El ejercicio: añade un estado parando, que mantenga el motor dos segundos más para vaciar la cinta. Cuenta cuántas veces arranca la cinta. Y actualiza el diagrama.

La solución está en la lección escrita.

En la próxima lección veremos a fondo temporizadores, contadores y flancos. Nos vemos en TwinCademy.
