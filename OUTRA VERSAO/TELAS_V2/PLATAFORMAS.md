# CMP · Tabela de plataformas (45 destinos em 9 grupos)

*Feita pelo Claude em 16/11/2026 para o desenho V2 do CMP (programa 19). A 2ª rodada de pesquisa, no mesmo dia, conferiu mais 16 linhas (Shorts, Kwai, Vimeo, Facebook Reels, hashtags do Instagram, X, Bluesky, Mastodon, Telegram, Discord, Amazon, Etsy, MyMiniFactory, WordPress, Blogger, Substack). Revisão seguinte: 16/12/2026.*

Esta tabela é a "tabela de regras" do programa: o CMP lê os limites daqui (arquivo de dados, fora do código) e confere cada post contra ela **na hora de escolher o arquivo e na hora de agendar**, não só na hora de postar.

**Coluna Fonte:**
- **V** = conferido na pesquisa de 16/11/2026 (link em `PESQUISA.md`).
- **C** = conhecimento anterior do Claude, **não conferido hoje**. Tem de ser conferido na documentação oficial antes de virar regra no programa.
- **?** = não há dado confiável; o CMP trata como "a conferir" e não posta sozinho.

**Coluna Caminho do CMP:** `API` = API oficial direta · `Rascunho` = sobe sem publicar e o doug termina · `Tela` = o OTA preenche na tela do PC e para antes de publicar (só com o doug presente e onde os termos permitem) · `Pacote` = o CMP monta a pasta pronta e o doug envia · `Não posta` = sem caminho; o CMP avisa logo ao escolher o arquivo.

---

## 1. Vídeo

| Plataforma | API oficial de publicar | Campos mínimos | Formatos e limites | Barreiras | Caminho do CMP | Fonte |
|---|---|---|---|---|---|---|
| YouTube (vídeo longo) | Sim (Data API v3, `videos.insert`) | título, descrição, categoria, visibilidade, "feito para crianças" | título até 100 caracteres; descrição até 5.000; tags até 500 no total; miniatura 1280×720 até 2 MB (canal verificado) | projeto não auditado pode ter envio travado como privado (documentação e blogs divergem); cota de envios por dia | API; 1º envio sempre de ensaio para conferir a visibilidade real | V (privado/cota) · C (limites de texto) |
| YouTube Shorts | Sim (mesmo `videos.insert`; não há endpoint próprio) | os mesmos do YouTube | vertical ou quadrado, até 3 minutos (desde 15/10/2024); horizontal vira vídeo longo mesmo curto; fontes citam limite menor com música protegida | as mesmas; fontes de terceiros citam 1.600 unidades de cota por envio | API | V (terceiros, a conferir na oficial) |
| TikTok | Sim (Content Posting API) | `privacy_level` (obrigatório, da lista que a conta devolve), consulta `creator_info` antes, consentimento explícito do usuário; legenda opcional | legenda até 2.200; MP4, MOV ou WebM; envio em partes; o endereço de envio vale 1 hora; 6 pedidos de início por minuto por usuário | cliente não auditado: só conta privada, post só visível ao dono, até 5 usuários em 24 h; auditoria separada da revisão do app | Rascunho na caixa do app até a auditoria; depois API | V |
| Instagram Reels | Sim (Graph API, conta profissional) | `video_url`, `media_type=REELS`, legenda | vídeo único publicado pela API vira Reels; processamento assíncrono, conferir `status_code` até FINISHED; container parado 24 h expira | conta comercial ou de criador ligada a uma Página; permissões aprovadas pela Meta; 100 posts por 24 h (há páginas antigas da Meta dizendo 50) | API; consultar `content_publishing_limit` em vez de número fixo | V |
| Facebook (Página e Reels da Página) | Sim (Graph API; Reels em 3 passos em `/{page-id}/video_reels`: iniciar, enviar, finalizar com `video_state=PUBLISHED`) | Página, texto, vídeo ou imagem | Reels: .mp4 recomendado, 9:16 | `pages_manage_posts`; só Página (perfil pessoal não); 30 Reels pela API em 24 h corridas; agendar Reels diverge entre fontes | API | V |
| Kwai | Não encontrada API pública de publicar no Kwai do Brasil; o Kuaishou (China) tem SDK com escopo `user_video_publish`, não conferido para o Kwai | — | — | — | Não posta (Pacote para o celular) | V (2ª rodada) |
| Vimeo | Sim (`POST /me/videos` com `upload.approach=tus` e `upload.size`; também "pull") | título, privacidade | envio retomável: continua do último byte recebido; progresso por HEAD no `upload_link` | cota por plano | API (envio retomável) | V |
| Twitch | Não para subir vídeo (é ao vivo) | — | — | — | Não posta vídeo; só aviso de "ao vivo" em outras redes | C |
| Kick | Aparece entre os canais do Postiz; o que publica não foi conferido | — | — | — | ? (a conferir) | V (lista do Postiz) · ? |

