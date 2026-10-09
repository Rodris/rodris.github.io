# Rodris Games – site (GitHub Pages)

Site do desenvolvedor: página inicial, políticas de privacidade dos jogos e `app-ads.txt`.

## Publicar

1. Crie no GitHub um repositório chamado exatamente `<seu-usuário>.github.io` (público).
2. Envie esta pasta para ele (`git init`, `git add .`, `git commit`, `git remote add origin ...`, `git push`).
3. No repositório: *Settings → Pages → Build and deployment → Deploy from a branch*, branch `main`, pasta `/ (root)`.
4. Em alguns minutos o site fica em `https://<seu-usuário>.github.io/`.

## Usar no Play Console e no AdMob

- **Política de privacidade** (ficha de cada jogo): `https://<seu-usuário>.github.io/growall/privacy.html`
- **Site do desenvolvedor** (ficha de cada jogo): `https://<seu-usuário>.github.io`
- **app-ads.txt**: o AdMob procura em `https://<seu-usuário>.github.io/app-ads.txt` — por isso o
  site precisa ser o *site de usuário* (repositório `<seu-usuário>.github.io`), não um site de projeto.
  Um único arquivo vale para todos os jogos com a mesma conta do AdMob.

## Novo jogo

1. Copie `growall/` para `<jogo>/` e ajuste `privacy.html` (nome do jogo, SDKs que ele usa, data).
2. Acrescente o jogo na lista de `index.html`.
3. O `app-ads.txt` não muda se o jogo usar a mesma conta do AdMob.
