<div align="center">

# Bisca

_O jogo de cartas Bisca no terminal, contra o computador._

<img src="docs/icons/python.svg" width="48" height="48" alt="Python" title="Python" />
<img src="docs/icons/pytest.svg" width="48" height="48" alt="pytest" title="pytest" />

[![Licença MIT](docs/icons/licenca-mit.svg)](LICENSE)

🇧🇷 Português | [🇺🇸 English](en.md)

</div>

## Sobre

Uma versão de linha de comando do jogo de cartas **Bisca**, feita em Python. Jogue contra o computador, acompanhe a pontuação e, se quiser, veja as cartas e as decisões do adversário no modo de depuração.

![Partida de Bisca no terminal, com o trunfo, as cartas da mão e a escolha da jogada](docs/capa.webp)

## Funcionalidades

- Partida contra o computador, com placar.
- Regras da Bisca explicadas no próprio jogo.
- Modo de depuração, que mostra as cartas do computador e o motivo de cada jogada dele.
- Pode virar um executável único, sem precisar do Python para jogar.

## Instalação

### Requisitos

- Python 3.11 ou superior
- `uv` (ou `pip`)

> [!TIP]
> Para instalar o `uv`, execute:
>
> ```bash
> pip install uv
> ```

### Passo a passo

```bash
git clone https://github.com/davi-furtado/bisca.git
cd bisca
uv sync
```

### Com Docker

Em vez dos passos acima, com o [Docker](https://docs.docker.com/get-started/get-docker/) instalado, rode na pasta do projeto:

```bash
docker build -t bisca .
docker run --rm -it bisca
```

O `-it` é necessário, porque o jogo é controlado pelo teclado.

## Como usar

Inicie o jogo com:

```bash
uv run main.py
```

No início, escolha se deseja ativar o modo de depuração e consultar as regras. Em cada rodada, selecione uma carta quando for sua vez; o computador joga automaticamente. Pressione Ctrl+C para sair a qualquer momento.

## Regras

- O baralho tem 40 cartas: quatro naipes com dez valores cada.
- Cada jogador começa com três cartas. Após cada rodada, os jogadores compram cartas enquanto houver cartas no monte.
- O naipe da carta virada define o **trunfo**, que vence cartas dos outros naipes. Ela é sorteada no início (se sair um 7 ou Ás, outra carta é sorteada) e é a última a ser comprada.
- Dentro do mesmo naipe, vence a carta de maior força. Se as cartas forem de naipes diferentes e nenhuma for trunfo, vence quem começou a rodada.
- O Ás de trunfo só pode ser jogado depois que o 7 de trunfo sair, a não ser que seja a última carta da mão. Ele pode ser jogado na mesma rodada em que o 7 sai, capturando-o.
- O objetivo é marcar mais de 60 pontos. Os valores são:

| Carta | Pontos |
| --- | ---: |
| Ás | 11 |
| 7 | 10 |
| Rei | 4 |
| Valete | 3 |
| Dama | 2 |
| Demais cartas | 0 |

O modo de depuração mostra as cartas do computador, o topo do monte, o placar parcial e uma explicação da jogada escolhida pelo computador.

## Desenvolvimento

### Testes

Execute os testes com:

```bash
uv run pytest
```

### Estrutura

Gerada com o [PyleTree](https://github.com/davi-furtado/pyletree) (`pyletree -git -d -n -i "docs/icons/*"`); os comentários foram acrescentados à mão:

```text
bisca/
├── docs/
│   ├── icons/     # imagens deste README e os links delas
│   └── capa.webp
├── tests/         # testes automáticos
│   ├── test_cartas.py
│   ├── test_estrategia.py
│   ├── test_interface.py
│   ├── test_main.py
│   ├── test_naipe.py
│   ├── test_partida.py
│   └── test_regras.py
├── .dockerignore
├── .editorconfig
├── .gitattributes
├── .gitignore
├── .python-version
├── carta.py       # cartas
├── Dockerfile     # imagem Docker
├── en.md          # este README em inglês
├── estrategia.py  # decisões do computador
├── interface.py   # menus e mensagens no terminal
├── LICENSE
├── main.py        # conduz o jogo, ligando a partida à interface
├── naipe.py       # naipes
├── partida.py     # estado da partida: distribuição, rodadas, compras e pontuação
├── pyproject.toml
├── README.md
├── regras.py      # trava do Ás de trunfo
├── uv.lock
└── valor.py       # valores
```

### Criar executável com PyInstaller

Com as dependências instaladas por `uv sync`, gere um executável de arquivo único:

```bash
uv run pyinstaller --clean --onefile --name bisca main.py
```

O executável será criado na pasta `dist`. No Windows, inicie o jogo com:

```powershell
.\dist\bisca.exe
```

O PyInstaller gera um executável para o sistema operacional em que o comando é executado; crie o pacote separadamente em cada sistema de destino.

## Histórico de versões

Ainda não há versões publicadas. Todas as mudanças estão no [histórico de commits](https://github.com/davi-furtado/bisca/commits/main).

## Como contribuir

Encontrou um erro ou tem uma ideia? Abra uma [issue](https://github.com/davi-furtado/bisca/issues). Para enviar uma mudança:

1. Faça um [fork](https://github.com/davi-furtado/bisca/fork) do repositório.
2. Crie um branch: `git checkout -b minha-mudanca`.
3. Faça o commit: `git commit -m "Descreva a mudança"`.
4. Envie o branch: `git push origin minha-mudanca`.
5. Abra um pull request.

Antes de enviar, rode os testes com `uv run pytest`.

## Autores

- [Davi Reis Furtado](https://github.com/davi-furtado)

## Licença

Distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE).
