# Changelog

Todas as mudanças relevantes deste projeto são documentadas neste arquivo.
O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e o
projeto usa [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [1.1.0] — 2026-12-20

### Alterado

- Campo de endereço desfocado reduzido de `#323232` para `#202124`, o tom mais
  próximo de `#1E1E1E` permitido pelo cálculo de contraste do Chromium.
- `toolbar` definido como `[0, 0, 0]` para atingir o piso do campo de endereço.
- Adicionada a imagem sólida `images/toolbar_background.png` (`#1E1E1E`) em
  `theme_toolbar`, mantendo toolbar, aba ativa, barra de favoritos e painéis em
  `#1E1E1E`.
- Documentação e prévia atualizadas com a limitação técnica e o novo tom.

## [1.0.0] — 2026-12-20

### Adicionado

- Tema Manifest V3 para Brave Origin com a paleta Dark Monochrome do Firefox.
- Ícones em 16, 48 e 128 px e fundo `#121212` para a Nova Aba.
- Prévia visual em `preview.html` e captura em `docs/preview.png`.
- Script de geração de assets (`scripts/generate_assets.py`).
- Script de validação de manifesto, cores e imagens (`scripts/validate.py`).
- Script de empacotamento da distribuição (`scripts/build.sh`).
- Documentação de instalação, reversão e solução de problemas em
  `docs/INSTALL.md`.

[1.1.0]: https://github.com/ederproducer/dark-monochrome-brave-origin/releases/tag/v1.1.0
[1.0.0]: https://github.com/ederproducer/dark-monochrome-brave-origin/releases/tag/v1.0.0
