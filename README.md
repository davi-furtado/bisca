# Bisca

Uma versão de linha de comando do jogo de cartas **Bisca**, feita em Python. Jogue contra o computador, acompanhe a pontuação e, se quiser, veja as cartas e as decisões do adversário no modo de depuração.

## Requisitos

- Python 3.11 ou superior
- `uv` (ou `pip`)

> [!TIP]
> Para instalar o `uv`, execute:
>
> ```bash
> pip install uv
> ```

## Instalação

No terminal, na pasta do projeto, instale as dependências:

```bash
uv sync
```

## Como jogar

Inicie o jogo com:

```bash
uv run main.py
```

No início, escolha se deseja ativar o modo de depuração e consultar as regras. Em cada rodada, selecione uma carta quando for sua vez; o computador joga automaticamente. Pressione Ctrl+C para sair a qualquer momento.

## Criar executável com PyInstaller

Com as dependências instaladas por `uv sync`, gere um executável de arquivo único:

```bash
uv run pyinstaller --clean --onefile --name bisca main.py
```

O executável será criado na pasta `dist`. No Windows, inicie o jogo com:

```powershell
.\dist\bisca.exe
```

O PyInstaller gera um executável para o sistema operacional em que o comando é executado; crie o pacote separadamente em cada sistema de destino.

## Regras

- O baralho tem 40 cartas: quatro naipes com dez valores cada.
- Cada jogador começa com três cartas. Após cada rodada, os jogadores compram cartas enquanto houver cartas no monte.
- Antes de começar, escolha **Corta** (vira uma carta em posição aleatória do baralho) ou **Bate** (vira a última carta do baralho).
- O naipe da carta virada define o **trunfo**, que vence cartas dos outros naipes. Ela pode ser qualquer carta, menos 7 ou Ás, e é a última a ser comprada. Se quem bateu encontrar um 7 ou Ás, vale a carta seguinte, a partir do fundo.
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

Execute os testes com:

```bash
uv run pytest
```

| Arquivo | Responsabilidade |
| --- | --- |
| `main.py` | Conduz o jogo, ligando a partida à interface |
| `interface.py` | Menus e mensagens no terminal |
| `partida.py` | Estado da partida: distribuição, rodadas, compras e pontuação |
| `estrategia.py` | Decisões do computador |
| `regras.py` | Trava do Ás de trunfo |
| `carta.py`, `naipe.py`, `valor.py` | Cartas, naipes e valores |
