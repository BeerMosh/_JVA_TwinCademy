# Guion · Lección 05 · Funciones y bloques de función

Notas para el montaje (esta parte no se lee): cada sección `##` es un audio. En "Usar el bloque", muestra las tres instancias del array en vista online, cada una con su estado. Duración aproximada: 13 minutos.

## Bienvenida

Hola, y bienvenido a la lección cinco de TwinCademy.

Hasta ahora hemos escrito el código de una cinta. Pero una máquina real tiene diez motores, veinte cilindros y cinco cintas. ¿Vamos a copiar y pegar el mismo código veinte veces? No.

Hoy aprendemos a escribir la lógica una vez, y usarla en todos los equipos.

## Tres tipos de bloques

Todo el código vive en lo que TwinCAT llama POU. Hay tres tipos.

El programa: hay uno solo de cada, y sirve para organizar la máquina por zonas.

La función: no tiene memoria. Recibe valores, calcula, y devuelve un resultado.

Y el bloque de función: tiene memoria, y puedes crear tantas copias como quieras. Es la pieza clave para los equipos que se repiten.

## Funciones

Un ejemplo de función. Las tarjetas analógicas suelen darnos un número entre cero y treinta y dos mil setecientos sesenta y siete. Nosotros queremos bares, o grados.

Creamos una función que recibe el valor en bruto y el rango real, y devuelve el valor en unidades. El resultado se devuelve asignándolo al nombre de la propia función.

Recuerda: una función no tiene memoria. No puede llevar un temporizador ni contar nada. Para eso está el bloque de función.

## Bloques de función

Un bloque de función es como una plantilla. Tiene entradas, que son las órdenes y los sensores. Salidas, que son lo que entrega. Y memoria interna, que no se ve desde fuera.

Vamos a convertir la máquina de estados de la lección tres en un bloque de función para un motor. Entradas: marcha, paro, térmico y rearme. Salidas: el contactor, el fallo y el estado.

## Usar el bloque

Ahora declaramos instancias. Una para la bomba. Y un array de tres, para las tres cintas.

Al llamar a una instancia, las entradas se pasan con dos puntos igual, y las salidas se recogen con igual mayor que.

Para las cintas, un bucle FOR llama a las tres. Fíjate en la vista online: cada instancia tiene su propio estado. Una puede estar en fallo mientras las otras siguen en marcha.

Y como con los temporizadores: llama a cada instancia en todos los ciclos.

## Buenas prácticas

Cuatro consejos.

Un bloque, un equipo. El motor no sabe nada de la cinta ni de la receta.

Interfaz pequeña. Si tiene treinta entradas, probablemente son dos bloques.

Nada de variables globales dentro. Todo entra y sale por su interfaz. Así puedes probarlo solo, y llevarlo a otra máquina.

Y nombres con el prefijo efe be, en su propia carpeta.

## Ejercicio y despedida

El ejercicio: un bloque para un cilindro neumático, con su válvula y dos finales de carrera. Si tras la orden no llega a su posición en tres segundos, que dé fallo. Crea tres instancias y pruébalas.

La solución está en la lección escrita.

En la próxima lección veremos las tareas, y cómo conectar el programa con entradas y salidas reales. Nos vemos en TwinCademy.
