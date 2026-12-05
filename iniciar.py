"""Punto de entrada del ejecutable de Windows.

Arranca el servidor en todas las interfaces de red para que el celular
pueda abrir la aplicación desde el mismo Wi-Fi.
"""
import socket
import sys
import threading
import time
import webbrowser
from pathlib import Path

# Permite importar app.py al ejecutar iniciar.py directamente desde la raíz del proyecto.
sys.path.insert(0, str(Path(__file__).resolve().parent / "backend"))

from app import app  # noqa: E402

PUERTO = 5000
LOCAL = f"http://127.0.0.1:{PUERTO}"


def ip_local():
    """Devuelve la IP de la PC en la red local, o None si no se puede determinar."""
    try:
        # Abrir un socket UDP no envía datos; solo deja que el sistema elija la interfaz.
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except OSError:
        return None


def abrir_navegador():
    time.sleep(1.5)
    webbrowser.open(LOCAL)


if __name__ == "__main__":
    ip = ip_local()
    threading.Thread(target=abrir_navegador, daemon=True).start()
    print("====================================")
    print("          8PuzzleIA")
    print("====================================")
    print("En esta PC:       ", LOCAL)
    if ip:
        print("Desde el celular: ", f"http://{ip}:{PUERTO}")
        print("(El celular debe estar en el mismo Wi-Fi)")
    else:
        print("No se pudo detectar la IP de red.")
    print("Para cerrar, cierra esta ventana o usa Ctrl+C.")
    app.run(
        host="0.0.0.0",
        port=PUERTO,
        debug=False,
        use_reloader=False,
    )
