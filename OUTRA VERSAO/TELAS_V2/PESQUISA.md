# CMP V2 · Pesquisa (16/11/2026)

*Feita pelo Claude para o redesenho do CMP. 1ª rodada: 16 buscas e 1 leitura direta da documentação do TikTok (a cota acabou). 2ª rodada, no mesmo dia: mais 16 buscas, que fecharam boa parte das lacunas (fontes 26 a 41). O que ainda não foi conferido está marcado "C" em `PLATAFORMAS.md`.*

## O que mudou em relação ao desenho antigo

1. O desenho antigo partia do Postiz como base. A pesquisa mostrou que **o gargalo não é o agendador, é a permissão de cada rede**: TikTok, YouTube e Pinterest deixam app novo publicar só no modo privado ou de teste até a auditoria ou aprovação. O CMP V2 abre esses pedidos no primeiro dia e mostra para cada rede se o post vai sair público, privado ou como rascunho.
2. **3D tem um atalho**: o MakerWorld importa modelos do Thingiverse e do Printables vinculados, como rascunho. Como o Thingiverse tem API e os outros dois não, a rota passa a ser publicar no Thingiverse e importar no MakerWorld.
3. **Música não tem API no Spotify**: o envio direto acabou em 2019, só por distribuidora. O CMP monta o pacote, mas não promete publicar.
4. **X passou a cobrar por post** (plano grátis fechado para novos em 2026; post com link custa mais). O custo aparece na revisão.
5. **Medium fechou** as integrações novas. Vai para "não posta".
6. Limites divergem até dentro da própria documentação (Instagram 100 contra 50 posts, LinkedIn 500 MB contra 5 GB). Por isso a regra vem de uma tabela com data de revisão, e quando existe um endpoint que diz o limite (o `content_publishing_limit` do Instagram, o `creator_info` do TikTok), o CMP pergunta à rede em vez de usar número fixo.

## Fontes

