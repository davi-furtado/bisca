from enum import StrEnum
from functools import total_ordering
from random import choice, randint, shuffle
from typing import Any, Self

from questionary import Choice, select
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


class Naipe(StrEnum):
    ESPADAS = "ESPADAS"
    PAUS = "PAUS"
    OUROS = "OUROS"
    COPAS = "COPAS"

    def simbolo(self) -> str:
        simbolos = {
            Naipe.ESPADAS: "♠",
            Naipe.PAUS: "♣",
            Naipe.OUROS: "♦",
            Naipe.COPAS: "♥",
        }
        return simbolos[self]

    def cor(self) -> str:
        if self in (Naipe.OUROS, Naipe.COPAS):
            return "bold red"
        return "bold cyan"


@total_ordering
class Valor(StrEnum):
    AS = "A"
    DOIS = "2"
    TRES = "3"
    QUATRO = "4"
    CINCO = "5"
    SEIS = "6"
    SETE = "7"
    DAMA = "Q"
    VALETE = "J"
    REI = "K"

    def _ordem(self) -> list["Valor"]:
        return [
            Valor.DOIS,
            Valor.TRES,
            Valor.QUATRO,
            Valor.CINCO,
            Valor.SEIS,
            Valor.DAMA,
            Valor.VALETE,
            Valor.REI,
            Valor.SETE,
            Valor.AS,
        ]

    def __gt__(self, other: object) -> bool:
        if not isinstance(other, Valor):
            return NotImplemented
        ordem = self._ordem()
        return ordem.index(self) > ordem.index(other)

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Valor):
            return NotImplemented
        ordem = self._ordem()
        return ordem.index(self) < ordem.index(other)

    def pts(self) -> int:
        pts_por_valor = {
            Valor.AS: 11,
            Valor.DOIS: 0,
            Valor.TRES: 0,
            Valor.QUATRO: 0,
            Valor.CINCO: 0,
            Valor.SEIS: 0,
            Valor.SETE: 10,
            Valor.DAMA: 2,
            Valor.VALETE: 3,
            Valor.REI: 4,
        }
        return pts_por_valor[self]


class Carta:
    def __init__(self, naipe: Naipe, valor: Valor):
        self.naipe = naipe
        self.valor = valor

    def __str__(self) -> str:
        return f"{self.valor}{self.naipe.simbolo()} ({self.naipe})"

    def rich_str(self) -> str:
        """Retorna a carta formatada com cores e símbolos do Rich."""
        pts = f" [dim](+{self.valor.pts()} pts)[/dim]" if self.valor.pts() else ""
        return f"[{self.naipe.cor()}]{self.valor}{self.naipe.simbolo()} {self.naipe}[/{self.naipe.cor()}]{pts}"

    def __repr__(self) -> str:
        return f"Carta({self.naipe!r}, {self.valor!r})"

    def __eq__(self, other: Any) -> bool:
        if not isinstance(other, Carta):
            return NotImplemented
        return self.naipe == other.naipe and self.valor == other.valor

    def ganha_de(
        self, other: Self, trunfo: Naipe, self_jogou_primeiro: bool = True
    ) -> bool:
        """Verifica se esta carta vence a outra considerando o trunfo e a ordem de jogada."""
        if self.naipe == trunfo and other.naipe != trunfo:
            return True
        if self.naipe != trunfo and other.naipe == trunfo:
            return False
        if self.naipe == other.naipe:
            return self.valor > other.valor
        return self_jogou_primeiro


def pode_jogar_carta(
    carta: Carta, mao: list[Carta], trunfo: Naipe, sete_trunfo_jogado: bool
) -> bool:
    """Verifica se a carta pode ser jogada respeitando a trava do Ás de trunfo."""
    eh_as_trunfo = carta.naipe == trunfo and carta.valor == Valor.AS
    if eh_as_trunfo and not sete_trunfo_jogado:
        return len(mao) == 1
    return True


def escolher_carta_jogador(
    mao: list[Carta], trunfo: Naipe, sete_trunfo_jogado: bool
) -> Carta:
    """Exibe a mão atual do jogador e solicita a escolha de uma carta válida."""
    console.print("[bold green]Suas cartas na mão:[/bold green]")
    for c in mao:
        console.print(f"  • {c.rich_str()}")
    console.print()

    opcoes = []
    for carta in mao:
        permitida = pode_jogar_carta(carta, mao, trunfo, sete_trunfo_jogado)
        if permitida:
            opcoes.append(Choice(title=str(carta), value=carta))
        else:
            opcoes.append(
                Choice(
                    title=str(carta),
                    value=carta,
                    disabled="Bloqueada até o 7 de trunfo sair",
                )
            )

    return select("Escolha uma carta para jogar:", choices=opcoes).ask()


