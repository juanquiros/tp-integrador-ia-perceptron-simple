# Guía Teórica Inicial

## Aprendizaje supervisado

El aprendizaje supervisado es un enfoque en el que un modelo aprende a partir de ejemplos ya etiquetados. Cada ejemplo incluye datos de entrada y la salida correcta esperada, de modo que el sistema intenta ajustar su comportamiento para aproximarse a esas respuestas.

## Clasificación binaria

La clasificación binaria consiste en decidir entre dos posibles clases o categorías. En este trabajo, las salidas posibles son `0` y `1`, que representan los valores lógicos falsedad y verdad.

## Perceptrón simple

El perceptrón simple es uno de los modelos más básicos dentro de la inteligencia artificial y las redes neuronales. Recibe entradas numéricas, las combina con pesos y produce una salida binaria según una regla de activación.

## Entradas, pesos, sesgo y salida

- Las entradas son los valores que recibe el modelo.
- Los pesos indican la importancia de cada entrada.
- El sesgo permite desplazar la decisión para ajustar mejor la clasificación.
- La salida es el resultado final luego de evaluar la combinación de entradas, pesos y sesgo.

## Función de activación

La función de activación define cómo se transforma el valor calculado por el perceptrón en una salida final. En el caso más simple, si el resultado supera un umbral, la salida es `1`; en caso contrario, es `0`.

## Tasa de aprendizaje

La tasa de aprendizaje controla cuánto se ajustan los pesos en cada corrección. Un valor muy alto puede volver inestable el aprendizaje, mientras que un valor muy bajo puede hacerlo demasiado lento.

## Épocas

Una época representa una pasada completa por todos los ejemplos del dataset. Normalmente se necesitan varias épocas para que el modelo tenga oportunidad de corregir sus errores.

## Error de clasificación

El error de clasificación aparece cuando la salida obtenida por el modelo no coincide con la salida esperada. Este error es la base para ajustar los pesos durante el entrenamiento.

## Separabilidad lineal

Un problema es linealmente separable cuando existe una línea recta, o un hiperplano en dimensiones mayores, capaz de dividir correctamente las clases. El perceptrón simple funciona bien solo en problemas que cumplen esta condición.

## Por qué XOR es importante como caso límite

La compuerta XOR es importante porque muestra una limitación clásica del perceptrón simple. Sus datos no pueden separarse con una sola línea recta, por lo que sirve como ejemplo claro de un problema que requiere una arquitectura más compleja o una estrategia distinta.
