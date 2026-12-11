# Guion · Lección 01 · Instalar TwinCAT 3 y tu primer programa

Notas para el montaje (esta parte no se lee): cada sección `##` es un audio. Graba la pantalla siguiendo el audio de cada sección y únelos en el editor. Duración total aproximada: 12 a 15 minutos.

## Bienvenida

Hola, y bienvenido a TwinCademy, formación de TwinCAT 3 en español.

En esta primera lección vamos a hacer tres cosas. Instalar TwinCAT 3 en tu ordenador. Crear tu primer proyecto. Y poner en marcha un pequeño programa que hace parpadear una luz.

No necesitas ningún hardware. Todo lo vamos a hacer en tu propio PC, en simulación.

## Qué es TwinCAT 3

TwinCAT 3 es el entorno de Beckhoff para controlar máquinas desde un PC industrial.

Tiene dos partes que conviene distinguir desde el principio.

La primera es XAE. Es el entorno de programación, donde escribimos el código. Está basado en Visual Studio.

La segunda es XAR. Es el runtime, es decir, el PLC que ejecuta el programa en tiempo real.

Lo interesante para aprender es que tu ordenador puede hacer las dos cosas a la vez. Programas en él, y él mismo hace de PLC.

## Descargar e instalar

Vamos a la web de Beckhoff, a la sección de descargas de TwinCAT 3. La descarga es gratuita, aunque puede que te pida crear una cuenta.

En las versiones actuales, la instalación se hace con el gestor de paquetes de TwinCAT. Instalas el gestor, y desde él eliges el entorno de programación y el runtime.

Si no tienes Visual Studio, no pasa nada. Se instala una versión ya preparada, que se llama XAE Shell.

Un consejo: si puedes, usa un ordenador o una máquina virtual solo para TwinCAT. El runtime en tiempo real toca la configuración de Windows, y es mejor tenerlo separado.

Cuando termine, reinicia el equipo.

## Crear el proyecto

Abrimos TwinCAT. Vamos a File, New, Project, y elegimos TwinCAT XAE Project, en formato XML.

Le ponemos un nombre. Por ejemplo, Leccion cero uno. Y pulsamos Create.

Ahora, en el explorador de la solución, buscamos el nodo PLC. Clic derecho, Add New Item, y elegimos Standard PLC Project.

TwinCAT nos ha creado tres cosas. Un programa llamado MAIN, donde vamos a escribir. Una tarea, la PlcTask, que ejecuta ese programa cada diez milisegundos. Y las librerías básicas, donde están, por ejemplo, los temporizadores.

## Cómo piensa un PLC

Antes de escribir código, una idea clave.

Un PLC no ejecuta el programa una vez y termina. Lo ejecuta una y otra vez, en cada ciclo.

En cada ciclo hace tres cosas: lee las entradas, ejecuta el programa de arriba abajo, y escribe las salidas.

Por eso, en un PLC, el código nunca se queda esperando. Si algo tiene que durar medio segundo, usamos un temporizador, y lo consultamos en cada ciclo.

## El primer programa

Abrimos MAIN. Arriba declaramos las variables, y abajo va el código.

Declaramos tres variables. Un temporizador, de tipo TON, que llamamos parpadeo. Una variable booleana, la luz. Y un contador.

Ahora el código. Llamamos al temporizador con un tiempo de quinientos milisegundos. Y le decimos que su entrada esté activa mientras su salida no lo esté.

¿Por qué así? Porque cuando el tiempo se cumple, la salida se activa. En el ciclo siguiente la entrada se desactiva, y el temporizador se reinicia solo. El resultado es un pulso cada medio segundo.

Después, cada vez que llega ese pulso, invertimos la luz y sumamos uno al contador.

Tienes el código completo en la lección escrita, para copiarlo.

## Activar y ejecutar

Primero compilamos. Build, Build Solution. Comprobamos que no hay errores.

Arriba elegimos el destino Local, que es nuestro propio ordenador.

Pulsamos Activate Configuration. TwinCAT nos pide una licencia. Elegimos la licencia de prueba de siete días, escribimos el código que nos muestra, y aceptamos. Cuando caduque, se puede volver a generar.

Aceptamos reiniciar en modo Run. El icono de TwinCAT, en la barra de Windows, se pone verde.

Por último, pulsamos Login, y después Start.

Y ahí lo tenemos. Junto a cada variable vemos su valor en tiempo real. La luz cambia cada medio segundo, y el contador no para de subir.

## Herramientas de depuración

Antes de terminar, cuatro herramientas que vas a usar siempre.

Write values sirve para cambiar el valor de una variable una vez, desde el ordenador.

Force values fija un valor y lo mantiene, aunque el programa intente cambiarlo.

Los puntos de interrupción paran el programa en una línea, para ver qué está pasando.

Y la ventana Watch te permite agrupar las variables que te interesan.

Un aviso importante: en simulación puedes forzar lo que quieras. En una máquina real, forzar o parar el programa altera el control. Hazlo solo con la máquina en condiciones seguras.

## Ejercicio y despedida

Te dejo un ejercicio. Haz que la luz solo parpadee si una variable de marcha está activa. Añade un reset para poner el contador a cero. Y haz que, al llegar a veinte, la luz se quede apagada.

Tienes una solución en la lección escrita, pero inténtalo antes de mirarla.

En la próxima lección veremos los tipos de datos y cómo organizar un proyecto para que crezca sin volverse un lío.

Nos vemos en TwinCademy.