def _menor_carta(cartas: list[Carta], trunfo: Naipe) -> Carta:
    """Retorna a carta mais fraca, evitando gastar trunfo se possível."""
    nao_trunfos = [c for c in cartas if c.naipe != trunfo]
    if nao_trunfos:
        return min(nao_trunfos, key=lambda c: c.valor)
    return min(cartas, key=lambda c: c.valor)


def escolher_carta_computador(
    mao: list[Carta],
    trunfo: Naipe,
    sete_trunfo_jogado: bool,
    carta_oponente: Carta | None = None,
) -> tuple[Carta, str]:
    """Escolhe a carta do computador com base na estratégia e retorna o motivo da decisão."""
    cartas_validas = [
        c for c in mao if pode_jogar_carta(c, mao, trunfo, sete_trunfo_jogado)
    ]

    if carta_oponente is None:
        escolhida = _menor_carta(cartas_validas, trunfo)
        return (
            escolhida,
            "Iniciando rodada: jogou a carta mais baixa (evitando trunfo).",
        )

    trunfos = [c for c in cartas_validas if c.naipe == trunfo]

    if carta_oponente.naipe == trunfo:
        trunfos_maiores = [c for c in trunfos if c.valor > carta_oponente.valor]
        if trunfos_maiores:
            escolhida = max(trunfos_maiores, key=lambda c: c.valor)
            return escolhida, "Oponente jogou trunfo: cobriu com o maior trunfo."
        escolhida = _menor_carta(cartas_validas, trunfo)
        return escolhida, "Oponente jogou trunfo alto: descartou a carta mais fraca."

    mesmo_naipe_maiores = [
        c
        for c in cartas_validas
        if c.naipe == carta_oponente.naipe and c.valor > carta_oponente.valor
    ]

    if mesmo_naipe_maiores and trunfos:
        melhor_naipe = max(mesmo_naipe_maiores, key=lambda c: c.valor)
        maior_trunfo = max(trunfos, key=lambda c: c.valor)
        escolhida = choice([melhor_naipe, maior_trunfo])
        tipo = "maior do naipe" if escolhida == melhor_naipe else "maior trunfo"
        return escolhida, f"Tinha naipe maior e trunfo: sorteou 50/50 ({tipo})."

    if mesmo_naipe_maiores:
        escolhida = max(mesmo_naipe_maiores, key=lambda c: c.valor)
        return escolhida, "Seguiu o naipe com a maior carta para ganhar pontos."

    if trunfos:
        menor_trunfo = min(trunfos, key=lambda c: c.valor)
        if carta_oponente.valor.pts() > 0 or menor_trunfo.valor.pts() == 0:
            return menor_trunfo, "Cortou o naipe do oponente com o menor trunfo."

    escolhida = _menor_carta(cartas_validas, trunfo)
    return escolhida, "Sem jogada vencedora vantajosa: descartou a carta mais fraca."


def exibir_painel_debug(
    cartas_pc: list[Carta],
    baralho: list[Carta],
    sete_jogado: bool,
    pts_jogador: int,
    pts_pc: int,
    ultima_decisao: str = "",
):
    """Exibe informações internas do estado do jogo para depuração."""
    mao_pc_str = ", ".join(c.rich_str() for c in cartas_pc)
    proxima_carta = baralho[-1].rich_str() if baralho else "[dim]Monte vazio[/dim]"
    status_sete = (
        "[green]Sim[/green]" if sete_jogado else "[red]Não (Ás bloqueado)[/red]"
    )

    conteudo = (
        f"[bold]Mão do PC:[/bold] {mao_pc_str}\n"
        f"[bold]Topo do Monte:[/bold] {proxima_carta}\n"
        f"[bold]7 de Trunfo já saiu?[/bold] {status_sete}\n"
        f"[bold]Placar Atual:[/bold] Você [green]{pts_jogador}[/green] x [magenta]{pts_pc}[/magenta] PC"
    )
    if ultima_decisao:
        conteudo += f"\n[bold]Raciocínio do PC:[/bold] [italic yellow]{ultima_decisao}[/italic yellow]"

    console.print(
        Panel(
            conteudo,
            title="[bold yellow]🛠️ MODO DE DEPURAÇÃO[/bold yellow]",
            border_style="yellow",
            expand=False,
        )
    )


