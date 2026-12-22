"""Experimento CMP: predição de dificuldade da pré-conferência, nunca autorização de envio."""
import hashlib,json,random,math
from mlp_reference import DynamicMLPReference

SCHEMA='cmp-preflight-contexto-v1'
# Regras fixadas nesta revisão; ao alterar critérios/semântica, versionar contrato.
VIDEO=('.mp4','.mov','.mkv','.webm')
IMAGEM=('.jpg','.jpeg','.png','.webp')
def features(pub,p):
    text=str(pub.get('texto')or'').strip();title=str(pub.get('titulo')or'').strip();media=str(pub.get('midia')or'').strip().lower()
    return {'texto_ratio':min(4,len(text)/max(1,p['texto_max'])), 'texto_presente':float(bool(text)),
            'titulo_ratio':min(4,len(title)/max(1,p['titulo_max'])) if p['titulo_max'] else 0.,
            'titulo_presente':float(bool(title)), 'titulo_exigido':float(bool(p['titulo_max'])),
            'midia_presente':float(bool(media)), 'midia_video':float(media.endswith(VIDEO)),
            'midia_imagem':float(media.endswith(IMAGEM)), 'aceita_imagem':float(p['tipo']=='imagem'),
            'limite_texto_log':math.log10(max(p['texto_max'],1))/5,
            'numero_plataformas':min(1.,len(pub.get('plataformas')or[])/8)}
def idseguro(pub,quando):
    # No content/paths/account names are stored in model. Local group hash remains stable on retries.
    s=json.dumps([str(pub.get('id')or''),str(quando),sorted(str(x)for x in pub.get('plataformas')or[])],ensure_ascii=False)
    return hashlib.sha256(s.encode()).hexdigest()[:32]
def registrar(uso,pub,quando,plataformas,conferir):
    """Observe the exact per-platform local rule; no connection or publishing."""
    grupo=idseguro(pub,quando)
    with uso.grafo() as g:
        for p in plataformas:
            pid=p['id']
            if pid not in (pub.get('plataformas')or[]):continue
            x=features(pub,p);r=conferir({**pub,'plataformas':[pid]})
            eid=hashlib.sha256(json.dumps([SCHEMA,grupo,pid,x,p['tipo'],p['texto_max'],p['titulo_max']],sort_keys=True).encode()).hexdigest()[:40]
            g.registrar('preflight-contextual', 'avaliar:'+pid,'valido' if r['pode_publicar'] else 'revisar',
                        bool(r['pode_publicar']),contexto={'schema':SCHEMA,'grupo':grupo,'features':x},evento_id=eid)
def observacoes(uso):
    with uso.grafo() as g:
        ev=g.exportar_mnemos()
    out=[]
    for e in ev:
        ctx=e.get('x',{}).get('contexto')or{}
        if ctx.get('schema')!=SCHEMA or not isinstance(ctx.get('features'),dict) or not ctx.get('grupo'):continue
        x=ctx['features']
        if not x or any(not isinstance(v,(int,float)) or not math.isfinite(v) or abs(v)>4 for v in x.values()):continue
        out.append({'x':x,'y':int(e['y']),'grupo':ctx['grupo'],'id':e['event_id']})
    return out[-4000:]
def treinar(rows):
    model=DynamicMLPReference()
    # Deterministic replay, bounded memory/epochs; never include validation rows.
    r=random.Random(2212);rows=sorted(rows,key=lambda q:q['id'])[-800:]
    for _ in range(4):
        seq=rows[:];r.shuffle(seq)
        for a in seq:model.learn(a['x'],a['y'])
    return model
def sugerir(uso,pub,plataformas):
    rows=observacoes(uso);groups={r['grupo']for r in rows}
    if len(groups)<30 or len({r['y']for r in rows})<2:
        return {'estado':'dados_insuficientes','experiencias':len(rows),'rascunhos_distintos':len(groups),'previsoes':[],'aviso':'A conferência por regras continua sendo a autoridade.'}
    # Local candidate only, no activation or effect on queue. Partition before learning.
    keys={g for g in groups if int(hashlib.sha256(g.encode()).hexdigest()[:8],16)%5==0}
    a=[r for r in rows if r['grupo']not in keys];b=[r for r in rows if r['grupo']in keys]
    if len(a)<40 or len(b)<15 or len({r['y']for r in a})<2 or len({r['y']for r in b})<2:
        return {'estado':'reserva_insuficiente','experiencias':len(rows),'previsoes':[]}
    m=treinar(a)
    nivel=sum(r['y']for r in a)/len(a)
    erro=lambda f:sum((f(r['x'])-r['y'])**2 for r in b)/len(b)
    m_error=erro(m.probability);base_error=erro(lambda _:nivel)
    validou=m_error<base_error
    return {'estado':'candidato_consultivo' if validou else 'nao_superou_base',
            'experiencias':len(rows),'rascunhos_distintos':len(groups),'reserva':len(b),
            'brier_candidato':m_error,'brier_prevalencia':base_error,'capacidade':m.n,'crescimento':m.growth,
            'previsoes':[{'plataforma':p['id'],'probabilidade_preflight':round(m.probability(features(pub,p)),4)}for p in plataformas if p['id']in(pub.get('plataformas')or[])] if validou else [],
            'aviso':'Experimento consultivo. Não mede sucesso de publicação, não agenda, não envia e não substitui as regras.'}
