# Cómo ejecutar SADIA desde cero

Esta guía es para alguien que está empezando en programación. No necesitas saber mucho: solo sigue los pasos en orden.

> SADIA es un asistente de voz para Windows. Escucha por el micrófono, convierte tu voz a texto, revisa sus comandos guardados y usa Ollama con el modelo `llama3` para responder.

## Antes de empezar

Necesitas:

- Una computadora con **Windows 10 u 11**.
- Micrófono y bocinas o audífonos.
- Internet la primera vez, para descargar Python, Ollama, el modelo `llama3` y las librerías de Python.
- Paciencia la primera vez: descargar el modelo puede tardar.

## Paso 1: instalar Python

1. Entra a <https://www.python.org/downloads/windows/>.
2. Descarga una versión de Python 3.11 o 3.12.
3. Abre el instalador.
4. Muy importante: marca la casilla **“Add python.exe to PATH”** antes de instalar.
5. Termina la instalación.

Para comprobar que quedó bien, abre PowerShell y escribe:

```powershell
python --version
```

Debe responder algo parecido a:

```text
Python 3.12.x
```

Si dice que `python` no se reconoce, prueba con:

```powershell
py --version
```

Si `py` sí funciona, en los pasos siguientes usa `py main.py` en lugar de `python main.py`.

## Paso 2: instalar Ollama y descargar llama3

Ollama es el programa que ejecuta el modelo de inteligencia artificial en tu propia computadora.

1. Entra a <https://ollama.com/download/windows>.
2. Descarga e instala Ollama.
3. Abre PowerShell.
4. Descarga el modelo que usa SADIA:

```powershell
ollama pull llama3
```

Esto se hace **una sola vez**. Cuando termine, puedes comprobar que el modelo está descargado con:

```powershell
ollama list
```

En la lista debe aparecer `llama3`.

Deja Ollama abierto o corriendo en segundo plano cuando uses SADIA.

## Paso 3: descargar este proyecto completo

No descargues solamente `main.py`. SADIA necesita todas sus carpetas.

1. Entra al repositorio: <https://github.com/EfrenAlexander-Robles/AI-Model>
2. Pulsa el botón verde **Code**.
3. Pulsa **Download ZIP**.
4. Busca el ZIP descargado y descomprímelo.
5. Abre la carpeta descomprimida.
6. Dentro vas a ver una carpeta llamada `sadia`. Entra a esa carpeta.

Dentro de `sadia` debe estar el archivo principal:

```text
main.py
```

## Paso 4: abrir PowerShell dentro de la carpeta sadia

Estando dentro de la carpeta `sadia`, haz clic en la barra de direcciones del Explorador de archivos, escribe:

```text
powershell
```

y pulsa Enter.

Se abrirá una ventana de PowerShell ya ubicada en esa carpeta. Esto es importante: el comando siguiente debe ejecutarse desde dentro de `sadia`, no desde Descargas ni desde la carpeta principal del ZIP.

## Paso 5: ejecutar SADIA

En PowerShell escribe:

```powershell
python main.py
```

Si en tu computadora `python` no funcionó pero `py` sí, escribe:

```powershell
py main.py
```

### ¿Qué pasa la primera vez?

`main.py` revisa automáticamente las librerías que SADIA necesita:

- `pyttsx3`
- `SpeechRecognition`
- `PyAudio`
- `requests`
- `rapidfuzz`
- `winapps`

Si falta alguna, la instala solo con `pip`. Por eso la primera vez puede tardar unos minutos y vas a ver texto de instalación en la ventana.

Si ya están todas instaladas, no reinstala nada. Solo imprime que ya están instaladas y SADIA arranca normal.

## Paso 6: hablar con SADIA

Cuando arranque, SADIA debe saludar:

```text
Hola, ¿en qué puedo ayudarte?
```

Después se queda escuchando. Habla cerca del micrófono y espera su respuesta.

Para terminar, di:

```text
salir
```

También puedes detenerlo con `Ctrl + C` en la ventana de PowerShell.

## Problemas comunes

### “python no se reconoce como un comando”

Python no quedó agregado al PATH o no se instaló bien. Prueba:

```powershell
py main.py
```

Si tampoco funciona, reinstala Python marcando **“Add python.exe to PATH”**.

### Error al consultar Ollama

Revisa estas tres cosas:

1. Ollama está instalado.
2. Ollama está abierto o corriendo.
3. Descargaste el modelo con `ollama pull llama3`.

### SADIA no escucha o no entiende

- Revisa que Windows tenga permiso para usar el micrófono.
- Elige el micrófono correcto en la configuración de sonido de Windows.
- Habla cerca del micrófono y sin mucho ruido.
- El reconocimiento de voz usa un servicio de Google, así que necesitas internet para esa parte.

### Falla al instalar PyAudio

PyAudio a veces es la librería más delicada en Windows. Prueba con Python 3.11 o 3.12, que suelen tener instaladores compatibles ya preparados.

### Error al cargar entrenamiento

El archivo de comandos guardados debe estar en:

```text
sadia/memoria/entrenamiento.json
```

No muevas ni renombres esa carpeta si no sabes qué estás cambiando.

## Qué archivos NO necesitas ejecutar para usar SADIA

Para usar el asistente de voz, el único archivo principal es:

```text
sadia/main.py
```

No necesitas ejecutar todavía:

- `sadia/api/app.py`: es una API Flask separada.
- `sadia/cliente/`: es un cliente React incompleto.
- `modelo/generar_transformer.py`: es el Transformer propio de Efren, pero en este repositorio no viene el archivo entrenado `modelo_entrenado.pth`, así que esa parte todavía no se puede usar directo al descargar.

## Resumen rápido

```text
Instalar Python
        ↓
Instalar Ollama
        ↓
ollama pull llama3
        ↓
Descargar el ZIP completo
        ↓
Entrar a la carpeta sadia
        ↓
python main.py
        ↓
Hablar con SADIA
```

Repositorio para compartir: <https://github.com/EfrenAlexander-Robles/AI-Model>
