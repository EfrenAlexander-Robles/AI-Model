import os

import winapps
from rapidfuzz import process


class AppManager:
    @staticmethod
    def obtener_apps_instaladas():
        return [app.name for app in winapps.list_installed() if app.name]

    @staticmethod
    def abrir_aplicacion(nombre_app):
        """Busca una app instalada.

        Seguridad: no ejecuta cadenas del registro ni usa shell=True.
        La apertura real debe hacerse después con una lista blanca de
        ejecutables confirmados por Efren.
        """
        apps_disponibles = AppManager.obtener_apps_instaladas()
        mejor_coincidencia = process.extractOne(nombre_app, apps_disponibles)

        if not mejor_coincidencia or mejor_coincidencia[1] <= 70:
            return "No encontré la aplicación que mencionaste."

        for app in winapps.list_installed():
            if app.name != mejor_coincidencia[0]:
                continue
            ruta = app.install_location
            if ruta and os.path.isfile(ruta) and ruta.lower().endswith(".exe"):
                os.startfile(ruta)  # Windows, sin shell.
                return f"Abrí {app.name}."
            return (
                f"Encontré {app.name}, pero no tiene un ejecutable confirmado "
                "en la lista blanca; no ejecuté ningún comando."
            )

        return "Encontré la aplicación pero no se pudo ejecutar correctamente."
