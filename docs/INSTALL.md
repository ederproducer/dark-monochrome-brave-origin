# Guia de instalação — Dark Monochrome para Brave Origin

Este guia cobre a aplicação do tema, verificação, atualização, reversão e
solução de problemas. O tema é um pacote de tema Manifest V3 do Chromium e não
instala scripts nem solicita permissões.

## Requisitos

- **Brave Origin** em versão recente baseada em Chromium (testado em
  `159.1.101.67`, Chromium 159).
- A pasta do repositório com `manifest.json` na raiz.
- Para o método por linha de comando: acesso ao arquivo de flags do Brave ou ao
  atalho de inicialização.

Obtenha o tema:

```bash
git clone https://github.com/ederproducer/dark-monochrome-brave-origin.git
cd dark-monochrome-brave-origin
```

> Use sempre o **caminho absoluto** da pasta nos comandos e flags. Caminhos com
> `~` não são expandidos dentro de argumentos `--load-extension=...`.

## Método 1 — Carregar sem compactação

Recomendado para uso local e para testar alterações.

1. Abra `brave-origin://extensions`.
2. Ative o **Modo do desenvolvedor**, no canto superior direito.
3. Clique em **Carregar sem compactação**.
4. Selecione a pasta raiz do repositório (a que contém `manifest.json`).
5. Confirme que o cartão **Dark Monochrome — Brave Origin** aparece na lista e
   que o tema é aplicado imediatamente.
6. Se aparecer o aviso `Installed theme "Dark Monochrome — Brave Origin"`, não
   clique em **Undo**.

### Observações

- A pasta precisa permanecer no mesmo caminho absoluto. O Chromium identifica
  extensões carregadas sem compactação pelo caminho; se mover ou renomear a
  pasta, remova o tema antigo e carregue novamente o novo caminho.
- Para atualizar o tema após um `git pull`, use o botão de recarregar no cartão
  da extensão em `brave-origin://extensions` ou reinicie o Brave Origin.
- O método não altera arquivos em `/usr/share` nem instala nada globalmente.

## Método 2 — Carregar automaticamente com `--load-extension`

Use este método para que o tema acompanhe todas as inicializações do Brave
Origin.

### 2.1. Omarchy / wrapper `brave-origin`

O wrapper `/usr/bin/brave-origin` lê as flags de
`~/.config/brave-origin-flags.conf`, uma por linha, e as repassa ao binário do
Brave Origin.

1. Faça backup do arquivo:
   ```bash
   cp ~/.config/brave-origin-flags.conf ~/.config/brave-origin-flags.conf.bak
   ```
2. Abra `~/.config/brave-origin-flags.conf` e localize a linha
   `--load-extension=`, se existir.
3. Acrescente o caminho absoluto do tema ao final da mesma linha, precedido de
   vírgula:
   ```text
   --load-extension=/caminho/ext1,/caminho/ext2,/caminho/absoluto/dark-monochrome-brave-origin
   ```
   Se não houver linha `--load-extension=`, crie uma:
   ```text
   --load-extension=/caminho/absoluto/dark-monochrome-brave-origin
   ```
   Use uma única linha `--load-extension=` com todos os caminhos separados por
   vírgula.
4. Feche todas as janelas do Brave Origin e abra-o novamente.

Exemplo de verificação no arquivo do perfil:

```bash
python3 - <<'PY'
import json
from pathlib import Path
p = Path.home() / ".config/BraveSoftware/Brave-Origin/Default/Preferences"
d = json.loads(p.read_text())
print(d.get("extensions", {}).get("theme"))
PY
```

O campo `pack` deve apontar para a pasta do tema.

### 2.2. Outras instalações Linux

Acrescente a flag ao comando de inicialização do Brave Origin:

```bash
brave-origin --load-extension=/caminho/absoluto/dark-monochrome-brave-origin
```

Para tornar persistente em um atalho `.desktop`, edite o arquivo em
`~/.local/share/applications/` e inclua a flag na linha `Exec=`. Se já houver
outro `--load-extension`, junte os caminhos com vírgula:

