"""Menus e mensagens do jogo no terminal.

As perguntas usam unsafe_ask() para que Ctrl+C gere KeyboardInterrupt; com ask()
o cancelamento viraria None e seria confundido com uma resposta.
"""

from questionary import Choice, select
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from carta import Carta
from partida import Jogador, Partida, ResultadoRodada

console = Console()


def _perguntar(pergunta: str, opcoes: list[Choice]):
    return select(pergunta, choices=opcoes, instruction="").unsafe_ask()


def exibir_boas_vindas() -> None:
    console.clear()
    console.print(
        Panel.fit(
            "[bold gold1]🃏 BEM-VINDO AO JOGO DE BISCA 🃏[/bold gold1]",
            border_style="gold1",
        )
    )


def perguntar_modo_debug() -> bool:
    return _perguntar(
        "Ativar Modo de Depuração (ver cartas e lógica do PC)?",
        [
            Choice("Não (Jogo normal)", value=False),
            Choice("Sim (Modo Debug)", value=True),
        ],
    )


def perguntar_ver_regras() -> bool:
    return _perguntar(
        "Deseja ver as regras da Bisca?",
        [Choice("Não", value=False), Choice("Sim", value=True)],
    )


def perguntar_bateu() -> bool:
    return _perguntar(
        "Bate ou Corta?",
        [
            Choice("Corta (vira uma carta do meio do baralho)", value=False),
            Choice("Bate (vira a última carta do baralho)", value=True),
        ],
    )


def exibir_regras() -> None:
    console.print(
        Panel(
            "• [bold]Objetivo:[/bold] Fazer mais de [bold green]60 pontos[/bold green] (total de 120 pontos no baralho).\n"
            "• [bold]Valores:[/bold] Ás (11), 7 (10), Rei (4), Valete (3), Dama (2). Outras valem 0.\n"
            "• [bold]Trunfo:[/bold] O naipe do Trunfo vence qualquer carta de outro naipe.\n"
            "• [bold]Trava do Ás:[/bold] O Ás de trunfo não pode ser jogado antes do 7 de trunfo, "
            "a não ser que seja sua última carta!",
            title="[bold cyan]📜 Regras da Bisca[/bold cyan]",
            border_style="cyan",
        )
    )


def _trunfo_str(partida: Partida) -> str:
    trunfo = partida.trunfo
    return f"[{trunfo.cor()}]{trunfo.simbolo()} {trunfo}[/{trunfo.cor()}]"


def exibir_inicio(partida: Partida) -> None:
    """Mostra o trunfo e quem começa, e espera o jogador confirmar."""
    console.print(
        Panel(
            f"Carta virada: {partida.carta_trunfo.rich_str()}\n"
            f"O trunfo da partida é: {_trunfo_str(partida)}",
            title="[bold magenta]✨ Trunfo Sorteado[/bold magenta]",
            border_style="magenta",
            expand=False,
        )
    )
    nome = "Você" if partida.lider is Jogador.VOCE else "Computador"
    console.print(f"\n🎲 Sorteio: [bold]{nome}[/bold] começa jogando!")
    console.input("[dim]Pressione Enter para iniciar a partida...[/dim]")


def exibir_rodada(partida: Partida) -> None:
    console.rule(
        f"[bold cyan]RODADA {partida.rodada}[/bold cyan] | "
        f"Trunfo: {_trunfo_str(partida)} | "
        f"Monte: [bold]{len(partida.baralho)}[/bold] cartas"
    )


