# Guion · Lección 06 · Tareas y entradas/salidas

Notas para el montaje (esta parte no se lee): cada sección `##` es un audio. Si tienes terminales EtherCAT, graba el Scan real en "Enlazar con el hardware"; si no, muestra solo el árbol de la instancia del PLC con las variables sin enlazar. Duración aproximada: 13 minutos.

## Bienvenida

Hola, y bienvenido a la lección seis de TwinCademy.

Hoy vamos a ver dos cosas que separan un ejercicio de una máquina de verdad. Cómo reparte TwinCAT el tiempo entre tareas. Y cómo se conecta el programa con los sensores y motores reales.

## Qué es una tarea

Una tarea ejecuta programas de forma periódica. Tiene dos datos importantes.

El tiempo de ciclo: cada cuánto se ejecuta. Se indica en ticks del tiempo base, que normalmente es un milisegundo. Diez ticks, diez milisegundos.

Y la prioridad: quién manda si dos tareas coinciden. Ojo, que aquí el número más bajo es el que más manda.

Para casi todo, la tarea de diez milisegundos que crea TwinCAT es suficiente.

## Cuándo añadir otra tarea

Añade una tarea rápida solo para algo que lo necesite de verdad, como contar pulsos de un encoder. Con alta prioridad, y muy poco código.

Y una tarea lenta para lo pesado: registros, comunicaciones, estadísticas. Con baja prioridad, para que no retrase el control.

Se crea en el nodo de sistema, en tareas. Después se referencia desde el proyecto PLC, y se le arrastra el programa que debe ejecutar.

## Reglas entre tareas

Tres reglas.

Cada variable la escribe una sola tarea. Las demás, solo leen.

Las tareas rápidas, cortas. Si una tarea tarda más que su ciclo, TwinCAT lo cuenta como exceso, y el control se vuelve irregular.

Y vigila la carga de la CPU en la configuración de tiempo real. Por debajo del cincuenta o sesenta por ciento, vas tranquilo.

## Entradas y salidas

Para conectar una variable a una entrada física, se declara con AT, por ciento I, asterisco. Y para una salida, AT, por ciento Q, asterisco.

El asterisco deja que TwinCAT asigne la dirección. Al compilar, estas variables aparecen en el árbol, bajo la instancia del PLC.

Un detalle de planta muy importante. Los pulsadores de paro y las setas se cablean normalmente cerrados. Así, si se corta un cable, la máquina para. Pero eso significa que en el PLC llegan como verdadero cuando no están pulsados.

## Enlazar con el hardware

Cuando tengas los terminales conectados, en dispositivos de entrada y salida pulsas escanear. TwinCAT encuentra el maestro EtherCAT y todos los terminales.

Después, en cada variable, eliges con qué canal está enlazada. Y activas la configuración.

Ese enlace se guarda en el proyecto, no en el código. Si mañana cambias un sensor de terminal, no tocas el programa.

## La capa de entradas y salidas

Y ahora, un consejo que te va a ahorrar muchas horas. La lógica de la cinta no debería leer directamente las entradas físicas.

Creamos un programa intermedio que copia las entradas a variables con nombre de proceso. Ahí invertimos los contactos normalmente cerrados, una sola vez. Y con un interruptor de simulación, en vez de leer el hardware, leemos variables que manejamos desde el ordenador.

Así puedes probar toda la máquina en tu mesa, sin un solo cable.

El orden en MAIN es siempre el mismo: leer entradas, ejecutar la lógica, escribir salidas.

## Ejercicio y despedida

El ejercicio: crea la lista de entradas y salidas de la cinta, el programa de la capa de entradas y salidas con modo simulación, y ordena las llamadas en MAIN. Y como extra, una tarea lenta que cuente las horas de marcha.

Tienes una pista en la lección escrita.

En la próxima lección, la última del curso, juntaremos todo en un proyecto completo. Nos vemos en TwinCademy.
