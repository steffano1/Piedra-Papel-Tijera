
# Documentación técnica - Proyecto Integrador

## 1. Descripción del sistema

Aplicación interactiva de piedra, papel o tijera desarrollada en Python que permite jugar contra la computadora, registrar resultados y consultar estadísticas mediante una interfaz de consola.

## 2. Estructura del programa

- determinar_ganador(): determina el resultado de cada ronda.
- actualizar_marcador(): genera un nuevo marcador.
- calcular_estadisticas(): calcula el total de rondas y el porcentaje de victorias.
- mostrar_marcador(): presenta los resultados acumulados.
- mostrar_estadisticas(): presenta las estadísticas finales.
- jugar(): controla la ejecución del programa.

## 3. Programación funcional

Se incorporaron funciones puras y tuplas inmutables para separar el procesamiento de datos de la interacción con el usuario.

Esta organización facilita la comprensión, el mantenimiento y las pruebas del código.

## 4. Pruebas de funcionamiento

### Primera sesión

- Rondas válidas: 6.
- Victorias: 1.
- Derrotas: 4.
- Empates: 1.
- Porcentaje de victorias: 16,67 %.

### Segunda sesión

- Entrada incorrecta "hola": rechazada correctamente.
- Entrada en mayúsculas "PIEDRA": aceptada correctamente.
- Rondas válidas: 1.
- Victorias: 0.
- Derrotas: 0.
- Empates: 1.
- Porcentaje de victorias: 0,00 %.

## 5. Análisis de resultados

Las pruebas manuales permitieron comprobar el funcionamiento del marcador, la validación de entradas, la repetición de rondas y el cálculo de estadísticas.

Los resultados fueron coherentes con las reglas del juego y las operaciones matemáticas aplicadas.

## 6. Implicaciones y limitaciones

El sistema explora la gamificación como recurso para practicar el razonamiento lógico y la interpretación de resultados.

Sus principales limitaciones son:

- Interfaz exclusivamente de consola.
- Ausencia de almacenamiento permanente.
- No dispone de modo multijugador.
- Las pruebas realizadas no permiten demostrar una mejora del aprendizaje.

## 7. Conclusiones

El software integra los conocimientos de las cuatro unidades de la asignatura mediante el diseño funcional, la arquitectura, las estructuras lógicas y la programación funcional.

Las pruebas realizadas evidencian el funcionamiento de las principales características del sistema, aunque no constituyen una evaluación exhaustiva.
