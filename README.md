# TP Integrador IA I - Perceptron Simple

## Descripcion breve del proyecto

Este proyecto corresponde al trabajo practico integrador de Inteligencia Artificial I 2026. La propuesta se enfoca en estudiar el funcionamiento de un perceptron simple aplicado al analisis de compuertas logicas clasicas.

## Objetivo academico

Comprender, implementar y analizar el comportamiento de un perceptron simple en problemas de clasificacion binaria, usando compuertas logicas como casos de estudio didacticos y defendibles en un coloquio.

## Alcance inicial

En el primer sprint se preparo la estructura base del proyecto, la documentacion inicial, la organizacion de datasets y una ejecucion basica por consola. En este segundo sprint se incorpora el entrenamiento manual del perceptron simple.

## Funcionalidades previstas

- Cargar datasets de compuertas logicas.
- Seleccionar una compuerta desde consola.
- Entrenar un perceptron simple sin librerias de machine learning.
- Mostrar pesos, sesgo, error por epoca y resultados finales.
- Analizar la convergencia del modelo segun la compuerta elegida.
- Incorporar visualizaciones y mejoras de presentacion en etapas futuras.

## Estructura del proyecto

```text
tp_perceptron_ia/
|-- datos/
|   |-- __init__.py
|   `-- compuertas.py
|-- docs/
|   `-- guia_teorica_inicial.md
|-- src/
|   |-- __init__.py
|   |-- configuracion.py
|   |-- perceptron.py
|   `-- utilidades.py
|-- .gitignore
|-- main.py
|-- README.md
`-- requirements.txt
```

## Requisitos

- Python 3.10 o superior.
- No se utilizan librerias de aprendizaje automatico.
- Las dependencias adicionales se incorporaran en sprints futuros solo si el proyecto las necesita.

## Forma de ejecucion inicial

Desde la carpeta `tp_perceptron_ia`, ejecutar:

```bash
python main.py
```

El programa muestra el titulo del trabajo, las compuertas disponibles, permite elegir una y luego entrena el perceptron con ese dataset.

## Aclaracion conceptual sobre XOR

La compuerta XOR se incluye como caso de analisis porque no es linealmente separable. Esto la vuelve especialmente importante para mostrar una limitacion del perceptron simple y fundamentar por que no todos los problemas binarios pueden resolverse con este modelo.

## Sprint 2 - Perceptron Simple

En este sprint se implementa manualmente el nucleo del perceptron simple. El proyecto ahora puede entrenar un modelo basico con los datasets de compuertas logicas, calcular predicciones, ajustar pesos y sesgo, y mostrar el error acumulado de cada epoca.

### Que se implemento

- Clase `PerceptronSimple` en `src/perceptron.py`.
- Funcion de activacion tipo escalon.
- Prediccion manual mediante suma ponderada.
- Regla de aprendizaje para ajustar pesos y sesgo.
- Historial de error por epoca.
- Integracion del entrenamiento en `main.py`.
- Visualizacion en consola de resultados finales por cada entrada.

### Como ejecutar el programa

Desde la carpeta `tp_perceptron_ia`, ejecutar:

```bash
python main.py
```

Luego se debe escribir el nombre de una compuerta para entrenar el perceptron con su dataset correspondiente.

### Que representa el error por epoca

El error por epoca representa la suma de los errores absolutos cometidos por el perceptron al recorrer todas las muestras del dataset una vez. Si ese valor llega a `0`, significa que durante esa epoca clasifico correctamente todos los ejemplos.

### Por que el entrenamiento puede converger o no

Cuando los datos son linealmente separables, el perceptron simple puede ajustar sus pesos hasta encontrar una frontera de decision adecuada. Esto ocurre con compuertas como AND, OR, NAND, NOR y NOT. En cambio, XOR no es linealmente separable, por lo que el entrenamiento puede no converger aunque se repitan las epocas.

### Estado de las visualizaciones

Todavia no se implementaron visualizaciones graficas ni interfaces avanzadas. En esta etapa el enfoque sigue puesto en comprender y defender el algoritmo base.

## Estado del desarrollo

La base del proyecto ya permite cargar datasets, entrenar el perceptron simple y analizar su comportamiento desde consola. Las visualizaciones y mejoras de interfaz quedaran para sprints posteriores.
