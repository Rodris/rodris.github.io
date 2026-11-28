# Rodris Games – site (GitHub Pages)

Site do desenvolvedor: página inicial, políticas de privacidade dos jogos e `app-ads.txt`.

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

1. Copie `growall/` para `<jogo>/` e ajuste `privacy.html` (nome do jogo, SDKs que ele usa, data).
2. Acrescente o jogo na lista de `index.html`.
3. O `app-ads.txt` não muda se o jogo usar a mesma conta do AdMob.
