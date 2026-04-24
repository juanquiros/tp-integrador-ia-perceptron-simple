# TP Integrador IA I - Perceptrón Simple

## Descripción breve del proyecto

Este proyecto corresponde al trabajo práctico integrador de Inteligencia Artificial I 2026. La propuesta se enfoca en estudiar el funcionamiento de un perceptrón simple aplicado al análisis de compuertas lógicas clásicas.

## Objetivo académico

Comprender, implementar y analizar el comportamiento de un perceptrón simple en problemas de clasificación binaria, usando compuertas lógicas como casos de estudio didácticos y defendibles en un coloquio.

## Alcance inicial

En este primer sprint se prepara la estructura base del proyecto, la documentación inicial, la organización de datasets y una ejecución básica por consola. Todavía no se implementa el entrenamiento del perceptrón ni una interfaz gráfica avanzada.

## Funcionalidades previstas

- Cargar datasets de compuertas lógicas.
- Seleccionar una compuerta desde consola.
- Mostrar entradas y salidas esperadas.
- Implementar manualmente el entrenamiento de un perceptrón simple en sprints posteriores.
- Analizar resultados de clasificación.
- Incorporar visualizaciones y mejoras de presentación en etapas futuras.

## Estructura del proyecto

```text
tp_perceptron_ia/
├── datos/
│   └── compuertas.py
├── docs/
│   └── guia_teorica_inicial.md
├── src/
│   ├── __init__.py
│   ├── configuracion.py
│   └── utilidades.py
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## Requisitos

- Python 3.10 o superior.
- No se utilizan librerías de aprendizaje automático.
- Las dependencias adicionales se incorporarán en sprints futuros solo si el proyecto las necesita.

## Forma de ejecución inicial

Desde la carpeta `tp_perceptron_ia`, ejecutar:

```bash
python main.py
```

El programa mostrará el título del trabajo, las compuertas disponibles y permitirá consultar el dataset de una compuerta elegida.

## Aclaración conceptual sobre XOR

La compuerta XOR se incluye como caso de análisis porque no es linealmente separable. Esto la vuelve especialmente importante para mostrar una limitación del perceptrón simple y fundamentar por qué no todos los problemas binarios pueden resolverse con este modelo.

## Estado del desarrollo

Este sprint deja preparada la base inicial del proyecto. La estructura, la documentación y los datasets ya están listos, pero el entrenamiento del perceptrón y las visualizaciones se implementarán en los siguientes sprints.