## 2. Redes sociais

| Plataforma | API oficial de publicar | Campos mínimos | Formatos e limites | Barreiras | Caminho do CMP | Fonte |
|---|---|---|---|---|---|---|
| Instagram (feed e carrossel) | Sim (Graph API) | imagem por URL pública, legenda | carrossel conta como 1 post; legenda até 2.200; **hashtags: várias fontes de 2026 falam em limite de 5 por post (anúncio do @creators de 18/12/2025); outras ainda citam 30** | as do Reels | API; o CMP usa 5 até conferir | V (contagem; 5 hashtags por terceiros) · C (2.200) |
| Instagram Stories | Sim para conta comercial (conferir) | mídia | 9:16 | figurinhas e música da biblioteca só pelo app | API simples ou celular | C |
| X | Sim, paga por uso | texto | 280 caracteres **ponderados** (documentação oficial "counting characters"; a conta exata é a da biblioteca twitter-text); emoji pesa 2; todo link conta 23 | plano grátis fechado para novos desde 06/02/2026; cerca de US$ 0,015 por post e cerca de US$ 0,20 com link | API, mostrando o custo antes de aprovar | V |
| Threads | Sim | texto e/ou mídia | 500 caracteres (emoji conta pelos bytes UTF-8); vídeo até 5 min e 1 GB; 250 posts por 24 h | conta ligada ao Instagram | API | V |
| Bluesky | Sim (protocolo AT: `com.atproto.repo.createRecord` com registro `app.bsky.feed.post`) | texto | 300 grafemas **e** 3.000 bytes (os dois valem); emoji composto conta 1 grafema; vídeo até 10 min e 300 MB | senha de app; terceiros citam 30 logins por 5 min | API (guardar a sessão, não logar a cada post) | V |
| Mastodon | Sim (aberta) | texto | 500 caracteres no padrão; link conta 23; até 4 mídias; enquete não vai com mídia; os limites reais vêm de `GET /api/v2/instance` | regras do servidor | API (pergunta os limites ao servidor) | V |
| Pinterest | Sim (API v5) | quadro, imagem ou vídeo + capa, link | vídeo de 4 s a 15 min; vídeo precisa de imagem de capa | acesso Trial: pins só visíveis para você e 1.000 chamadas/dia; Standard precisa de aprovação | API (avisa "só você vê" enquanto Trial) | V |
| Reddit | Sim, com regras de uso | comunidade, título | regras de cada comunidade | uso grande é pago; comunidades proíbem autopromoção | API só para comunidades que você escolher | C |
| Tumblr | Sim | blog, texto/mídia | — | — | API | C |

## 3. Mensagem e comunidade

| Plataforma | API oficial de publicar | Campos mínimos | Formatos e limites | Barreiras | Caminho do CMP | Fonte |
|---|---|---|---|---|---|---|
| Telegram (canal) | Sim (Bot API) | robô administrador do canal, texto ou mídia | vídeo de até 50 MB pelo robô na nuvem (servidor local da Bot API passa disso); legenda de 0 a 1.024 caracteres depois de interpretar a formatação | — | API | V |
| Discord | Sim (webhook do canal) | URL do webhook | limite diverge: o suporte do Discord fala em 20 MB para quem não assina; guias de terceiros dizem que o webhook segue o nível de impulso do servidor (8/50/100 MB); acima do limite volta erro 413 | — | API; o CMP manda link quando passar de 8 MB | V (divergente) |
| WhatsApp Canal | Não encontrada API para canais | — | — | a API do WhatsApp Business é para mensagens, não canais | Não posta (Pacote) | C |