def exibir_painel_debug(partida: Partida) -> None:
    """Exibe informações internas do estado do jogo para depuração."""
    mao_pc = ", ".join(c.rich_str() for c in partida.maos[Jogador.COMPUTADOR])
    topo = (
        partida.baralho[-1].rich_str() if partida.baralho else "[dim]Monte vazio[/dim]"
    )
    status_sete = (
        "[green]Sim[/green]"
        if partida.sete_trunfo_jogado
        else "[red]Não (Ás bloqueado)[/red]"
    )
    console.print(
        Panel(
            f"[bold]Mão do PC:[/bold] {mao_pc}\n"
            f"[bold]Topo do Monte:[/bold] {topo}\n"
            f"[bold]7 de Trunfo já saiu?[/bold] {status_sete}\n"
            f"[bold]Placar Atual:[/bold] Você [green]{partida.pontos(Jogador.VOCE)}[/green]"
            f" x [magenta]{partida.pontos(Jogador.COMPUTADOR)}[/magenta] PC",
            title="[bold yellow]🛠️ MODO DE DEPURAÇÃO[/bold yellow]",
            border_style="yellow",
            expand=False,
        )
    )


def escolher_carta_jogador(partida: Partida) -> Carta:
    """Exibe a mão atual do jogador e solicita a escolha de uma carta válida."""
    mao = partida.maos[Jogador.VOCE]
    validas = partida.cartas_validas(Jogador.VOCE)

    console.print("[bold green]Suas cartas na mão:[/bold green]")
    for carta in mao:
        console.print(f"  - {carta.rich_str()}")
    console.print()

    return _perguntar(
        "Escolha uma carta para jogar:",
        [
            Choice(
                str(carta),
                value=carta,
                disabled=(
                    None if carta in validas else "Bloqueada até o 7 de trunfo sair"
                ),
            )
            for carta in mao
        ],
    )


def exibir_jogada(jogador: Jogador, carta: Carta) -> None:
    if jogador is Jogador.VOCE:
        console.print(f"👤 Você jogou: {carta.rich_str()}")
    else:
        console.print(f"🤖 O computador jogou: {carta.rich_str()}")


def exibir_motivo_debug(motivo: str) -> None:
    console.print(f"   [dim yellow]↳ Debug PC: {motivo}[/dim yellow]")


def exibir_resultado_rodada(resultado: ResultadoRodada) -> None:
    if resultado.vencedor is Jogador.VOCE:
        texto, cor = "✔ Você ganhou a rodada!", "green"
    else:
        texto, cor = "✘ O computador ganhou a rodada!", "red"
    console.print()
    console.print(
        Panel.fit(
            f"[bold {cor}]{texto}[/bold {cor}] (+{resultado.pontos} pts)",
            border_style=cor,
        )
    )
    if Jogador.VOCE in resultado.compras:
        compra = resultado.compras[Jogador.VOCE]
        console.print(f"[dim]Você comprou:[/dim] {compra.rich_str()}")
    console.print()


def exibir_placar_final(partida: Partida) -> None:
    console.rule("[bold gold1]🏆 FIM DE JOGO 🏆[/bold gold1]")

    tabela = Table(
        title="Placar Final da Partida", show_header=True, header_style="bold magenta"
    )
    tabela.add_column("Jogador", style="bold", justify="left")
    tabela.add_column("Cartas Ganhas", justify="center")
    tabela.add_column("Pontuação", justify="right")
    for jogador, nome, cor in (
        (Jogador.VOCE, "👤 Você", "green"),
        (Jogador.COMPUTADOR, "🤖 Computador", "cyan"),
    ):
        tabela.add_row(
            nome,
            str(len(partida.montes[jogador])),
            f"[bold {cor}]{partida.pontos(jogador)} pts[/bold {cor}]",
        )
    console.print(tabela)
    console.print()

    mensagem, cor = {
        Jogador.VOCE: ("🎉 PARABÉNS! VOCÊ VENCEU A PARTIDA! 🎉", "green"),
        Jogador.COMPUTADOR: ("💀 O COMPUTADOR VENCEU A PARTIDA! 💀", "red"),
        None: ("🤝 A PARTIDA TERMINOU EMPATADA! 🤝", "yellow"),
    }[partida.vencedor()]
    console.print(Panel.fit(f"[bold {cor}]{mensagem}[/bold {cor}]", border_style=cor))


def exibir_cancelamento() -> None:
    console.print("\n[yellow]Partida cancelada. Até a próxima![/yellow]")
