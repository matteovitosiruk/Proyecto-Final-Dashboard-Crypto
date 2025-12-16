Visualizador de Criptomonedas para Ciencia de Datos

# Descripción

Este proyecto es una herramienta de consola interactiva desarrollada en Python que permite visualizar el historial de precios de criptomonedas en tiempo real. Utiliza la API pública de CoinGecko para obtener datos financieros y genera gráficos evolutivos con estilo profesional, permitiendo además la exportación de reportes en formato CSV.

El objetivo principal es demostrar la aplicación de buenas prácticas de programación, modularización y consumo de APIs en un entorno de Ciencia de Datos.

# Características

Consulta en Tiempo Real: Conexión directa a la API de CoinGecko (sin necesidad de API Key).

Gráficos Interactivos: Visualización con matplotlib que incluye tooltips al pasar el mouse (si la librería opcional está disponible).

Interfaz de Consola Moderna: Menús estéticos usando la librería rich.

Persistencia de Datos: Opción para guardar el historial consultado en archivos .csv dentro de la carpeta reportes/.

Manejo de Errores: Sistema robusto que previene cierres inesperados ante fallos de conexión o librerías faltantes.

# Requisitos del Sistema

Python 3.8 o superior.

Conexión a Internet (para consultar la API).

Sistema Operativo: Windows, macOS o Linux.

# Instalación y Ejecución

Sigua estos pasos para ejecutar el proyecto localmente:

1. Clonar el repositorio

Descarga el código fuente o clona este repositorio:

git clone <URL_DEL_REPOSITORIO>
cd proyecto_crypto


2. Configurar el Entorno Virtual (venv)

El uso de un entorno virtual es obligatorio para mantener las dependencias aisladas.

En Windows:

python -m venv venv
venv\Scripts\activate


En macOS / Linux:

python3 -m venv venv
source venv/bin/activate


(Deberías ver (venv) al inicio de tu terminal).

3. Instalar Dependencias

Instala las librerías externas necesarias (requests, matplotlib, rich, etc.) listadas en el archivo de requisitos:

pip install -r requirements.txt


4. Ejecutar la Aplicación

python main.py


# Estructura del Proyecto

El código ha sido modularizado para facilitar su mantenimiento y escalabilidad:

Archivo

Descripción

main.py

Controlador Principal. Gestiona el menú, la interacción con el usuario y la visualización de gráficos.

api_manager.py

Módulo de Conexión. Encapsula la lógica para realizar peticiones HTTP a la API de CoinGecko.

data_processing.py

Módulo de Procesamiento. Se encarga de la lógica de guardado y exportación de archivos CSV.

requirements.txt

Lista de librerías externas necesarias para reproducir el entorno.

# Buenas Prácticas Aplicadas

PEP 8: El código sigue las guías de estilo estándar de Python (nombres de variables, espaciado, imports).

Docstrings: Todas las funciones cuentan con documentación integrada (PEP 257) explicando sus argumentos y retornos.

Manejo de Excepciones: Uso de bloques try-except para gestionar errores de red y dependencias opcionales.

# Autor

Matteo Siruk 

Carrera: Ciencia de Datos

Materia: Programación 
