# Rodris Studio – site (GitHub Pages)

Site do desenvolvedor e vitrine dos jogos: página inicial com um cartão por jogo, página de cada
jogo (`<jogo>/index.html`), políticas de privacidade e `app-ads.txt`.

## Estrutura

- `index.html`: cartões dos jogos. Jogo em teste fica com o selo "Em breve" e sem link da loja (mas com o link da página dele, se já tiver uma).
- `<jogo>/index.html`: página do jogo (vídeo, recursos, capturas, botão da Play Store). Em teste, "Em breve na Google Play" no lugar do botão (a do Ligato, até o lançamento).
- `style.css`: estilo de todas as páginas, inclusive as políticas de privacidade.
- `lang.js`: português ou inglês (escolha do visitante, senão o idioma do navegador). Cada texto
  aparece duas vezes, com as classes `en` e `pt`; os vídeos trocam de arquivo pelo idioma
  (`data-en` e `data-pt-br`), para não baixar os dois.
- `img/`: arte reduzida para a web (WebP 540 px nas capturas). `og.jpg` é a imagem da prévia ao
  compartilhar o link (WhatsApp, redes), indicada nas tags `og:image`.
- `img/banner.webp` (1600 px) e `img/banner_800.webp`: banner da página inicial, montado por
  `tools/banner.py` com o logo (`~/Projetos/RodrisStudio.png`) e as artes de destaque dos jogos.
  Jogo novo: acrescente a arte no script, gere o PNG e reduza para WebP com 1600 e 800 px.
- `video/`: vídeo promocional reduzido a 540 px, sem som (cerca de 1 MB). Os do Ligato saem do vídeo vertical do jogo (`store/videos/apresentacao-vertical-<pt|en>.mp4` no repositório dele), sem os 3 s finais (o "Grátis na Google Play"), a 30 quadros; as capturas, das da loja (`store/screenshots/`), reduzidas a 540×960.
- Links da Play Store com `referrer=utm_source%3Dsite`, para as instalações vindas do site
  aparecerem nos relatórios de aquisição do Play Console.

## Endereços

- Repositório: https://github.com/Rodris/rodris.github.io (push por SSH: `git@github.com:Rodris/rodris.github.io.git`)
- Site: https://rodris.github.io
- **Política de privacidade do Growall** (Play Console): https://rodris.github.io/growall/privacy.html
- **Política de privacidade do Ligato** (Play Console): https://rodris.github.io/ligato/privacy.html
- **Site do desenvolvedor** (Play Console e AdMob): https://rodris.github.io
- **app-ads.txt**: https://rodris.github.io/app-ads.txt — o AdMob o procura na raiz do site do
  desenvolvedor; por isso o site é o *site de usuário* (repositório `rodris.github.io`).
  Um único arquivo vale para todos os jogos com a mesma conta do AdMob.
- E-mail de contato dos jogos: rodris.gamedev@gmail.com

O GitHub Pages publica a branch `main` sozinho a cada push (*Settings → Pages*).

## Novo jogo

1. Copie `growall/privacy.html` para `<jogo>/` e ajuste (nome do jogo, SDKs que ele usa, data).
2. Acrescente o cartão em `index.html`, com o selo "Em breve" enquanto estiver em teste.
3. No lançamento: troque o selo pelo botão da Play Store e crie `<jogo>/index.html` a partir do
   `growall/index.html`, com a arte reduzida em `img/<jogo>/`.
4. O `app-ads.txt` não muda se o jogo usar a mesma conta do AdMob.
