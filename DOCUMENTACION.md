# Documentación del proyecto: Piedra, papel o tijera

## 1. Análisis y evidencia

Para el desarrollo del proyecto se utilizaron Python, Visual Studio Code, RAPTOR y GitHub.

La documentación oficial de Python presenta estructuras condicionales, bucles y funciones que permiten organizar algoritmos. Se seleccionó este lenguaje por su sintaxis comprensible y su adecuación a los objetivos de la asignatura.

RAPTOR permite representar y ejecutar algoritmos mediante diagramas de flujo. Sin embargo, su funcionamiento no es completamente equivalente al de Python, por lo que fue necesario comprobar ambas implementaciones de manera independiente.

GitHub permitió registrar las diferentes etapas del desarrollo mediante commits. Aunque el historial facilita el seguimiento de los cambios, no garantiza por sí solo la calidad del software, por lo que también se realizaron pruebas de funcionamiento.

## 2. Posición del estudiante

Considero que la planificación mediante diagramas de flujo facilita la comprensión de un problema antes de desarrollar su solución informática.

Mi propuesta consistió en transformar un juego tradicional en un programa interactivo, organizado y capaz de proporcionar información sobre el rendimiento del jugador.

Se priorizó una interfaz de consola para concentrar el desarrollo en la lógica de programación. Esta decisión limita la presentación visual del juego, pero facilita su comprensión y mantenimiento.

## 3. Adquisición de competencias

Durante el desarrollo se aplicaron los siguientes conocimientos:

- Variables y listas.
- Operadores lógicos y aritméticos.
- Estructuras condicionales if, elif y else.
- Estructuras repetitivas mediante while.
- Validación de entradas.
- Generación de valores aleatorios.
- Contadores y funciones.
- Pruebas de funcionamiento y control de versiones.

La evaluación del programa permitió identificar oportunidades de mejora y transformar el código inicial en una solución más organizada.

## 4. Evaluación de alternativas y aceptación de contradicciones

Inicialmente, el programa se desarrolló mediante una estructura secuencial. Aunque esta alternativa era sencilla, concentraba todas las instrucciones en un mismo bloque.

Posteriormente, se implementaron funciones independientes para determinar el ganador, mostrar el marcador, presentar las estadísticas y ejecutar el juego.

También se consideró utilizar números para representar las jugadas, como se realizó internamente en RAPTOR. Sin embargo, en Python se utilizó random.choice para seleccionar directamente una opción de la lista, reduciendo la cantidad de instrucciones necesarias.

Estas decisiones permitieron integrar diferentes enfoques de programación y seleccionar los más adecuados para cada herramienta.

## 5. Pensamiento innovador

Como mejora del juego tradicional, se incorporaron las siguientes funcionalidades:

- Marcador actualizado después de cada partida.
- Registro de victorias, derrotas y empates.
- Cálculo del total de partidas jugadas.
- Porcentaje de victorias.
- Validación de entradas incorrectas.
- Prevención de divisiones entre cero.

Estas mejoras convierten una partida individual en una experiencia interactiva que permite al usuario conocer su rendimiento durante toda la sesión.

## 6. Vinculación, síntesis y transformación

Los diagramas desarrollados en RAPTOR sirvieron como representación de la lógica principal del juego.

Los símbolos Input y Output se relacionan con las instrucciones input y print de Python. Los símbolos Selection representan las estructuras condicionales, mientras que Loop se relaciona con el bucle while.

En la versión final, esta lógica se complementó con funciones, contadores y operaciones matemáticas para obtener una solución modular con estadísticas de rendimiento.

Los diagramas conservados en el repositorio representan la etapa inicial del proyecto, mientras que el código actualizado evidencia su evolución.

## 7. Pruebas y evaluación de resultados

Se realizaron pruebas para comprobar:

- Selección de las tres jugadas disponibles.
- Determinación de victorias, derrotas y empates.
- Validación de entradas incorrectas.
- Repetición y finalización de partidas.
- Acumulación de resultados.
- Cálculo de estadísticas finales.
- Finalización sin jugar ninguna partida.

En una prueba de la versión final se obtuvieron los siguientes resultados:

- Partidas jugadas: 14.
- Victorias: 4.
- Derrotas: 6.
- Empates: 4.
- Porcentaje de victorias: 28,57 %.

Los resultados permitieron comprobar la coherencia entre los contadores y las estadísticas generadas.

## 8. Conclusiones

El desarrollo del proyecto permitió aplicar los conocimientos de lógica de programación mediante la creación de un software funcional.

La combinación de diagramas de flujo, programación en Python y control de versiones facilitó la organización y evolución del proyecto.

Se concluye que la planificación, la modularidad y las pruebas de funcionamiento son elementos fundamentales para mejorar la calidad del software.

Como futuras mejoras, se podría incorporar una interfaz gráfica, almacenamiento permanente de estadísticas y diferentes modalidades de juego.

## 9. Referencias bibliográficas

- Python Software Foundation. (s. f.). More Control Flow Tools. https://docs.python.org/3/tutorial/controlflow.html

- Python Software Foundation. (s. f.). Random — Generate pseudo-random numbers. https://docs.python.org/3/library/random.html

- Carlisle, M. (s. f.). RAPTOR — Flowchart Interpreter. https://raptor.martincarlisle.com/

- GitHub. (s. f.). Using the activity view to see changes to a repository. https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/using-the-activity-view-to-see-changes-to-a-repository