| # | Fonte | O que aprendi |
|---|---|---|
| 1 | [YouTube Data API · Videos: insert](https://developers.google.com/youtube/v3/docs/videos/insert) | Envios de projetos não verificados criados depois de 28/07/2020 ficam privados até a auditoria. Fontes novas falam em cota própria para envios. Conclusão: o 1º envio é de ensaio e confere a visibilidade real. |
| 2 | [Google API Error 403: Unverified App (Ayrshare)](https://www.ayrshare.com/solutions/google-api-error-403-unverified-app-how-to-fix-the-audit-pipeline/) | O caminho da auditoria do Google e o erro que aparece sem ela. |
| 3 | [TikTok · Content Posting API, Direct Post](https://developers.tiktok.com/doc/content-posting-api-reference-direct-post) | `privacy_level` obrigatório e tirado do `creator_info`; legenda até 2.200; MP4, MOV, WebM; endereço de envio vale 1 h; 6 pedidos de início por minuto; cliente não auditado só posta em conta privada. |
| 4 | [TikTok · Content Sharing Guidelines](https://developers.tiktok.com/doc/content-sharing-guidelines) | Cliente não auditado: até 5 usuários em 24 h e post só visível ao dono. |
| 5 | [Meta · Instagram Content Publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing/) | 100 posts por 24 h, carrossel conta 1, consultar `content_publishing_limit`; vídeo único publicado vira Reels. |
| 6 | [Blotato · Instagram posting API](https://www.blotato.com/blog/instagram-posting-api) | A própria Meta mostra 100 numa página e 50 em outra; container de vídeo expira em 24 h se não for publicado. |
| 7 | [Meta · Threads overview](https://developers.facebook.com/documentation/threads/overview) e [Threads posts](https://developers.facebook.com/documentation/threads/posts) | 250 posts por 24 h; 500 caracteres; emoji conta pelos bytes; vídeo até 5 min e 1 GB. |
| 8 | [LinkedIn · Posts API](https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api) e [Videos API](https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/videos-api) | `w_member_social` pelo produto "Share on LinkedIn"; página exige `w_organization_social` e administrador; vídeo em 3 passos com ETag. |
| 9 | [PostProxy · Pinterest API posting](https://postproxy.dev/blog/pinterest-api-posting-integration-guide/) e [Pinterest Developers](https://developers.pinterest.com/docs/content/update/) | Vídeo precisa de capa; acesso Trial deixa o pin visível só para o dono e limita a 1.000 chamadas por dia; vídeo de 4 s a 15 min. |
| 10 | [Google Workspace · limites de envio do Gmail](https://knowledge.workspace.google.com/admin/gmail/gmail-sending-limits-in-google-workspace) | 25 MB por mensagem antes da codificação; 2.000 por dia em 24 h corridas; 500 destinatários por mensagem pela API. |
| 11 | [Mercado Livre · Publicação de produtos](https://developers.mercadolivre.com.br/pt-br/publicacao-de-produtos) e [Validações](https://developers.mercadolivre.com.br/pt-br/validacoes) | Foto obrigatória no Silver desde 20/01/2026; atributos obrigatórios vêm da categoria (erro 147); categoria tem de ser folha; novo modelo "User Products". |
| 12 | [go-shopee (cliente da Shopee Open Platform)](https://pkg.go.dev/github.com/ultramcu/go-shopee) | Campos obrigatórios do `add_item`: categoria, nome, descrição, preço, peso, imagem e logística. |
| 13 | [SoundCloud for Developers](https://developers.soundcloud.com/docs/api) e [contexto da API](https://developers.soundcloud.com/docs/llm-context) | `POST /tracks` com token; até 4 GB e 24 h de áudio; o áudio não troca depois. |
| 14 | [Comunidade Spotify · API para enviar música](https://community.spotify.com/t5/Spotify-for-Developers/API-for-uploading-custom-music-to-Spotify/td-p/5003605) | Não existe API pública de envio; só distribuidora. |
| 15 | [Bambu Lab Wiki · subir modelos no MakerWorld](https://wiki.bambulab.com/en/makerworld/tutorials/how-to-upload-models) e [perfil de impressão](https://wiki.bambulab.com/en/MakerWorld/tutorials/print-profile-upload) | Envio só pelo site; importa de Printables e Thingiverse como rascunho; perfil precisa de foto real da impressão. |
| 16 | [Fórum Prusa · API do Printables](https://forum.prusa3d.com/forum/english-forum-general-discussion-announcements-and-releases/printables-application-programmable-interface-api) | Não há API; quem precisou usou automação do navegador. |
| 17 | [thingiverse-publisher (PyPI)](https://pypi.org/project/thingiverse-publisher/) e [gem Thingiverse::Things](https://www.rubydoc.info/gems/thingiverse/0.0.5/Thingiverse/Things) | Fluxo real: `POST /things`, enviar arquivos, `POST /things/{id}/publish`, com OAuth. |
| 18 | [Gist · cliente GraphQL do Cults3D](https://gist.github.com/sunny/c2ad09718a515304d318d8db095bee34) e [Composio · Cults](https://docs-ftypxlhm4.preview.composio.dev/toolkits/cults.md) | GraphQL com usuário e senha; os arquivos 3D não vêm pela API, só os dados. |
| 19 | [Medium · ajuda sobre a API](https://help.medium.com/hc/en-us/articles/213480228) | Medium não emite tokens novos nem aceita integrações novas. |
| 20 | [Engadget · Bluesky aceita vídeos de 10 minutos](https://engadget.com/2244638/bluesky-now-supports-10-minute-videos-larger-file-sizes/) | Vídeo subiu para 10 min e 300 MB. |
| 21 | [PostProxy · preço da API do X em 2026](https://postproxy.dev/blog/x-api-pricing-2026) e [Data365](https://data365.co/guides/twitter-api-limitations-and-pricing) | Paga por uso; cerca de US$ 0,015 por post e US$ 0,20 com link; plano grátis fechado para novos. Fontes de terceiros. |
| 22 | [Postiz · documentação](https://www.mintlify.com/gitroomhq/postiz-app) e [Postiz · TikTok](https://www.mintlify.com/gitroomhq/postiz-app/platforms/tiktok) | De 20 a 30+ canais (incluindo Bluesky, Mastodon, Kick, Twitch, Discord, Telegram); instalação por Docker Compose; AGPL-3.0. |
| 23 | [Blotato · Mixpost contra Postiz](https://www.blotato.com/blog/mixpost-vs-postiz) e [Mixpost no Packagist](https://packagist.org/packages/inovector/mixpost) | Mixpost Lite publica em cerca de 3 redes; o Pro (pago) chega a 11 ou 12. |
| 24 | [PostProxy · regras das APIs em 2026](https://postproxy.dev/blog/social-media-platform-api-rules-rate-limits-media-specs/) | Visão comparada de limites e quirks; serve de lista para a revisão mensal da tabela. |
| 25 | [Ayrshare · Instagram](https://www.ayrshare.com/docs/apis/post/social-networks/instagram) | Concorrente de API unificada paga; mostra os erros mais comuns de quem publica pelo Instagram. |
| 26 | [Social Media Today · Shorts de 3 minutos para todos](https://www.socialmediatoday.com/news/youtube-expands-3-minute-shorts-to-all-users/736967/) e [Ayrshare · YouTube](https://www.ayrshare.com/docs/apis/post/social-networks/youtube) | Desde 15/10/2024 vídeo vertical ou quadrado de até 3 min vira Shorts; não há endpoint próprio, é o mesmo `videos.insert`. |
| 27 | [Telegram Bot API · sendVideo](https://core.telegram.org/bots/api/methods/sendvideo.md) | Robô envia vídeo de até 50 MB; legenda de 0 a 1.024 depois de interpretar a formatação. |
| 28 | [Etsy · Listings Tutorial](https://developers.etsy.com/documentation/tutorials/listings/) | Campos mínimos do rascunho: quantity, title, description, price, who_made, when_made, taxonomy_id; físico pede perfil de frete e prazo de preparo. |
| 29 | [Vimeo · How do I upload videos using the API](https://help.vimeo.com/hc/en-us/articles/22366164249105-How-do-I-upload-videos-using-the-API) e [Vimeo · envio resumível](https://help.vimeo.com/hc/en-us/articles/12427702539665) | Envio "tus" retomável a partir do último byte, ou "pull"; progresso por HEAD. Modelo para o envio retomável do CMP. |
| 30 | [Discord · File Attachments FAQ](https://support.discord.com/hc/hi-in/articles/25444343291031-File-Attachments-FAQ) e [issue 6058 da documentação da API](https://github.com/discord/discord-api-docs/issues/6058) | 20 MB para quem não assina; webhooks falhando entre 8 e 25 MB. Por isso o CMP usa 8 MB como teto seguro. |
| 31 | [Kuaishou · SDK do servidor (espelho)](https://apifox.com/apidoc/docs-site/462993/doc-391266) | O Kuaishou chinês tem escopo `user_video_publish`; nada equivalente achado para o Kwai do Brasil. Kwai segue "não posta". |
| 32 | [Rapid Developers · automatizar o WordPress](https://www.rapidevelopers.com/api-automations/how-to-automate-wordpress-blog-publishing-using-the-api) e [Lilting · segurança da REST API do WordPress em 2026](https://lilting.ch/en/articles/wordpress-rest-api-auth-cors-rate-limit) | Senha de aplicativo só com HTTPS; sobe a mídia, depois o post com `featured_media`; rascunho com `status=draft`. |
| 33 | [MyMiniFactory · para desenvolvedores](https://www.myminifactory.com/pages/for-developers), [diretrizes da API](https://myminifactory.com/pages/api-guidelines) e [aprovação de arquivos](https://creator.myminifactory.com/file-approval) | API com OAuth 2.0 e referência de envio; aprovação do objeto em até 2 dias úteis; proibido raspar. |
| 34 | [Google · Blogger API posts.insert](https://developers.google.com/blogger/docs/3.0/reference/posts/insert?hl=pt-br) | `POST /blogs/{blogId}/posts`, `isDraft` opcional, escopo `blogger`. |
| 35 | [DEV · Substack tem API em 2026?](https://dev.to/equinoxaifinancergb/does-substack-have-an-api-2026-and-what-you-can-actually-get-29il) | A API oficial só consulta perfis; publicar só por bibliotecas não oficiais. O CMP fica no Pacote. |
| 36 | [Amazon SP-API · putListingsItem](https://developer-docs.amazon.com/sp-api/reference/putlistingsitem) e [guia de uso da Listings Items API](https://developer-docs.amazon.com/sp-api/docs/listings-items-api-v2021-08-01-use-case-guide) | Os obrigatórios vêm do esquema da Product Type Definitions API; o CMP baixa o esquema e valida antes de enviar. |
| 37 | [Mastodon · Posting](https://docs.joinmastodon.org/user/posting/) | 500 caracteres no padrão, link conta 23; limites reais por servidor em `/api/v2/instance`. |
| 38 | [Digital Applied · Instagram limita hashtags a 5](https://www.digitalapplied.com/blog/instagram-limits-hashtags-5-organic-reach-strategy-2026) e [Circleboom · hashtags em 2026](https://circleboom.com/blog/how-many-hashtags-should-you-use-on-instagram-in-2026/) | Fontes divergem (5 contra 30). O CMP adota 5 até conferir na central de ajuda; é o exemplo de por que a regra mora numa tabela com data. |
| 39 | [Meta · Reels Publishing API](https://developers.facebook.com/docs/video-api/guides/reels-publishing) | Reels da Página em 3 passos; `pages_manage_posts`; 9:16; 30 Reels pela API em 24 h. |
| 40 | [bundle.social · API do protocolo AT](https://bundle.social/blog/bluesky-at-protocol-api) e [upload-post · guia Bluesky](https://www.upload-post.com/bluesky-api/) | Post = 300 grafemas e 3.000 bytes; `createRecord`; limite de logins. O CMP guarda a sessão. |
| 41 | [X · Counting characters](https://docs.x.com/fundamentals/counting-characters) | Contagem ponderada oficial; a conta certa é a da biblioteca twitter-text. O conferidor do CMP reproduz essa regra. |

## Concorrentes e o que o CMP pega de cada um

| Produto | Pega | Não pega |
|---|---|---|
| Postiz | lista de canais, ideia de "um post, vários canais" | servidor sempre ligado, AGPL dentro do código, gerador de texto com chave da OpenAI |
| Mixpost | agenda simples e local | poucas redes de graça |
| APIs unificadas (Ayrshare, upload-post, PostProxy, bundle.social, Blotato) | documentação dos limites reais e dos erros | mandar os tokens do doug para uma empresa de fora |
| Buffer, Hootsuite, Metricool (do desenho antigo) | calendário e relatório | pagos; não montam texto por objetivo; não cobrem 3D, áudio nem marketplace |

**O que nenhum faz e o CMP faz:** área de configuração por tipo de arquivo (vídeo, 3D, áudio, produto, texto/e-mail) valendo para todas as plataformas daquele tipo; conferência imediata ao escolher o arquivo; rota 3D Thingiverse → MakerWorld; aprendizado em grafo no formato do Nerael.

## O que ainda fica sem conferir

Conferidos na 2ª rodada: Shorts, Kwai, Vimeo, Facebook Reels, hashtags do Instagram, contagem do X, Bluesky, Mastodon, Telegram, Discord, Amazon, Etsy, MyMiniFactory, WordPress, Blogger e Substack.

Ainda "C" ou "?": Magalu, TikTok Shop, Thangs, Outlook (limites), Reddit, Tumblr, Twitch, Kick, Instagram Stories pela API, limite diário do Gmail gratuito e duração máxima do Reels do Facebook. Entram na revisão de 16/12/2026. Divergências abertas: hashtags do Instagram (5 ou 30), limite do webhook do Discord, limite de vídeo do LinkedIn (500 MB ou 5 GB) e cota do YouTube por envio.
