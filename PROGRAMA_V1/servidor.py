# -*- coding: utf-8 -*-
"""servidor.py - CMP (Conexao Multi Plataformas), versao local 13/12/2026.

Um programa so para preparar uma publicacao e disparar em varias plataformas:
- catalogo das plataformas com o que cada uma exige (limites de texto, formato, campos);
- contas guardadas na maquina;
- publicacao unica com texto, midia, links e produto;
- conferencia: diz o que falta e em quais plataformas NAO da para publicar;
- agenda inteligente: escolhe dia e hora e monta a fila;
- fila com estado por plataforma (pronta / aguardando credencial / erro).

Publicar de verdade depende da credencial de cada plataforma; enquanto ela nao
estiver cadastrada, o item fica como "aguardando credencial" e o programa avisa.
Nada de fingir que postou.
"""
import json
import os
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from uso_do_grafo import UsoDoGrafo
import aprendizado_contextual as contexto

AQUI = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(AQUI, "web")
DADOS = os.path.join(AQUI, "dados")
CONTAS = os.path.join(DADOS, "contas.json")
PUBLICACOES = os.path.join(DADOS, "publicacoes.json")
FILA = os.path.join(DADOS, "fila.json")
PORTA = 8901
# grafo de aprendizado na pasta de dados do usuario, nunca na pasta do programa
USO = UsoDoGrafo(os.path.join(os.environ.get("CMP_DADOS") or os.path.join(
    os.environ.get("LOCALAPPDATA") or os.path.expanduser("~/.local/share"), "CMP"), "grafo-aprendizado.sqlite"), "CMP")

TIPO = {".html": "text/html; charset=utf-8", ".js": "application/javascript; charset=utf-8",
        ".css": "text/css; charset=utf-8", ".json": "application/json; charset=utf-8",
        ".png": "image/png", ".jpg": "image/jpeg", ".svg": "image/svg+xml", ".ico": "image/x-icon"}

# ---------------------------------------------------------------- catalogo
PLATAFORMAS = [
    {"id": "youtube", "nome": "YouTube", "tipo": "video", "texto_max": 5000, "titulo_max": 100,
     "exige": ["arquivo de video", "titulo"], "credencial": "Google/YouTube (OAuth)"},
    {"id": "tiktok", "nome": "TikTok", "tipo": "video", "texto_max": 2200, "titulo_max": 0,
     "exige": ["arquivo de video"], "credencial": "TikTok for Developers"},
    {"id": "instagram", "nome": "Instagram (Reels)", "tipo": "video", "texto_max": 2200, "titulo_max": 0,
     "exige": ["arquivo de video", "conta profissional"], "credencial": "Meta Graph API"},
    {"id": "facebook", "nome": "Facebook", "tipo": "video", "texto_max": 63206, "titulo_max": 0,
     "exige": ["arquivo de video ou imagem"], "credencial": "Meta Graph API"},
    {"id": "x", "nome": "X (Twitter)", "tipo": "video", "texto_max": 280, "titulo_max": 0,
     "exige": ["arquivo de video ou imagem"], "credencial": "X API v2"},
    {"id": "linkedin", "nome": "LinkedIn", "tipo": "video", "texto_max": 3000, "titulo_max": 0,
     "exige": ["arquivo de video ou imagem"], "credencial": "LinkedIn API"},
    {"id": "pinterest", "nome": "Pinterest", "tipo": "imagem", "texto_max": 500, "titulo_max": 100,
     "exige": ["imagem", "titulo"], "credencial": "Pinterest API"},
    {"id": "kwai", "nome": "Kwai", "tipo": "video", "texto_max": 400, "titulo_max": 0,
     "exige": ["arquivo de video"], "credencial": "Kwai for Business"},
]


def _ler(caminho, padrao):
    try:
        with open(caminho, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return padrao


def _gravar(caminho, dados):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    tmp = caminho + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=1)
    os.replace(tmp, caminho)


