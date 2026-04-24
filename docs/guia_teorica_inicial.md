# Guia Teorica Inicial

## Aprendizaje supervisado

El aprendizaje supervisado es un enfoque en el que un modelo aprende a partir de ejemplos ya etiquetados. Cada ejemplo incluye datos de entrada y la salida correcta esperada, de modo que el sistema intenta ajustar su comportamiento para aproximarse a esas respuestas.

## Clasificacion binaria

La clasificacion binaria consiste en decidir entre dos posibles clases o categorias. En este trabajo, las salidas posibles son `0` y `1`, que representan los valores logicos falsedad y verdad.

## Perceptron simple

El perceptron simple es uno de los modelos mas basicos dentro de la inteligencia artificial y las redes neuronales. Recibe entradas numericas, las combina con pesos y produce una salida binaria segun una regla de activacion.

## Entradas, pesos, sesgo y salida

- Las entradas son los valores que recibe el modelo.
- Los pesos indican la importancia de cada entrada.
- El sesgo permite desplazar la decision para ajustar mejor la clasificacion.
- La salida es el resultado final luego de evaluar la combinacion de entradas, pesos y sesgo.

## Funcion de activacion

La funcion de activacion define como se transforma el valor calculado por el perceptron en una salida final. En el caso mas simple, si el resultado supera un umbral, la salida es `1`; en caso contrario, es `0`.

## Tasa de aprendizaje

La tasa de aprendizaje controla cuanto se ajustan los pesos en cada correccion. Un valor muy alto puede volver inestable el aprendizaje, mientras que un valor muy bajo puede hacerlo demasiado lento.

## Epocas

Una epoca representa una pasada completa por todos los ejemplos del dataset. Normalmente se necesitan varias epocas para que el modelo tenga oportunidad de corregir sus errores.

## Error de clasificacion

El error de clasificacion aparece cuando la salida obtenida por el modelo no coincide con la salida esperada. Este error es la base para ajustar los pesos durante el entrenamiento.

## Separabilidad lineal

Un problema es linealmente separable cuando existe una linea recta, o un hiperplano en dimensiones mayores, capaz de dividir correctamente las clases. El perceptron simple funciona bien solo en problemas que cumplen esta condicion.

## Por que XOR es importante como caso limite

La compuerta XOR es importante porque muestra una limitacion clasica del perceptron simple. Sus datos no pueden separarse con una sola linea recta, por lo que sirve como ejemplo claro de un problema que requiere una arquitectura mas compleja o una estrategia distinta.

## Regla de aprendizaje del perceptron

### Suma ponderada

La suma ponderada consiste en multiplicar cada entrada por su peso y luego sumar esos resultados junto con el sesgo. Ese valor resume la influencia conjunta de todas las entradas sobre la decision del modelo.

### Funcion escalon

La funcion escalon transforma la suma ponderada en una salida binaria. Si el valor obtenido alcanza o supera el umbral, la salida es `1`. Si queda por debajo, la salida es `0`.

### Error de clasificacion

El error de clasificacion se calcula comparando la salida esperada con la salida predicha. En forma simple:

`error = salida_esperada - salida_predicha`

Si el error es distinto de cero, significa que el modelo clasifico mal esa muestra y necesita corregirse.

### Actualizacion de pesos

Cada peso se actualiza en funcion del error, de la tasa de aprendizaje y del valor de la entrada asociada. Asi, las entradas que participaron en una clasificacion incorrecta pueden modificar su influencia para acercar la respuesta futura al valor esperado.

### Actualizacion del sesgo

El sesgo tambien se ajusta cuando hay error. Esto permite mover la frontera de decision general del modelo sin depender de una entrada puntual.

### Convergencia

Se dice que el perceptron converge cuando alcanza una epoca con error total cero. Eso indica que pudo clasificar correctamente todas las muestras del dataset. Esta convergencia suele lograrse en problemas linealmente separables, pero no esta garantizada en casos como XOR.
