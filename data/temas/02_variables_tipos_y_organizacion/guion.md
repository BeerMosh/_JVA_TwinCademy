# Guion · Lección 02 · Variables, tipos de datos y organización del proyecto

Notas para el montaje (esta parte no se lee): cada sección `##` es un audio. Parte del proyecto de la lección 01. Duración total aproximada: 13 a 15 minutos.

## Bienvenida

Hola de nuevo, y bienvenido a la segunda lección de TwinCademy.

Hoy vamos a ver tres cosas. Cómo se declaran las variables y qué tipos hay. Cómo crear tus propios tipos de datos. Y cómo organizar el proyecto para que, cuando crezca, no se convierta en un lío.

Abre el proyecto de la lección anterior, que lo vamos a ampliar.

## Declarar variables

Cada variable se declara con su nombre, dos puntos, su tipo, y punto y coma. Si quieres, le das un valor inicial.

Si no lo haces, los números empiezan en cero, las booleanas en falso, y los textos vacíos.

Un detalle que despista al principio: los textos van entre comillas simples, no dobles.

## Los tipos básicos

Repasemos los tipos que vas a usar a diario.

Booleano, para verdadero o falso. Enteros con signo, como INT o DINT. Enteros sin signo, como UDINT. Decimales, REAL y LREAL. TIME, para duraciones. Y STRING, para texto.

Un consejo práctico. Para contar piezas usa UDINT, nunca INT. Un INT llega como mucho a treinta y dos mil setecientos sesenta y siete. Una línea de producción pasa de eso en unas horas, y el contador se da la vuelta.

Para medidas con decimales, usa LREAL. Es más preciso que REAL.

## Convertir entre tipos

Structured Text es estricto con los tipos. Si quieres usar un entero en un cálculo con decimales, hay que convertirlo.

Las funciones de conversión se llaman como el tipo de origen, guion bajo TO guion bajo, y el tipo de destino. Por ejemplo, UDINT TO LREAL.

Si el compilador te avisa de una conversión implícita, no lo ignores. Puede haber un desbordamiento escondido.

## Dónde vive cada variable

No todas las variables se ven desde todas partes.

Las de un bloque VAR solo existen dentro de su programa. Es lo normal.

Las globales se ven desde todo el proyecto, y se declaran en una lista de variables globales, una GVL.

Las constantes no se pueden cambiar.

Y las persistentes conservan su valor cuando el PLC se reinicia. Ojo: TwinCAT las guarda al apagar de forma ordenada. Si la máquina puede quedarse sin tensión de golpe, necesitas un sistema de alimentación ininterrumpida para no perderlas.

## Enumeraciones

Ahora, tus propios tipos. Empezamos por las enumeraciones.

Una enumeración da nombre a los estados. En vez de decir que la cinta está en estado uno, dices que está en marcha. El código se lee solo.

Se crean en la carpeta DUTs. Clic derecho, añadir, DUT, y elegimos enumeración. Creamos el estado de la cinta con tres valores: parada, marcha y fallo.

Arriba ponemos dos atributos. El primero obliga a escribir el nombre del tipo delante de cada valor. El segundo impide asignarle números sueltos. Los dos te protegen de errores tontos.

## Estructuras y arrays

Una estructura agrupa todos los datos de una misma cosa. Por ejemplo, una cinta tiene nombre, estado, velocidad y número de piezas.

Se crea igual, en DUTs, eligiendo estructura.

Y si tenemos tres cintas iguales, usamos un array de tres elementos de ese tipo. Para leer las piezas de la segunda cinta, escribimos el array, corchete, dos, cierra corchete, punto, y el campo.

## Variables globales

Creamos una lista de variables globales que se llame GVL Planta, y dentro, el array de cintas.

TwinCAT la crea con un atributo que obliga a poner el nombre de la lista delante. Así, cuando leas el código, sabrás siempre que esa variable es global.

Úsalas con moderación. Si todo el proyecto escribe en las mismas variables, encontrar un fallo es muy difícil.

## Nombres y organización

Dos hábitos que marcan la diferencia entre un proyecto profesional y uno que nadie quiere tocar.

El primero: un convenio de nombres. Una letra delante te dice el tipo. Be para booleanas, ene para enteros, efe para decimales. Y los tipos propios empiezan por E guion bajo, o ST guion bajo. Lo importante no es este convenio en concreto, sino usar uno, y siempre el mismo.

El segundo: carpetas. Tipos en DUTs, globales en GVLs, y los programas en POUs, separados por zonas de la máquina. Y MAIN solo llama a otros programas. La lógica vive en su sitio.

## Ejercicio y despedida

Te dejo un ejercicio para practicar todo esto.

Crea la enumeración y la estructura de la cinta, y la lista global con tres cintas. En MAIN, simula un sensor: cada vez que se active, suma una pieza a la primera cinta, pero solo si está en marcha. Y calcula el total de piezas de las tres cintas.

Para detectar el momento en que el sensor se activa, usa el bloque R TRIG, que da un pulso en el flanco de subida.

Tienes la solución en la lección escrita.

En la próxima lección construiremos nuestra primera máquina de estados. Nos vemos en TwinCademy.
