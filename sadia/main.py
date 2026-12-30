# Archivo: main.py
"""Punto de entrada principal de SADIA.

Antes de importar el asistente, revisa las librerías necesarias.
Si falta alguna, la instala con pip usando el mismo Python que
está ejecutando este archivo. Si ya están todas, no reinstala nada.
"""

import importlib
import importlib.util
import subprocess
import sys


# Nombre para importar -> nombre del paquete en pip
DEPENDENCIAS = {
    "pyttsx3": "pyttsx3",
    "speech_recognition": "SpeechRecognition",
    "pyaudio": "PyAudio",
    "requests": "requests",
    "rapidfuzz": "rapidfuzz",
    "winapps": "winapps",
}


def instalar_dependencias():
    """Instala únicamente las librerías que todavía no estén disponibles."""
    faltantes = [
        paquete
        for modulo, paquete in DEPENDENCIAS.items()
        if importlib.util.find_spec(modulo) is None
    ]

    if not faltantes:
        print("[SADIA] Todas las dependencias ya están instaladas.")
        return

    print("[SADIA] Instalando dependencias faltantes: " + ", ".join(faltantes))
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", *faltantes]
        )
    except subprocess.CalledProcessError as error:
        raise SystemExit(
            "[SADIA] No se pudieron instalar las dependencias. "
            "Revisa tu conexión a internet y que pip funcione."
        ) from error

    importlib.invalidate_caches()
    print("[SADIA] Dependencias instaladas correctamente.")


def main():
    if not sys.platform.startswith("win"):
        raise SystemExit(
            "[SADIA] Esta versión está pensada para Windows, "
            "porque usa winapps para buscar aplicaciones instaladas."
        )

    instalar_dependencias()

    # La importación va después de instalar dependencias para que
    # Python no falle al cargar pyttsx3, SpeechRecognition, etc.
    from asistente.asistente_local import AsistenteLocal

    asistente = AsistenteLocal()
    asistente.iniciar()


if __name__ == "__main__":
    main()