console.clear()
console.print(
    Panel.fit(
        "[bold gold1]🃏 BEM-VINDO AO JOGO DE BISCA 🃏[/bold gold1]",
        border_style="gold1",
    )
)

modo_debug = select(
    "Ativar Modo de Depuração (ver cartas e lógica do PC)?",
    choices=[
        {"name": "Não (Jogo normal)", "value": False},
        {"name": "Sim (Modo Debug)", "value": True},
    ],
).ask()

explicacao = select(
    "Deseja ver as regras da Bisca?",
    choices=[
        {"name": "Não", "value": False},
        {"name": "Sim", "value": True},
    ],
).ask()

if explicacao:
    console.print(
        Panel(
            "• [bold]Objetivo:[/bold] Fazer mais de [bold green]60 pontos[/bold green] (total de 120 pontos no baralho).\n"
            "• [bold]Valores:[/bold] Ás (11), 7 (10), Rei (4), Valete (3), Dama (2). Outras valem 0.\n"
            "• [bold]Trunfo:[/bold] O naipe do Trunfo vence qualquer carta de outro naipe.\n"
            "• [bold]Trava do Ás:[/bold] O Ás de trunfo não pode ser jogado antes do 7 de trunfo!",
            title="[bold cyan]📜 Regras da Bisca[/bold cyan]",
            border_style="cyan",
        )
    )

baralho = [Carta(naipe, valor) for naipe in Naipe for valor in Valor]
shuffle(baralho)

trunfo: Naipe | None = None
carta_trunfo: Carta | None = None

for i in range(len(baralho) - 1, -1, -1):
    if not baralho[i].valor.pts():
        carta_trunfo = baralho.pop(i)
        trunfo = carta_trunfo.naipe
        baralho.insert(0, carta_trunfo)
        break

assert trunfo is not None and carta_trunfo is not None

console.print(
    Panel(
        f"Carta virada: {carta_trunfo.rich_str()}\n"
        f"O trunfo da partida é: [{trunfo.cor()}]{trunfo.simbolo()} {trunfo}[/{trunfo.cor()}]",
        title="[bold magenta]✨ Trunfo Sorteado[/bold magenta]",
        border_style="magenta",
        expand=False,
    )
)

cartas_jogador = [baralho.pop() for _ in range(3)]
cartas_computador = [baralho.pop() for _ in range(3)]

idx_player1 = randint(0, 1)
players = ["você", "computador"]
player1 = players[idx_player1]
player2 = players[1 - idx_player1]

console.print(f"\n🎲 Sorteio: [bold]{player1.capitalize()}[/bold] começa jogando!")
console.input("[dim]Pressione Enter para iniciar a partida...[/dim]")

monte_jogador: list[Carta] = []
monte_computador: list[Carta] = []
sete_trunfo_jogado = False
rodada = 1

