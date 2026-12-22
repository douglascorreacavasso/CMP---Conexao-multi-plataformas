"""Teste Chromium com servidor real e dados locais isolados."""
import sys,tempfile,threading,os,json
from pathlib import Path
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root/'PROGRAMA_V1'))
import servidor as s
import aprendizado_contextual as a
with tempfile.TemporaryDirectory() as d:
    d=Path(d);s.USO=s.UsoDoGrafo(d/'grafo.sqlite','CMP');s.CONTAS=str(d/'contas');s.PUBLICACOES=str(d/'pubs');s.FILA=str(d/'fila')
    srv=ThreadingHTTPServer(('127.0.0.1',0),s.Tratador);threading.Thread(target=srv.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_EXECUTABLE'),args=['--no-sandbox','--disable-gpu'])
        page=b.new_page(viewport={'width':1360,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(f'http://127.0.0.1:{srv.server_port}/')
        page.wait_for_selector('.plat')
        page.locator('.plat').first.click();page.locator('#texto').fill('Controle sintético');page.locator('#titulo').fill('Teste');page.locator('#midia').fill('controle.mp4')
        page.locator('#bt-preflight-neural').click();page.wait_for_function("document.querySelector('#preflight-neural').textContent.includes('dados_insuficientes')")
        assert json.loads(Path(s.FILA).read_text())==[]
        assert not errors,errors
        page.screenshot(path=str(root/'evidencias/aprendizado-contextual-v1/captura-real.png'))
        print('UI real: botão experimental absteve sem dados; nenhum item agendado, nenhum erro JavaScript.')
        b.close()
    finally:srv.shutdown();srv.server_close()
