"""Grafo de aprendizado do CMP pela API real. Rodar: python -m unittest discover -s testes"""
import json, os, sys, tempfile, threading, unittest, urllib.error, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "PROGRAMA_V1"))
import servidor
from http.server import ThreadingHTTPServer


class GrafoTest(unittest.TestCase):
    def test_agenda_recusa_sugere_e_exporta(self):
        with tempfile.TemporaryDirectory() as d:
            servidor.USO = servidor.UsoDoGrafo(os.path.join(d, "g.sqlite"), "CMP")
            for nome in ("CONTAS", "PUBLICACOES", "FILA"):
                setattr(servidor, nome, os.path.join(d, nome + ".json"))
            s = ThreadingHTTPServer(("127.0.0.1", 0), servidor.Tratador)
            threading.Thread(target=s.serve_forever, daemon=True).start()

            def api(rota, corpo=None):
                r = urllib.request.Request("http://127.0.0.1:%d%s" % (s.server_port, rota), json.dumps(corpo or {}).encode())
                try:
                    return json.load(urllib.request.urlopen(r))
                except urllib.error.HTTPError as e:
                    return json.load(e)
            try:
                boa = {"texto": "segredo", "midia": "v.mp4", "plataformas": ["tiktok"]}
                for _ in range(2):
                    self.assertTrue(api("/api/publicacao/agendar", {"publicacao": boa, "quando": "2026-12-23T18:30"})["ok"])
                ruim = dict(boa, texto="x" * 300, plataformas=["x", "tiktok"])
                self.assertFalse(api("/api/publicacao/agendar", {"publicacao": ruim, "quando": "2026-12-23T18:30"})["ok"])
                a = api("/api/aprendizado")
                self.assertEqual([(p["acao"], p["acertos"], p["erros"]) for p in a["plataformas"]], [("agendar:tiktok", 2, 0), ("agendar:x", 0, 1)])
                self.assertEqual(a["horas"]["tiktok"][0]["acao"], "hora:18")
                e = api("/api/aprendizado/exportar")["eventos"]
                self.assertEqual({'project','task','schema_id','x','y','event_id','source'}-set(e[0]), set())
                self.assertNotIn("segredo", json.dumps(e))
            finally:
                s.shutdown(); s.server_close()


if __name__ == "__main__":
    unittest.main()