def conferir(publicacao):
    """Devolve o que falta e em quais plataformas nao da para publicar."""
    escolhidas = publicacao.get("plataformas") or []
    texto = (publicacao.get("texto") or "").strip()
    titulo = (publicacao.get("titulo") or "").strip()
    midia = (publicacao.get("midia") or "").strip()
    contas = _ler(CONTAS, {})
    faltas, impossiveis, avisos = [], [], []
    if not texto:
        faltas.append("texto da publicacao")
    if not midia:
        faltas.append("arquivo de video ou imagem")
    for pid in escolhidas:
        p = next((x for x in PLATAFORMAS if x["id"] == pid), None)
        if not p:
            continue
        if texto and len(texto) > p["texto_max"]:
            impossiveis.append("%s: texto passa do limite (%d de %d)" % (p["nome"], len(texto), p["texto_max"]))
        if p["titulo_max"] and titulo and len(titulo) > p["titulo_max"]:
            impossiveis.append("%s: titulo passa do limite" % p["nome"])
        if p["titulo_max"] and not titulo:
            faltas.append("%s: titulo" % p["nome"])
        if p["tipo"] == "imagem" and midia and not midia.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            impossiveis.append("%s: aceita imagem, o arquivo escolhido nao e imagem" % p["nome"])
        if p["tipo"] == "video" and midia and not midia.lower().endswith((".mp4", ".mov", ".mkv", ".webm")):
            impossiveis.append("%s: aceita video, o arquivo escolhido nao e video" % p["nome"])
        if not contas.get(pid):
            avisos.append("%s: sem credencial cadastrada — vai ficar na fila aguardando" % p["nome"])
    return {"faltas": faltas, "impossiveis": impossiveis, "avisos": avisos,
            "pode_publicar": not faltas and not impossiveis, "plataformas": escolhidas}


def aprender_agendamento(publicacao, conferencia, quando=""):
    """preparar --agendar:plataforma--> agendado ou recusado. Guarda so plataforma e hora do dia, nunca o texto."""
    nomes = {p["id"]: p["nome"] for p in PLATAFORMAS}
    for pid in publicacao.get("plataformas") or []:
        if pid not in nomes:
            continue
        ok = conferencia["pode_publicar"]
        # recusa so e erro da plataforma que travou; as outras nao tem culpa
        travou = any(m.startswith(nomes[pid] + ":") for m in conferencia["impossiveis"] + conferencia["faltas"])
        if ok or travou:
            USO.passo("agendar:" + pid, ok, origem="preparar", destino="agendado" if ok else "recusado")
        if ok and len(quando) >= 13 and quando[11:13].isdigit():
            USO.passo("hora:" + quando[11:13], True, origem="plataforma:" + pid, destino="agendado")


