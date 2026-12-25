import sys

import interface
from estrategia import escolher_carta_computador
from partida import Jogador, Partida


def jogar_rodada(partida: Partida, modo_debug: bool) -> None:
    interface.exibir_rodada(partida)
    if modo_debug:
        interface.exibir_painel_debug(partida)

    for jogador in partida.ordem():
        motivo = ""
        if jogador is Jogador.VOCE:
            carta = interface.escolher_carta_jogador(partida)
        else:
            carta, motivo = escolher_carta_computador(
                partida.maos[jogador],
                partida.trunfo,
                partida.sete_trunfo_jogado,
                partida.mesa.get(jogador.oponente),
            )
        partida.jogar(jogador, carta)
        interface.exibir_jogada(jogador, carta)
        if modo_debug and motivo:
            interface.exibir_motivo_debug(motivo)

    interface.exibir_resultado_rodada(partida.concluir_rodada())


def jogar() -> None:
    interface.exibir_boas_vindas()
    modo_debug = interface.perguntar_modo_debug()
    if interface.perguntar_ver_regras():
        interface.exibir_regras()

    partida = Partida.nova(bateu=interface.perguntar_bateu())
    interface.exibir_inicio(partida)
    while not partida.terminou:
        jogar_rodada(partida, modo_debug)
    interface.exibir_placar_final(partida)


def main() -> int:
    """Executa o jogo e retorna o código de saída do processo."""
    try:
        jogar()
    except (KeyboardInterrupt, EOFError):
        interface.exibir_cancelamento()
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