```text
Exec=brave-origin --load-extension=/caminho/ext1,/caminho/absoluto/dark-monochrome-brave-origin %U
```

## Ajustar o fundo da Nova Aba

O tema inclui `images/ntp_background.png` em `#121212` e define
`ntp_background`/`theme_ntp_background`, mas o Brave permite que o usuário
escolha uma cor personalizada para a Nova Aba, que tem prioridade.

Para ficar igual à referência:

1. Abra uma Nova Aba.
2. Clique em **Personalizar** (ícone de engrenagem).
3. Em **Cor de fundo**, use `#121212`.
4. Alternativamente, redefina o fundo da Nova Aba para seguir o tema, se a opção
   estiver disponível.

## Verificação

Depois de aplicar, confira:

- `brave-origin://extensions` mostra **Dark Monochrome — Brave Origin**.
- A faixa de abas e as abas inativas ficam em `#121212`.
- A aba ativa, a toolbar e a barra de favoritos ficam em `#1E1E1E`.
- O campo de endereço fica em `#202124` quando desfocado (mínimo permitido pelo
  Chromium) e em `#1E1E1E` quando focado.
- Os textos e ícones principais ficam em `#CBCBCB`.
- A Nova Aba fica em `#121212` quando não há cor personalizada conflitante.

## Atualização

```bash
cd /caminho/absoluto/dark-monochrome-brave-origin
git pull
```

Depois:

- Método 1: clique em **Recarregar** no cartão da extensão em
  `brave-origin://extensions`.
- Método 2: reinicie o Brave Origin.

Se os assets forem alterados no código-fonte, regenere-os com
`python3 scripts/generate_assets.py` antes de recarregar.

## Reversão / desinstalação

### Método 1

1. Abra `brave-origin://extensions`.
2. Remova **Dark Monochrome — Brave Origin**.
3. Escolha outro tema em `brave-origin://settings/appearance`, se desejado.

### Método 2

1. Feche o Brave Origin.
2. Remova o caminho do tema da linha `--load-extension=` em
   `~/.config/brave-origin-flags.conf`, ou restaure o backup:
   ```bash
   cp ~/.config/brave-origin-flags.conf.bak ~/.config/brave-origin-flags.conf
   ```
3. Abra o Brave Origin novamente.
4. Se necessário, selecione outro tema em `brave-origin://settings/appearance`.
5. Se tiver alterado a cor da Nova Aba, redefina-a em **Personalizar**.

## Solução de problemas

| Sintoma | Causa provável | Solução |
|---|---|---|
| Tema não aparece após **Carregar sem compactação** | Pasta selecionada não contém `manifest.json` na raiz | Selecione a pasta correta do repositório e tente novamente |
| Tema sumiu após mover a pasta | Extensão sem compactação depende do caminho absoluto | Remova o cartão antigo e carregue o novo caminho |
| Tema não é aplicado ao reiniciar | Flag ausente, caminho relativo ou linha `--load-extension=` duplicada | Use uma única linha com caminhos absolutos separados por vírgula e reinicie |
| Outra extensão não carrega mais | A linha `--load-extension=` foi substituída em vez de acrescentada | Combine todos os caminhos na mesma linha ou restaure o backup |
| Nova Aba continua em outra cor | Cor personalizada da Nova Aba no Brave prevalece | Ajuste em **Personalizar → Cor de fundo** para `#121212` |
| Campo de endereço não é exatamente `#1E1E1E` | Limitação do Chromium: o tom desfocado é derivado de `toolbar` com contraste mínimo de 1,3 | Comportamento esperado; resultado é `#202124` (desfocado) e `#1E1E1E` (focado) |
| Aviso de tema com botão **Undo** | O Brave permite desfazer a aplicação recém-instalada | Não clique em **Undo** se quiser manter o tema |

Para problemas não listados, abra uma issue em
<https://github.com/ederproducer/dark-monochrome-brave-origin/issues> incluindo
versão do Brave Origin (`brave-origin --version`), método de instalação e o
comportamento observado.
