import threading
import time
import webbrowser

from app import app

DIRECCION = "http://127.0.0.1:5000"


def abrir_navegador():
    time.sleep(1.5)
    webbrowser.open(DIRECCION)


if __name__ == "__main__":
    threading.Thread(target=abrir_navegador, daemon=True).start()
    print("====================================")
    print("          8PuzzleIA")
    print("====================================")
    print("Abriendo:", DIRECCION)
    print("Para cerrar, utiliza Ctrl+C.")
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )
