'use strict';
(function () {
  const $ = (s) => document.querySelector(s);
  let plataformas = [];
  const marcadas = new Set();

  async function api(rota, dados) {
    const r = await fetch(rota, { method: 'POST', headers: { 'Content-Type': 'application/json' },
                                 body: JSON.stringify(dados || {}) });
    const j = await r.json();
    if (!r.ok) throw new Error(j.erro || ('erro ' + r.status));
    return j;
  }

  function publicacao() {
    return { id: window.__id || null, titulo: $('#titulo').value, texto: $('#texto').value,
             midia: $('#midia').value, link: $('#link').value,
             plataformas: [...marcadas] };
  }

  function desenharPlataformas() {
    const alvo = $('#plataformas');
    alvo.innerHTML = '';
    $('#conta-plat').innerHTML = '';
    plataformas.forEach((p) => {
      const d = document.createElement('div');
      d.className = 'plat' + (marcadas.has(p.id) ? ' on' : '');
      d.innerHTML = '<b>' + p.nome + '</b><small>' + p.tipo + ' · texto até ' + p.texto_max +
                    (p.tem_credencial ? ' · conta ok' : ' · sem conta') + '</small>';
      d.onclick = () => {
        if (marcadas.has(p.id)) marcadas.delete(p.id); else marcadas.add(p.id);
        desenharPlataformas();
      };
      alvo.appendChild(d);
      const o = document.createElement('option');
      o.value = p.id; o.textContent = p.nome;
      $('#conta-plat').appendChild(o);
    });
    const limites = plataformas.filter((p) => marcadas.has(p.id))
      .map((p) => '• ' + p.nome + ': exige ' + p.exige.join(', ') + '; texto até ' + p.texto_max +
                   (p.titulo_max ? '; título até ' + p.titulo_max : ''));
    $('#limites').innerHTML = limites.length ? limites.join('<br>') : 'Nenhuma plataforma marcada.';
  }

  function caixa(el, titulo, itens, classe) {
    el.className = 'caixa ' + (classe || '');
    el.innerHTML = '<b>' + titulo + '</b>' + (itens.length ? '<ul>' + itens.map((i) => '<li>' + i + '</li>').join('') + '</ul>' : '');
  }

  async function conferir() {
    const j = await api('/api/publicacao/conferir', { publicacao: publicacao() });
    const c = j.conferencia;
    const itens = [];
    c.faltas.forEach((f) => itens.push('Falta: ' + f));
    c.impossiveis.forEach((f) => itens.push('Não dá: ' + f));
    c.avisos.forEach((f) => itens.push('Aviso: ' + f));
    const classe = c.impossiveis.length ? 'erro' : (c.faltas.length ? 'aviso' : 'ok');
    const titulo = c.pode_publicar ? 'Pode publicar em ' + c.plataformas.length + ' plataforma(s)'
                                   : 'Ainda não dá para publicar';
    caixa($('#conferencia'), titulo, itens, classe);
    return c;
  }

  async function agendar() {
    try {
      const salvo = await api('/api/publicacao/salvar', { publicacao: publicacao() });
      window.__id = salvo.id;
      await api('/api/publicacao/agendar', { publicacao: publicacao(), quando: $('#quando').value });
      await carregarFila();
      caixa($('#conferencia'), 'Agendado', ['Entrou na fila para ' + ($('#quando').value || '—')], 'ok');
    } catch (e) {
      caixa($('#conferencia'), 'Não agendou', [e.message], 'erro');
    }
  }

  async function carregarFila() {
    const j = await api('/api/fila', {});
    const alvo = $('#fila');
    if (!j.fila.length) { alvo.textContent = '(vazia)'; return; }
    alvo.innerHTML = j.fila.slice(-30).reverse().map((i) =>
      '<div class="item"><span>' + i.plataforma + '</span><span>' + i.quando +
      '</span><span class="pill ' + i.estado.split(' ')[0] + '">' + i.estado + '</span></div>').join('');
  }

  async function carregarContas() {
    const j = await api('/api/contas', {});
    const nomes = Object.keys(j.contas);
    caixa($('#contas-lista'), nomes.length ? 'Contas cadastradas' : 'Nenhuma conta cadastrada',
      nomes.map((k) => k + ' — ' + (j.contas[k].usuario || '(sem usuário)')), nomes.length ? 'ok' : '');
  }

  async function iniciar() {
    const j = await api('/api/plataformas', {});
    plataformas = j.plataformas;
    desenharPlataformas();
    await carregarContas();
    await carregarFila();
    $('#bt-conferir').onclick = conferir;
    $('#bt-preflight-neural').onclick = async () => {
      const el=$('#preflight-neural');el.textContent='Consultando experiências locais…';
      try {
        const j=await api('/api/aprendizado/contextual',{publicacao:publicacao()});
        const d=j.diagnostico;
        const linhas=(d.previsoes||[]).map(p=>p.plataforma+': '+Math.round(p.probabilidade_preflight*100)+'%');
        el.textContent='Experimento: '+d.estado+' · '+d.experiencias+' experiências. '+linhas.join(' | ')+'. Não autoriza envio; use Conferir.';
      } catch(e){el.textContent='Aprendizado indisponível; conferência normal preservada.';}
    };
    $('#bt-agendar').onclick = agendar;
    $('#bt-atualizar').onclick = carregarFila;
    $('#bt-conta').onclick = async () => {
      await api('/api/contas', { salvar: true, plataforma: $('#conta-plat').value,
                                 usuario: $('#conta-usuario').value });
      const jj = await api('/api/plataformas', {});
      plataformas = jj.plataformas;
      desenharPlataformas();
      await carregarContas();
    };
    ['#texto', '#titulo', '#midia'].forEach((s) => $(s).addEventListener('input', () => {
      if (marcadas.size) conferir();
    }));
  }

  addEventListener('load', () => iniciar().catch((e) => {
    document.body.insertAdjacentHTML('beforeend',
      '<div style="position:fixed;left:10px;bottom:10px;background:#3a1d1d;padding:10px;border-radius:8px">Erro: ' +
      e.message + '</div>');
  }));
})();
