# Contribuindo

Contribuições são bem-vindas: relatos de problemas, sugestões de paleta, ajustes
de documentação e melhorias nos scripts.

## Abrindo uma issue

Inclua:

- versão do Brave Origin (`brave-origin --version`) e distribuição/sessão
  (Wayland ou X11);
- método de instalação usado (Carregar sem compactação ou `--load-extension`);
- comportamento observado e comportamento esperado;
- captura de tela, se possível, sem dados pessoais.

## Enviando um pull request

1. Faça um fork do repositório e crie uma branch descritiva:
   ```bash
   git checkout -b feat/minha-melhoria
   ```
2. Faça as alterações mantendo o estilo e a documentação em português.
3. Valide o manifesto e os assets:
   ```bash
   python3 scripts/validate.py
   ./scripts/build.sh
   ```
4. Se alterar a aparência, atualize também `preview.html` e `docs/preview.png`.
5. Teste em um **perfil temporário isolado**, sem tocar no seu perfil real:
   ```bash
   brave-origin --user-data-dir=/tmp/brave-theme-test \
     --load-extension="$PWD" --no-first-run --no-default-browser-check
   ```
6. Descreva no PR o que mudou e como foi testado.

## Escopo do tema

- O tema usa apenas chaves de manifesto reconhecidas pelo Chromium.
- Não adicione scripts, permissões, conteúdo remoto ou dependências de rede.
- Mudanças de cor devem manter contraste adequado para texto e ícones.
