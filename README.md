# Piedra, papel o tijera

## Nombre del proyecto

Proyecto Integrador: El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas.

Software desarrollado: Piedra, papel o tijera.

## Datos del grupo

- Integrante: Steffano Martin Palacios Herrera.
- Universidad: Universidad Internacional del Ecuador (UIDE).
- Asignatura: Lógica de Programación.
- Actividad: Proyecto Integrador.
- Fecha de entrega: 13 de diciembre de 2026.

## Introducción

Este proyecto es un juego de piedra, papel o tijera para la consola, desarrollado en Python. Elegí este juego porque sus reglas permiten practicar cómo un programa recibe datos, toma decisiones y registra resultados. El trabajo partió de los diagramas elaborados en la AA1 y se completó durante las ocho semanas del curso.

## Objetivo del sistema

Desarrollar un juego contra la computadora que aplique las reglas de piedra, papel o tijera y calcule las estadísticas de cada sesión, integrando los contenidos de las cuatro unidades de la asignatura.

## Funcionalidades

- Juego contra la computadora.
- Generación aleatoria de la jugada de la computadora.
- Validación de entradas: las opciones incorrectas se rechazan y no se cuentan como ronda.
- Aceptación de jugadas escritas en mayúsculas o con espacios.
- Determinación del ganador de cada ronda.
- Registro de victorias, derrotas y empates.
- Repetición de rondas hasta escribir «salir».
- Estadísticas finales con el porcentaje de victorias.

## Funciones principales del código

- `determinar_ganador()`: compara la jugada del jugador con la de la computadora y devuelve victoria, derrota o empate.
- `actualizar_marcador()`: devuelve una nueva tupla con el marcador actualizado, sin modificar la anterior.
- `calcular_estadisticas()`: calcula el total de rondas y el porcentaje de victorias, sin dividir entre cero.
- `mostrar_marcador()` y `mostrar_estadisticas()`: muestran los resultados en la pantalla.
- `jugar()`: contiene el ciclo `while`, valida la entrada con `continue` y termina con `break` al escribir «salir».

## Diagramas

- `Diagrama_Casos_de_Uso.png`: acciones del jugador con el sistema.
- `Diagrama_Flujo_AA1.png`: flujo de una partida.
- `Diagrama_Arquitectura.png`: componentes del software.
- `Diagrama_Flujo_General.rap`: flujo general en RAPTOR.
- `Diagrama_Validacion.rap`: validación de entradas en RAPTOR.

## Herramientas utilizadas

- Python.
- RAPTOR.
- GitHub.

## Contenidos aplicados

- Unidad 1: Análisis del problema, casos de uso, diagrama de flujo y arquitectura de software.
- Unidad 2: Diagramas en RAPTOR, configuración del entorno de Python y uso de GitHub.
- Unidad 3: Condicionales, operadores lógicos, ciclo `while`, validación de entradas y comentarios en el código.
- Unidad 4: Funciones puras, tuplas inmutables y separación entre cálculo y presentación.

## Ejecución del programa

Descargar el archivo `main.py` y ejecutar en la terminal:

    python main.py

## Resultados de las pruebas

- Sesión 1: seis rondas con una victoria, cuatro derrotas y un empate (16,67 % de victorias).
- Sesión 2: la entrada «hola» fue rechazada y «PIEDRA» fue aceptada; una ronda que terminó en empate.

## Impacto tecnológico

El juego muestra de inmediato el resultado de cada decisión, por lo que puede servir como ejemplo para practicar condiciones en una clase de programación. Su efecto sobre el aprendizaje no se ha evaluado.