## 4. Trabalho

| Plataforma | API oficial de publicar | Campos mínimos | Formatos e limites | Barreiras | Caminho do CMP | Fonte |
|---|---|---|---|---|---|---|
| LinkedIn (perfil) | Sim (Posts API) | autor (URN do membro), texto, mídia | vídeo pela Videos API: iniciar, enviar partes, finalizar (guardar ETag); limites de vídeo divergem entre fontes (500 MB ou 5 GB) | produto "Share on LinkedIn" dá `w_member_social`; token vence (cerca de 60 dias) | API + assistente de conexão | V (permissões e fluxo) · ? (limite de vídeo) |
| LinkedIn (página da empresa) | Sim | URN da organização | os mesmos | `w_organization_social` e ser administrador | API | V |

## 5. E-mail

| Plataforma | API oficial de enviar | Campos mínimos | Formatos e limites | Barreiras | Caminho do CMP | Fonte |
|---|---|---|---|---|---|---|
| Gmail | Sim (Gmail API) | para, assunto, corpo | 25 MB por mensagem antes da codificação (anexo grande vira link); até 500 destinatários por mensagem pela API; Workspace 2.000/dia em 24 h corridas | conta gratuita tem limite diário menor (conferir); lista precisa de consentimento e descadastro | API em lotes espaçados | V (Workspace) · C (conta gratuita) |
| Outlook | Sim (Microsoft Graph) | para, assunto, corpo | anexo grande por sessão de envio | — | API | C |

## 6. Produtos e marketplaces

| Plataforma | API oficial de publicar | Campos mínimos | Formatos e limites | Barreiras | Caminho do CMP | Fonte |
|---|---|---|---|---|---|---|
| Mercado Livre | Sim (Items / User Products) | `category_id` (categoria folha que aceita anúncio), título, preço, moeda, quantidade, condição, `listing_type_id`, fotos, atributos obrigatórios da categoria | foto obrigatória no tipo Silver desde 20/01/2026; máximo de fotos vem da categoria; erro 147 = atributo obrigatório faltando | app e conta de vendedor | API (dados do produto vêm do VA 20) | V |
| Shopee | Sim (Open Platform, `add_item`) | categoria, nome, descrição, preço original, peso, imagem, logística | categorias rígidas | app de parceiro aprovado; pedidos assinados | API | V (lista de campos de cliente aberto; conferir na oficial) |
| Amazon | Sim (SP-API, `putListingsItem`) | `productType` + `attributes`; os obrigatórios vêm do esquema da Product Type Definitions API (por tipo, marketplace e idioma) | erros de validação voltam como "issues"; tipos parcialmente suportados usam `PRODUCT` só para oferta | conta profissional; app de desenvolvedor aprovado | API (só com conta); o CMP baixa o esquema e valida antes | V |
| Magalu | Por integradores ou API do marketplace (conferir) | — | — | cadastro de lojista | ? | C |
| Etsy | Sim (Open API v3, `createDraftListing` e depois ativar) | quantity, title, description, price, `who_made`, `when_made`, `taxonomy_id`; para físico também `shipping_profile_id` e `readiness_state_id`; `image_ids` para ativar | valores de `when_made` mudam (conferir a lista viva); título até 140 caracteres (C) | só feito à mão, vintage ou materiais | API (sobe rascunho) | V (tutorial oficial) · C (140) |
| TikTok Shop | API de parceiros | — | — | aprovação de parceiro | ? | C |
| Loja própria (Shopify, Nuvemshop, WooCommerce) | Sim (API da loja) | a ficha do VA | — | — | API | C |

## 7. Modelos 3D para impressora

