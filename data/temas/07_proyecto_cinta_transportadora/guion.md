# Guion · Lección 07 · Proyecto final: cinta transportadora completa

Notas para el montaje (esta parte no se lee): cada sección `##` es un audio. En "Probarlo todo" graba la simulación real: piezas pasando, seta, rearme y atasco, con la vista online de FB_Cinta. Duración aproximada: 18 a 20 minutos.

## Bienvenida

Hola, y bienvenido a la última lección del curso TwinCAT 3 desde cero.

Hoy juntamos todo lo aprendido en un proyecto completo: una cinta transportadora con arranque avisado, contador de piezas, detección de atascos, alarmas, y un modo de simulación para probarla sin hardware.

Al terminar, tendrás un proyecto con la estructura que se usa en máquinas reales.

## Qué tiene que hacer

Repasemos los requisitos.

Con marcha, suena una bocina tres segundos y arranca el motor. Con paro, el motor sigue dos segundos para vaciar la cinta.

Contamos las piezas que pasan. Si el sensor está tapado más de cinco segundos, es un atasco.

La seta y el térmico paran la cinta al instante. Las alarmas se quedan memorizadas, con una luz intermitente, hasta que se rearma. Y el rearme solo funciona si la causa ha desaparecido.

## La arquitectura

La estructura tiene cuatro capas.

Una lista de variables solo para el hardware. Un programa que lee esas entradas, o la simulación, y las convierte en señales limpias. La lógica de la cinta, en un bloque de función. Y un programa que escribe las salidas.

MAIN solo llama a los tres programas, en orden: leer, lógica, escribir.

## Los tipos y las variables

Creamos la enumeración con cinco estados: parada, arrancando, marcha, parando y fallo. Y una estructura con las tres alarmas: seta, térmico y atasco.

En la lista de hardware, cada entrada lleva un comentario que dice si es normalmente abierta o cerrada.

Y en la lista de proceso, las señales ya tienen sentido: verdadero significa que algo está pasando.

## La capa de entradas y salidas

En el programa de lectura, si estamos en simulación, copiamos las variables que manejamos desde el ordenador. Y además, simulamos las piezas: con el motor en marcha, pasa una pieza cada dos segundos. Con otra variable podemos provocar un atasco.

Si no estamos en simulación, leemos el hardware, e invertimos aquí, una sola vez, los contactos normalmente cerrados.

## El bloque de la cinta

El bloque de la cinta tiene cuatro partes, siempre en el mismo orden.

Primero, los flancos y la detección del atasco.

Segundo, las alarmas. Se memorizan, y al rearmar, cada una toma el valor actual de su causa. Si la seta sigue pulsada, la alarma se queda.

Tercero, la máquina de estados. Los fallos, antes del CASE. Y en cada estado, solo esperar y decidir.

Y cuarto, los temporizadores y las salidas, en un solo sitio.

Los tiempos son entradas del bloque, con un valor por defecto. Así se ajustan sin tocar el código.

## Probarlo todo

Un proyecto no está terminado hasta que se prueba. En la lección tienes un plan de pruebas con diez puntos. Vamos a pasarlo.

Marcha: suena la bocina, y a los tres segundos arranca el motor. Las piezas empiezan a contar.

Pulsamos la seta: fallo inmediato, motor parado, luz parpadeando. Rearmamos con la seta pulsada: sigue en fallo. Soltamos la seta y rearmamos: parada.

Y provocamos un atasco: a los cinco segundos, fallo por atasco.

Todo funciona.

## Hacia la máquina real

Antes de conectarlo a una máquina real, cuatro pasos.

Enlaza las variables de hardware y comprueba cada entrada, sin energía de potencia. Desactiva la simulación y repite el plan de pruebas en vacío. Recuerda que la seguridad real va por el circuito de seguridad. Y guarda todo en Git: código, diagramas y plan de pruebas.

## Despedida

Enhorabuena. Has terminado TwinCAT 3 desde cero.

Ya sabes instalar TwinCAT, programar en Structured Text, diseñar máquinas de estados, crear tus propios bloques, organizar tareas y entradas y salidas, y probar un proyecto completo.

En la lección tienes tres retos para seguir practicando. Y en el próximo curso, Structured Text práctico, entraremos en la programación orientada a objetos y en los patrones de una máquina profesional.

Gracias por llegar hasta aquí. Nos vemos en TwinCademy.