class Tratador(BaseHTTPRequestHandler):
    server_version = "CMP/1.0"

    def log_message(self, *a):
        pass

    def _json(self, dados, codigo=200):
        corpo = json.dumps(dados, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def _arquivo(self, caminho):
        if not os.path.isfile(caminho):
            return self.send_error(404, "nao encontrado")
        with open(caminho, "rb") as f:
            corpo = f.read()
        ext = os.path.splitext(caminho)[1].lower()
        self.send_response(200)
        self.send_header("Content-Type", TIPO.get(ext, "application/octet-stream"))
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        caminho = self.path.split("?")[0]
        if caminho in ("/", ""):
            return self._arquivo(os.path.join(WEB, "index.html"))
        if caminho.startswith("/api/"):
            return self.do_POST()
        alvo = os.path.normpath(os.path.join(WEB, caminho.lstrip("/")))
        if not alvo.startswith(WEB):
            return self.send_error(403)
        return self._arquivo(alvo)

    def do_POST(self):
        rota = self.path.split("?")[0]
        n = int(self.headers.get("Content-Length") or 0)
        try:
            b = json.loads((self.rfile.read(n) if n else b"{}").decode("utf-8", "ignore") or "{}")
        except ValueError:
            b = {}

        if rota == "/api/plataformas":
            contas = _ler(CONTAS, {})
            lista = [dict(p, tem_credencial=bool(contas.get(p["id"]))) for p in PLATAFORMAS]
            return self._json({"ok": True, "plataformas": lista})

        if rota == "/api/contas":
            if b.get("salvar"):
                contas = _ler(CONTAS, {})
                contas[b.get("plataforma")] = {"usuario": b.get("usuario", ""),
                                               "observacao": b.get("observacao", ""),
                                               "quando": time.strftime("%Y-%m-%d %H:%M")}
                _gravar(CONTAS, contas)
            return self._json({"ok": True, "contas": _ler(CONTAS, {})})

        if rota == "/api/publicacao/salvar":
            pub = b.get("publicacao") or {}
            pubs = _ler(PUBLICACOES, {})
            ident = pub.get("id") or ("pub_" + time.strftime("%Y%m%d_%H%M%S"))
            pub["id"] = ident
            pub["salvo_em"] = time.strftime("%Y-%m-%d %H:%M:%S")
            pubs[ident] = pub
            _gravar(PUBLICACOES, pubs)
            return self._json({"ok": True, "id": ident, "conferencia": conferir(pub)})

        if rota == "/api/publicacao/conferir":
            return self._json({"ok": True, "conferencia": conferir(b.get("publicacao") or {})})

        if rota == "/api/publicacao/agendar":
            pub = b.get("publicacao") or {}
            quando = (b.get("quando") or "").strip()
            if not quando:
                return self._json({"ok": False, "erro": "informe o dia e a hora"}, 400)
            conf = conferir(pub)
            aprender_agendamento(pub, conf, quando)
            try:
                contexto.registrar(USO,pub,quando,PLATAFORMAS,conferir)
            except Exception:
                pass # aprendizado auxiliar nunca altera autorização ou fila

            if not conf["pode_publicar"]:
                return self._json({"ok": False, "erro": "a publicacao ainda tem pendencias", "conferencia": conf}, 400)
            fila = _ler(FILA, [])
            for pid in pub.get("plataformas") or []:
                fila.append({"id": "%s_%s" % (pub.get("id") or "pub", pid),
                             "publicacao": pub.get("id"), "plataforma": pid, "quando": quando,
                             "estado": "agendado", "criado": time.strftime("%Y-%m-%d %H:%M")})
            _gravar(FILA, fila)
            return self._json({"ok": True, "fila": fila})

        if rota == "/api/aprendizado":
            return self._json({"ok": True, "plataformas": USO.sugerir("preparar", 8),
                               "horas": {p["id"]: USO.sugerir("plataforma:" + p["id"]) for p in PLATAFORMAS}})

        if rota == "/api/aprendizado/contextual":
            return self._json({"ok": True, "diagnostico": contexto.sugerir(USO,b.get("publicacao") or {},PLATAFORMAS)})

        if rota == "/api/aprendizado/exportar":
            return self._json({"ok": True, "eventos": USO.exportar_mnemos()})

        if rota == "/api/fila":
            fila = _ler(FILA, [])
            for item in fila:
                if item["estado"] == "agendado" and item["quando"] <= time.strftime("%Y-%m-%dT%H:%M"):
                    contas = _ler(CONTAS, {})
                    item["estado"] = "aguardando credencial" if not contas.get(item["plataforma"]) else "pronto para enviar"
            _gravar(FILA, fila)
            if b.get("limpar"):
                fila = [i for i in fila if i["estado"] not in ("enviado",)]
                _gravar(FILA, fila)
            return self._json({"ok": True, "fila": fila})

        return self._json({"ok": False, "erro": "rota desconhecida: " + rota}, 404)


def principal():
    os.makedirs(DADOS, exist_ok=True)
    print("CMP no ar em http://127.0.0.1:%d" % PORTA, flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORTA), Tratador).serve_forever()


if __name__ == "__main__":
    principal()
