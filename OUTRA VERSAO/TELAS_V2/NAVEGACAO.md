# CMP V2 · Navegação (tela → botão → destino)

*Claude, 16/11/2026. Todas as ligações abaixo foram conferidas por script: nenhum link aponta para tela que não existe. As imagens de cada tela estão em `IMAGENS\`.*

## Presente em todas as telas

| Onde | Botão | Destino |
|---|---|---|
| Fita (abas) | Início · Publicar · Revisão · Disparo · Agenda · Resultados · Plataformas | tela_01 · tela_02 · tela_08 · tela_09 · tela_10 · tela_11 · tela_12 |
| Fita | ● Modo ensaio | tela_13 (liga e desliga o modo ensaio) |
| Fita | Configurações · Ajuda | tela_13 · tela_14 |
| Barra lateral "Áreas" | Vídeo · Imagem e texto · Modelo 3D · Áudio · Produto · E-mail e blog | tela_03 · tela_07 · tela_04 · tela_05 · tela_06 · tela_07 (parte do e-mail) |
| Barra lateral | + Nova | tela_02 |

## Por tela

| Tela | Botão | Destino ou ação |
|---|---|---|
| **tela_01_inicio** | Nova publicação | tela_02 |
| | Abrir revisão · card "2 esperando aprovação" | tela_08 |
| | cards "7 na fila" e "1 incerto" | tela_09 |
| | card "conexão vence" · Abrir Plataformas | tela_12 |
| | Printables pela tela · Conferir pacote · Aprovar e-mail · Ver resultado D+7 | tela_04 · tela_05 · tela_08 · tela_11 |
| | aviso "Ao ligar o PC" · Abrir agenda | tela_10 |
| | aviso "Aprendizado da semana" | tela_11 |
| **tela_02_nova_publicacao** | Configurar vídeo · Configurar 3D · Configurar produto · Texto e imagem | tela_03 · tela_04 · tela_06 · tela_07 |
| | [Não aparece] / [Aparece: marcar trecho] | ação: grava a confirmação de privacidade; "marcar trecho" abre o marcador sobre o vídeo nesta tela |
| | Ir para a revisão | tela_08; **fica desligado** enquanto houver campo obrigatório em vermelho |
| **tela_03_area_video** | abas YouTube · TikTok · Instagram · Facebook · Pinterest | ação: troca o painel de detalhes da rede, na mesma tela |
| | Gerar versões agora | ação: põe as versões V1–V3 na fila de conversão (uma por vez, prioridade baixa) |
| | ← Voltar · Ir para a revisão em grade | tela_02 · tela_08 |
| **tela_04_area_3d** | Corpo · Dobradiça | ação: troca a peça na pré-visualização |
| | ← Voltar · Ir para a revisão em grade | tela_02 · tela_08 |
| **tela_05_area_audio** | Episódio · Música · Trecho | ação: troca os campos mínimos pelo tipo de áudio |
| | ← Início · Ir para a revisão em grade | tela_01 · tela_08 |
| **tela_06_area_produto** | Puxar ficha do VA de novo | ação: relê preço, estoque e cadastro do VA (20) |
| | ← Voltar · Ir para a revisão em grade | tela_02 · tela_08 |
| **tela_07_area_texto_email** | ← Voltar · Ir para a revisão em grade | tela_02 · tela_08 |
| **tela_08_revisao** | Tema escuro · Tema claro | ação: troca a pré-visualização e confere o contraste |
| | editar só este (em cada cartão) | área do tipo daquele cartão (cartões de vídeo: tela_03; Thingiverse e Printables: tela_04) |
| | [Manter os dois] / [Tirar o de 21/11] | ação: resolve o aviso de duplicado |
| | Aprovar tudo e mandar para a fila | tela_09 |
| | Aprovar e ver na agenda | tela_10 |
| | ← Voltar para editar | tela_03 |
| **tela_09_disparo** | Cancelar envio | ação: tira o post da espera de 5 min e volta para "aprovado" |
| | Pausar tudo | ação: segura toda a fila (nada novo começa) |
| | Abrir na rede | ação: abre o post publicado no navegador padrão |
| | Ver resultados · Agenda | tela_11 · tela_10 |
| **tela_10_agenda** | Dia · Semana · Mês | ação: troca a vista |
| | Novo agendamento | tela_02 |
| | [Mudar para 08:00] / [Manter] | ação: corrige hora estranha |
| | [Resolver na revisão] | tela_08 |
| | Descartar · Reescrever (post vencido) | ação: tira da fila · abre o texto na tela_07 |
| | Confirmar redistribuição | ação: devolve os atrasados à fila com o espaço mínimo |
| | Mudar regras | tela_13 |
| **tela_11_resultados** | Exportar episódio para o Nerael | ação: grava o episódio em E:\NERAEL_GEP\cmp.gep.sqlite (contrato GEP V1) |
| **tela_12_plataformas** | filtros Todas · Vídeo · Social · Mensagem · Trabalho · E-mail · Produtos · 3D · Áudio · Blog | ação: filtra a tabela |
| | ← Passo anterior · Testar conexão | ação do assistente de conexão (passos 1 a 5) |
| | Abrir a tabela completa | arquivo PLATAFORMAS.md |
| **tela_13_configuracoes** | Salvar | ação: grava as regras (arquivo de dados, não código) |
| | Voltar ao início | tela_01 |
| **tela_14_ajuda** | Sair do modo instrução | tela_01 |
| | Ver o que cada plataforma exige | tela_12 |

## Caminho principal

```
Início (01) → Publicar (02: arquivo + conferência imediata)
   → área do tipo (03 vídeo | 04 3D | 05 áudio | 06 produto | 07 texto/e-mail)
   → Revisão em grade (08: aprovar tudo)
   → Disparo (09: espera 5 min, envia, confirma)  ou  Agenda (10)
   → Resultados (11: D+1, D+7, grafo)
Plataformas (12) e Configurações (13) a qualquer hora; Ajuda (14) liga os balões.
```
