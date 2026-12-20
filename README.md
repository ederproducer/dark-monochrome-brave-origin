# Dark Monochrome — Brave Origin

[![Brave Origin](https://img.shields.io/badge/Brave%20Origin-159.1.101.67-111111?style=flat-square)](https://brave.com/origin/)
[![Manifest V3](https://img.shields.io/badge/Manifest-V3-1E1E1E?style=flat-square)](manifest.json)
[![Licença MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-CBCBCB?style=flat-square)](LICENSE)

Tema escuro para o **Brave Origin** com a paleta do tema **Dark Monochrome** do
Firefox: fundo `#121212`, superfícies `#1E1E1E`, bordas `#303030` e texto
`#CBCBCB`.

É um tema Manifest V3 padrão do Chromium — **não** é uma extensão funcional: não
possui permissões, scripts, conteúdo remoto ou coleta de dados.

![Prévia do tema Dark Monochrome — Brave Origin](docs/preview.png)

> Prévia gerada a partir de [`preview.html`](preview.html). A imagem é uma
> simulação da interface; veja as limitações conhecidas abaixo para diferenças
> reais de renderização do Chromium.

## Destaques

- Paleta escura de baixo contraste, com superfícies em dois níveis (`#121212` e
  `#1E1E1E`) e texto legível em `#CBCBCB`.
- Faixa de abas, abas inativas e Nova Aba em `#121212`.
- Aba ativa, toolbar, barra de favoritos e dropdown do omnibox em `#1E1E1E`.
- Campo de endereço desfocado em `#202124` — o tom mais próximo de `#1E1E1E`
  que o motor de temas do Chromium consegue produzir.
- Ícones próprios em 16, 48 e 128 px e fundo de Nova Aba em PNG.
- Sem dependências em tempo de execução e sem código executável no tema.
- Scripts para regenerar assets, validar o manifesto e empacotar a distribuição.
- Testado no Brave Origin `159.1.101.67` (Chromium 159) em Linux/Wayland.

## Paleta

| Papel | Cor |
|---|---|
| Fundo: faixa de abas, abas inativas, Nova Aba | `#121212` |
| Superfície: aba ativa, toolbar, barra de favoritos, popup | `#1E1E1E` |
| Campo de endereço desfocado (derivado pelo Chromium) | `#202124` |
| Bordas e separadores | `#303030` |
| Seleção e destaque | `#353535` |
| Texto principal e ícones | `#CBCBCB` |
| Texto de destaque / atenção | `#D9D9D9` |
| Placeholder e ícones secundários | `#767676` |

A borda laranja `#E58D15` presente nas capturas de referência é a decoração de
janela do Hyprland, não parte do tema do Firefox; por isso não é controlada por
este tema.

## Mapeamento Firefox → Brave Origin

| Elemento | Como fica no Brave Origin |
|---|---|
| Faixa de abas e abas inativas | `#121212` via `frame`, `frame_inactive`, `background_tab` e `background_tab_inactive` |
| Aba ativa | `#1E1E1E` via imagem `theme_toolbar` |
| Toolbar e barra de favoritos | `#1E1E1E` via imagem `theme_toolbar` (64×64, sólida) |
| Campo de endereço | `#202124` desfocado e `#1E1E1E` focado (`omnibox_background`) — derivado de `toolbar` pelo Chromium |
| Textos, ícones e favoritos | `#CBCBCB` via `tab_text`, `tab_background_text`, `toolbar_text`, `toolbar_button_icon`, `bookmark_text` e `omnibox_text` |
| Dropdown do omnibox | `#1E1E1E` via `omnibox_background` |
| Nova aba | `#121212` via `theme_ntp_background` + `ntp_background`, com textos `#CBCBCB` e links `#D9D9D9` |

### Limitações do formato de temas do Chromium

- **Campo de endereço:** com o campo desfocado, o Chromium calcula
  `kColorToolbarBackgroundSubtleEmphasis` a partir de `toolbar` com contraste
  mínimo de 1,3 contra `gfx::kGoogleGrey900` (`#202124`). `#1E1E1E` tem
  contraste 1,26 contra preto, abaixo do mínimo, então não é possível chegar
  exatamente a ele sem alterar o código do Chromium/Brave. O tema usa
  `toolbar: [0, 0, 0]` e pinta a interface com a imagem `theme_toolbar` em
  `#1E1E1E`; o campo desfocado atinge o piso `#202124` (3 níveis acima de
  `#1E1E1E`). Com o campo focado, o Chromium usa `omnibox_background`, que é
  `#1E1E1E`.
- **Barras de informação (infobars):** o Chromium usa a cor `toolbar`
  diretamente no fundo delas; por isso aparecem em `#000000`. Elas são
  transitórias e não têm chave própria no manifesto de tema.
- **Fundo da Nova Aba:** se o Brave estiver com uma cor de fundo personalizada
  para a Nova Aba, essa preferência prevalece sobre a imagem do tema. Em
  **Personalizar → Cor de fundo**, use `#121212` ou redefina para seguir o tema.
- **Menus e popups:** seguem o esquema escuro nativo do Chromium/Brave e não são
  controlados cor por cor pelo manifesto de tema.

## Instalação

Há duas formas principais de aplicar o tema. O guia completo, com reversão e
solução de problemas, está em **[docs/INSTALL.md](docs/INSTALL.md)**.

### Opção 1 — Carregar sem compactação (mais simples)

1. Clone este repositório:
   ```bash
   git clone https://github.com/ederproducer/dark-monochrome-brave-origin.git
   ```
2. Abra `brave-origin://extensions`.
3. Ative o **Modo do desenvolvedor**.
4. Clique em **Carregar sem compactação** e selecione a pasta que contém o
   `manifest.json`.
5. O tema **Dark Monochrome — Brave Origin** é aplicado imediatamente. Se
   aparecer o aviso de instalação, não clique em **Undo**.

> Mantenha a pasta no mesmo caminho absoluto após carregar. Se ela for movida ou
> renomeada, remova o tema antigo e carregue novamente pela nova pasta.

### Opção 2 — Carregar junto com o Brave Origin (persistente)

Use esta opção para que o tema seja carregado automaticamente em toda inicialização.

**Em instalações Omarchy que usam o wrapper `brave-origin`:**

1. Faça backup do arquivo de flags:
   ```bash
   cp ~/.config/brave-origin-flags.conf ~/.config/brave-origin-flags.conf.bak
   ```
2. Edite `~/.config/brave-origin-flags.conf`. Se já existir uma linha
   `--load-extension=`, acrescente o caminho absoluto do tema ao final dela,
   separado por vírgula:
   ```text
   --load-extension=/caminho/absoluto/dark-monochrome-brave-origin
   ```
   Exemplo com outras extensões:
   ```text
   --load-extension=/caminho/ext1,/caminho/ext2,/caminho/absoluto/dark-monochrome-brave-origin
   ```
3. Feche e abra o Brave Origin novamente.

**Em outras instalações Linux:** acrescente
`--load-extension=/caminho/absoluto/dark-monochrome-brave-origin` ao comando de
inicialização do Brave Origin (por exemplo, no `Exec=` do arquivo `.desktop`). Se
já houver `--load-extension`, combine os caminhos separados por vírgula.

### Ajuste opcional da Nova Aba

Depois de aplicar, abra uma Nova Aba → **Personalizar** → **Cor de fundo** e use
`#121212`, ou redefina o fundo para seguir o tema. Isso só é necessário se o
Brave estiver usando uma cor personalizada.

### Reverter / remover

- **Opção 1:** abra `brave-origin://extensions`, remova
  **Dark Monochrome — Brave Origin** e escolha outro tema em
  `brave-origin://settings/appearance`.
- **Opção 2:** remova o caminho do tema da linha `--load-extension=` em
  `~/.config/brave-origin-flags.conf` (ou restaure o backup), feche o Brave e
  abra novamente.

## Estrutura do repositório

```text
dark-monochrome-brave-origin/
├── manifest.json                # tema Manifest V3
├── icons/                       # ícones 16, 48 e 128 px
├── images/
│   ├── toolbar_background.png   # superfície #1E1E1E da toolbar/aba ativa
│   └── ntp_background.png       # fundo #121212 da Nova Aba
├── preview.html                 # prévia visual interativa
├── docs/
│   ├── INSTALL.md               # guia de instalação, reversão e troubleshooting
│   └── preview.png              # captura da prévia usada no README
├── scripts/
│   ├── generate_assets.py       # regenera ícones e fundo da Nova Aba
│   ├── validate.py              # valida manifesto, cores e assets
│   └── build.sh                 # valida e gera dist/dark-monochrome-brave-origin.zip
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## Desenvolvimento

Requisitos para os scripts: Python 3 com `pycairo` (`python-cairo` no Arch Linux)
e `zip`.

```bash
# Validar manifesto, cores e assets
python3 scripts/validate.py

# Regenerar ícones e fundo da Nova Aba
python3 scripts/generate_assets.py

# Empacotar a distribuição em dist/
./scripts/build.sh
```

O ZIP gerado contém o tema completo e a documentação. Para usar o ZIP no Brave,
descompacte-o primeiro em uma pasta e carregue-a com **Carregar sem
compactação** — o Chromium não instala diretamente um ZIP de tema por essa tela.

Para visualizar a prévia sem aplicar o tema:

```bash
xdg-open preview.html
```

## Validação

- Manifesto conferido com `scripts/validate.py`: JSON válido, cores RGB no
  intervalo 0–255, chaves reconhecidas pelo Chromium e dimensões dos PNGs.
- Tema carregado e conferido em perfil temporário isolado com **Brave Origin
  159.1.101.67** em Sway headless: faixa de abas `#121212`, aba ativa, toolbar e
  barra de favoritos `#1E1E1E`, campo de endereço desfocado `#202124`, textos
  `#CBCBCB` e Nova Aba `#121212`.
- Também verificado no perfil real em Linux/Wayland com o tema ativo.

## Licença

Distribuído sob a licença [MIT](LICENSE).

Este projeto não é afiliado à Brave Software. Brave e Brave Origin são marcas de
seus respectivos titulares.
