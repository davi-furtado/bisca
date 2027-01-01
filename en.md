<div align="center">

# Bisca

_The card game Bisca in the terminal, against the computer._

<img src="docs/icons/python.svg" width="48" height="48" alt="Python" title="Python" />
<img src="docs/icons/pytest.svg" width="48" height="48" alt="pytest" title="pytest" />

[![License MIT](docs/icons/license-mit.svg)](LICENSE)

[🇧🇷 Português](README.md) | 🇺🇸 English

</div>

## About

A command-line version of **Bisca**, a trick-taking card game, written in Python. Play against the computer, follow the score and, if you like, see the opponent's cards and decisions in debug mode. The game itself is in Portuguese.

![A game of Bisca in the terminal, with the trump suit, the cards in hand and the prompt to play](docs/capa.webp)

## Features

- Game against the computer, with score.
- Bisca rules explained inside the game.
- Debug mode, which shows the computer's cards and the reason behind each of its plays.
- Can be packaged as a single executable, so players do not need Python.

## Installation

### Requirements

- Python 3.11 or later
- `uv` (or `pip`)

> [!TIP]
> To install `uv`, run:
>
> ```bash
> pip install uv
> ```

### Steps

```bash
git clone https://github.com/davi-furtado/bisca.git
cd bisca
uv sync
```

### With Docker

Instead of the steps above, with [Docker](https://docs.docker.com/get-started/get-docker/) installed, run this in the project folder:

```bash
docker build -t bisca .
docker run --rm -it bisca
```

The `-it` flag is needed because the game is played with the keyboard.

## Usage

Start the game with:

```bash
uv run main.py
```

At the beginning, choose whether to turn on debug mode and read the rules. In each round, pick a card when it is your turn; the computer plays automatically. Press Ctrl+C to quit at any time.

## Rules

- The deck has 40 cards: four suits with ten values each.
- Each player starts with three cards. After each round, players draw cards while there are cards left in the stock.
- The suit of the face-up card is the **trump** suit, which beats the other suits. It is drawn at the start (if a 7 or an ace comes up, another card is drawn) and is the last card to be taken.
- Within the same suit, the stronger card wins. If the suits are different and neither is trump, whoever started the round wins.
- The trump ace can only be played after the trump 7 has come out, unless it is the last card in hand. It can be played in the same round as the 7, capturing it.
- The goal is to score more than 60 points. The values are:

| Card | Points |
| --- | ---: |
| Ace | 11 |
| 7 | 10 |
| King | 4 |
| Jack | 3 |
| Queen | 2 |
| Other cards | 0 |

Debug mode shows the computer's cards, the top of the stock, the partial score and an explanation of the play the computer chose.

## Development

### Tests

Run the tests with:

```bash
uv run pytest
```

### Structure

Generated with [PyleTree](https://github.com/davi-furtado/pyletree) (`pyletree -git -d -n -i "docs/icons/*"`); the comments were added by hand:

```text
bisca/
├── docs/
│   ├── icons/     # images of this README and their links
│   └── capa.webp
├── tests/         # automated tests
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
├── carta.py       # cards
├── Dockerfile     # Docker image
├── en.md
├── estrategia.py  # the computer's decisions
├── interface.py   # menus and messages in the terminal
├── LICENSE
├── main.py        # runs the game, linking the match to the interface
├── naipe.py       # suits
├── partida.py     # match state: dealing, rounds, draws and score
├── pyproject.toml
├── README.md      # this README in Portuguese
├── regras.py      # trump Ace lock
├── uv.lock
└── valor.py       # ranks
```

### Building an executable with PyInstaller

With the dependencies installed by `uv sync`, build a single-file executable:

```bash
uv run pyinstaller --clean --onefile --name bisca main.py
```

The executable is created in the `dist` folder. On Windows, start the game with:

```powershell
.\dist\bisca.exe
```

PyInstaller builds for the operating system it runs on, so build the package separately on each target system.

## Release history

There are no published releases yet. Every change is in the [commit history](https://github.com/davi-furtado/bisca/commits/main).

## Contributing

Found a bug or have an idea? Open an [issue](https://github.com/davi-furtado/bisca/issues). To send a change:

1. [Fork](https://github.com/davi-furtado/bisca/fork) the repository.
2. Create a branch: `git checkout -b my-change`.
3. Commit your change: `git commit -m "Describe the change"`.
4. Push the branch: `git push origin my-change`.
5. Open a pull request.

Before sending, run the tests with `uv run pytest`.

## Authors

- [Davi Reis Furtado](https://github.com/davi-furtado)

## License

Distributed under the MIT license. See the [LICENSE](LICENSE) file.