| Plataforma | API oficial de publicar | Campos mínimos | Formatos e limites | Barreiras | Caminho do CMP | Fonte |
|---|---|---|---|---|---|---|
| Thingiverse | Sim (REST com OAuth: criar a coisa, enviar arquivos, publicar) | nome, arquivos, imagem, licença, categoria | STL, 3MF e outros | app registrado no portal de desenvolvedor | API | V (clientes abertos e portal) |
| Printables | Não encontrada (fórum da Prusa: não existe) | arquivos, fotos, categoria, licença, parâmetros de impressão | — | — | Tela (o OTA para antes de publicar) ou Pacote | V |
| MakerWorld | Não encontrada; importa modelos do Thingiverse e Printables vinculados, como rascunho | perfil de impressão com pelo menos uma foto real da peça impressa | 3MF do Bambu Studio para perfil; o site já recusou tipos de arquivo sem aviso | envio só pelo site | Publicar no Thingiverse → MakerWorld importa → doug revisa | V |
| Cults3D | GraphQL com usuário e senha; envio de arquivo não confirmado (uma fonte diz que só dá metadados) | preço, licença, fotos | — | — | Pacote ou Tela | V (parcial) |
| MyMiniFactory | API existe (OAuth 2.0, cliente criado nas configurações da conta, referência de envio publicada) | — | pelo site: 5 GB por arquivo compactado, até 25; aprovação do objeto em até 2 dias úteis | diretrizes proíbem raspar ou clonar a plataforma | ? (API a testar; até lá Pacote) | V (parcial) |
| Thangs | Não encontrada | — | — | — | Pacote | C |

## 8. Áudio e música

| Plataforma | API oficial de publicar | Campos mínimos | Formatos e limites | Barreiras | Caminho do CMP | Fonte |
|---|---|---|---|---|---|---|
| SoundCloud | Sim (`POST /tracks` com token de autorização) | título, arquivo | até 4 GB por arquivo e 24 h de áudio; o áudio não pode ser trocado depois | app registrado | API | V |
| Spotify, Deezer, Apple Music (música) | Não: o Spotify encerrou o envio direto em 2019; só por distribuidora | título, artista, compositores, capa quadrada, WAV, data | a distribuidora define (capa costuma ser 3000×3000) | conta numa distribuidora (DistroKid, TuneCore, CD Baby) | Pacote | V (sem API) · C (capa) |
| Podcast (feed RSS: Spotify, Apple e outros) | O feed é o caminho | título, descrição, MP3, capa, número do episódio | — | hospedagem do feed | Episódio novo no feed | C |

## 9. Blog e artigo

| Plataforma | API oficial de publicar | Campos mínimos | Formatos e limites | Barreiras | Caminho do CMP | Fonte |
|---|---|---|---|---|---|---|
| WordPress | Sim (REST: `/wp/v2/media` e `/wp/v2/posts`) | título, conteúdo, `status=draft` ou `publish`; imagem destacada pelo id da mídia | sobe a mídia primeiro, depois o post com `featured_media` | senha de aplicativo (desde o 5.6) só com HTTPS; plugin de segurança pode bloquear; WordPress.com usa OAuth | API (sobe como rascunho) | V |
| Blogger | Sim (API v3, `posts.insert`) | `blogId`, título, conteúdo; `isDraft` opcional | — | OAuth Google, escopo `blogger` | API (rascunho com `isDraft=true`) | V |
| Medium | Fechada: não emite tokens novos nem aceita integrações novas | — | — | tokens antigos ainda funcionam | Não posta | V |
| Substack | Não: a API oficial lançada em 2026 só consulta perfis; publicar só por bibliotecas não oficiais que usam endpoints internos e quebram | — | — | — | Pacote (o CMP não usa caminho não oficial) | V |

---

## Ferramentas de referência (não entram no CMP)

| Ferramenta | O que ensina | Por que não é a base |
|---|---|---|
| Postiz (AGPL-3.0, de 20 a 30+ canais conforme a fonte) | lista de canais e quirks de cada API | servidor Docker com Postgres e Redis ligado o tempo todo; licença AGPL; opcional, separado, só pela API dele |
| Mixpost (Laravel) | agenda simples auto-hospedada | Lite publica em cerca de 3 redes; o resto é pago |
| Ayrshare, upload-post, PostProxy, bundle.social, Blotato (APIs unificadas pagas) | documentam os limites reais de cada rede | os tokens do doug iriam para terceiros |
