"""Local-only tests; real conferir as oracle, synthetic drafts; no posts."""
import json,os,sys,tempfile,unittest,hashlib,threading,urllib.request
from pathlib import Path
from http.server import ThreadingHTTPServer
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'PROGRAMA_V1'))
import servidor as s
import aprendizado_contextual as a

def samples(holdout=False):
    # templates are disjoint; different lengths, media and title combinations
    for i in range(40 if not holdout else 20):
        j=i+200 if holdout else i
        lengths=[0,48,318,573,2245,64000] if not holdout else [0,93,285,620,2301,70100]
        exts=['','x.mp4','x.png','x.txt'] if not holdout else ['','test.mov','test.webp','test.zip']
        pub={'id':f'synthetic-{j}','texto':'x'*lengths[i%6],'titulo':'t'*((i*11)%150),'midia':exts[(i//2)%4],'plataformas':[p['id']for p in s.PLATAFORMAS]}
        yield pub
class TestContextual(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();d=Path(self.tmp.name)
        self.old=(s.USO,s.CONTAS,s.PUBLICACOES,s.FILA);s.USO=s.UsoDoGrafo(d/'g.sqlite','CMP')
        s.CONTAS=str(d/'contas');s.PUBLICACOES=str(d/'publicacoes');s.FILA=str(d/'fila')
    def tearDown(self):
        s.USO,s.CONTAS,s.PUBLICACOES,s.FILA=self.old;self.tmp.cleanup()
    def test_idempotencia_privacidade_abstencao(self):
        p={'id':'p','texto':'segredo-texto','titulo':'segredo-titulo','midia':'segredo-caminho.mp4','plataformas':['tiktok']}
        for _ in range(2):a.registrar(s.USO,p,'2026-12-22T12:30',s.PLATAFORMAS,s.conferir)
        rows=a.observacoes(s.USO);self.assertEqual(len(rows),1)
        self.assertNotIn('segredo',json.dumps(s.USO.exportar_mnemos()))
        self.assertEqual(a.sugerir(s.USO,p,s.PLATAFORMAS)['estado'],'dados_insuficientes')
    def test_api_readonly(self):
        srv=ThreadingHTTPServer(('127.0.0.1',0),s.Tratador);threading.Thread(target=srv.serve_forever,daemon=True).start()
        try:
            req=urllib.request.Request('http://127.0.0.1:%d/api/aprendizado/contextual'%srv.server_port,json.dumps({'publicacao':{'plataformas':['youtube']}}).encode())
            r=json.load(urllib.request.urlopen(req))
            self.assertEqual(r['diagnostico']['estado'],'dados_insuficientes');self.assertFalse(Path(s.FILA).exists())
        finally:srv.shutdown();srv.server_close()
    def test_dynamic_graph_real_holdout(self):
        for p in samples():a.registrar(s.USO,p,'2026-12-22T12:30',s.PLATAFORMAS,s.conferir)
        rows=a.observacoes(s.USO);m=a.treinar(rows);base=sum(r['y']for r in rows)/len(rows)
        sums={'n':0,'base_brier':0,'neural_brier':0,'rule_brier':0,'base_correct':0,'neural_correct':0,'rule_correct':0}
        for pub in samples(True):
            for p in s.PLATAFORMAS:
                x=a.features(pub,p);expected=int(s.conferir({**pub,'plataformas':[p['id']]})['pode_publicar'])
                pred=m.probability(x);sums['n']+=1
                for name,prob in [('base',base),('neural',pred),('rule',expected)]:
                    sums[name+'_brier']+=(prob-expected)**2;sums[name+'_correct']+=int((prob>=.5)==bool(expected))
        for k in ('base_brier','neural_brier','rule_brier'):sums[k]/=sums['n']
        sums.update(treino=len(rows),rascunhos_treino=40,rascunhos_reserva=20,capacity=m.n,growth=m.growth,synthetic=True,scope='validação de rascunho local, não envio')
        print('EVIDENCIA_CMP',json.dumps(sums))
        self.assertEqual(sums['n'],160);self.assertEqual(sums['rule_correct'],160)
        self.assertLess(sums['neural_brier'],sums['base_brier'])
        self.assertLessEqual(m.n,32)
if __name__=='__main__':unittest.main()
