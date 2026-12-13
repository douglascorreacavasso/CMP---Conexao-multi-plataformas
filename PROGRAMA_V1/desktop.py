# -*- coding: utf-8 -*-
"""desktop.py - abre o CMP como PROGRAMA do Windows, em janela propria (sem navegador)."""
import os
import subprocess
import sys
import threading
import time
import urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
PORTA = 8901
URL = "http://127.0.0.1:%d" % PORTA


def sobe():
    import servidor
    servidor.principal()


def espera(segundos=25):
    for _ in range(segundos * 4):
        try:
            urllib.request.urlopen(URL + "/", timeout=1)
            return True
        except Exception:
            time.sleep(0.25)
    return False


def janela_app():
    candidatos = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        os.path.expandvars(r"%LOCALAPPDATA%\Programs\Opera\opera.exe"),
    ]
    exe = next((c for c in candidatos if os.path.exists(c)), None)
    if not exe:
        return False
    perfil = os.path.join(os.environ.get("LOCALAPPDATA") or os.path.expanduser("~"), "CMP_app")
    janela = subprocess.Popen([exe, "--app=" + URL, "--user-data-dir=" + perfil,
                               "--window-size=1280,860", "--no-first-run"])
    try:
        janela.wait()
    except KeyboardInterrupt:
        janela.terminate()
    return True


def principal():
    threading.Thread(target=sobe, daemon=False).start()
    if not espera():
        print("O servidor nao respondeu na porta %d." % PORTA)
        return 1
    try:
        import webview  # noqa
        webview.create_window("CMP - Conexao Multi Plataformas", URL, width=1280, height=860)
        webview.start()
        return 0
    except Exception:
        pass
    if janela_app():
        return 0
    import webbrowser
    webbrowser.open(URL)
    return 0


if __name__ == "__main__":
    sys.exit(principal())
