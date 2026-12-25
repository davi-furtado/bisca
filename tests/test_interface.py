import pytest

import interface
from carta import Carta
from naipe import Naipe
from partida import Jogador, Partida, ResultadoRodada
from valor import Valor

AS_PAUS = Carta(Naipe.PAUS, Valor.AS)


def partida_vazia():
    return Partida(
        carta_trunfo=Carta(Naipe.COPAS, Valor.DOIS),
        baralho=[],
        maos={j: [] for j in Jogador},
        lider=Jogador.VOCE,
    )


@pytest.mark.parametrize(
    "ganhador, mensagem",
    [
        (Jogador.VOCE, "VOCÊ VENCEU"),
        (Jogador.COMPUTADOR, "O COMPUTADOR VENCEU"),
        (None, "EMPATADA"),
    ],
)
def test_placar_final_anuncia_o_resultado(capsys, ganhador, mensagem):
    partida = partida_vazia()
    if ganhador:
        partida.montes[ganhador].append(AS_PAUS)
    interface.exibir_placar_final(partida)
    assert mensagem in capsys.readouterr().out


@pytest.mark.parametrize(
    "vencedor, mensagem",
    [
        (Jogador.VOCE, "Você ganhou a rodada"),
        (Jogador.COMPUTADOR, "O computador ganhou a rodada"),
    ],
)
def test_resultado_da_rodada(capsys, vencedor, mensagem):
    interface.exibir_resultado_rodada(ResultadoRodada(vencedor, 11, {}))
    saida = capsys.readouterr().out
    assert mensagem in saida
    assert "+11 pts" in saida
    assert "Você comprou" not in saida


def test_mostra_apenas_a_compra_do_jogador(capsys):
    compras = {Jogador.VOCE: AS_PAUS, Jogador.COMPUTADOR: Carta(Naipe.OUROS, Valor.REI)}
    interface.exibir_resultado_rodada(ResultadoRodada(Jogador.VOCE, 0, compras))
    saida = capsys.readouterr().out
    assert "Você comprou: A♣ PAUS" in saida
    assert "OUROS" not in saida


def test_painel_de_debug_com_monte_vazio(capsys):
    interface.exibir_painel_debug(partida_vazia())
    saida = capsys.readouterr().out
    assert "Monte vazio" in saida
    assert "Ás bloqueado" in saida