while cartas_jogador and cartas_computador:
    console.rule(
        f"[bold cyan]RODADA {rodada}[/bold cyan] | "
        f"Trunfo: [{trunfo.cor()}]{trunfo.simbolo()} {trunfo}[/{trunfo.cor()}] | "
        f"Monte: [bold]{len(baralho)}[/bold] cartas"
    )

    pts_j = sum(c.valor.pts() for c in monte_jogador)
    pts_pc = sum(c.valor.pts() for c in monte_computador)

    if modo_debug:
        exibir_painel_debug(
            cartas_computador, baralho, sete_trunfo_jogado, pts_j, pts_pc
        )

    if player1 == "você":
        carta_jogador = escolher_carta_jogador(
            cartas_jogador, trunfo, sete_trunfo_jogado
        )
        cartas_jogador.remove(carta_jogador)
        console.print(f"👤 Você jogou: {carta_jogador.rich_str()}")

        if carta_jogador.naipe == trunfo and carta_jogador.valor == Valor.SETE:
            sete_trunfo_jogado = True

        carta_computador, motivo_pc = escolher_carta_computador(
            cartas_computador,
            trunfo,
            sete_trunfo_jogado,
            carta_oponente=carta_jogador,
        )
        cartas_computador.remove(carta_computador)
        console.print(f"🤖 O computador jogou: {carta_computador.rich_str()}")
        if modo_debug:
            console.print(f"   [dim yellow]↳ Debug PC: {motivo_pc}[/dim yellow]")

        if carta_computador.naipe == trunfo and carta_computador.valor == Valor.SETE:
            sete_trunfo_jogado = True

    else:
        carta_computador, motivo_pc = escolher_carta_computador(
            cartas_computador, trunfo, sete_trunfo_jogado
        )
        cartas_computador.remove(carta_computador)
        console.print(f"🤖 O computador jogou: {carta_computador.rich_str()}")
        if modo_debug:
            console.print(f"   [dim yellow]↳ Debug PC: {motivo_pc}[/dim yellow]\n")
        else:
            console.print()

        if carta_computador.naipe == trunfo and carta_computador.valor == Valor.SETE:
            sete_trunfo_jogado = True

        carta_jogador = escolher_carta_jogador(
            cartas_jogador, trunfo, sete_trunfo_jogado
        )
        cartas_jogador.remove(carta_jogador)
        console.print(f"👤 Você jogou: {carta_jogador.rich_str()}")

        if carta_jogador.naipe == trunfo and carta_jogador.valor == Valor.SETE:
            sete_trunfo_jogado = True

    pontos_mesa = carta_jogador.valor.pts() + carta_computador.valor.pts()
    jogador_venceu = carta_jogador.ganha_de(
        carta_computador, trunfo, self_jogou_primeiro=(player1 == "você")
    )

    console.print()
    if jogador_venceu:
        console.print(
            Panel.fit(
                f"[bold green]✔ Você ganhou a rodada![/bold green] (+{pontos_mesa} pts)",
                border_style="green",
            )
        )
        monte_jogador.extend([carta_jogador, carta_computador])
        player1, player2 = "você", "computador"
    else:
        console.print(
            Panel.fit(
                f"[bold red]✘ O computador ganhou a rodada![/bold red] (+{pontos_mesa} pts)",
                border_style="red",
            )
        )
        monte_computador.extend([carta_jogador, carta_computador])
        player1, player2 = "computador", "você"

    if baralho:
        if player1 == "você":
            nova_j = baralho.pop()
            cartas_jogador.append(nova_j)
            console.print(f"[dim]Você comprou:[/dim] {nova_j.rich_str()}")
            if baralho:
                cartas_computador.append(baralho.pop())
        else:
            cartas_computador.append(baralho.pop())
            if baralho:
                nova_j = baralho.pop()
                cartas_jogador.append(nova_j)
                console.print(f"[dim]Você comprou:[/dim] {nova_j.rich_str()}")

    console.print()
    rodada += 1

pontos_jogador = sum(c.valor.pts() for c in monte_jogador)
pontos_computador = sum(c.valor.pts() for c in monte_computador)

console.rule("[bold gold1]🏆 FIM DE JOGO 🏆[/bold gold1]")

tabela = Table(
    title="Placar Final da Partida", show_header=True, header_style="bold magenta"
)
tabela.add_column("Jogador", style="bold", justify="left")
tabela.add_column("Cartas Ganhas", justify="center")
tabela.add_column("Pontuação", justify="right")

tabela.add_row(
    "👤 Você", str(len(monte_jogador)), f"[bold green]{pontos_jogador} pts[/bold green]"
)
tabela.add_row(
    "🤖 Computador",
    str(len(monte_computador)),
    f"[bold cyan]{pontos_computador} pts[/bold cyan]",
)

console.print(tabela)
console.print()

if pontos_jogador > pontos_computador:
    console.print(
        Panel.fit(
            "[bold green]🎉 PARABÉNS! VOCÊ VENCEU A PARTIDA! 🎉[/bold green]",
            border_style="green",
        )
    )
elif pontos_computador > pontos_jogador:
    console.print(
        Panel.fit(
            "[bold red]💀 O COMPUTADOR VENCEU A PARTIDA! 💀[/bold red]",
            border_style="red",
        )
    )
else:
    console.print(
        Panel.fit(
            "[bold yellow]🤝 A PARTIDA TERMINOU EMPATADA! 🤝[/bold yellow]",
            border_style="yellow",
        )
    )
