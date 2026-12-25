import random

import pytest

from carta import Carta
from estrategia import escolher_carta_computador
from naipe import Naipe
from partida import Jogador, Partida, virar_trunfo
from valor import Valor

VOCE, PC = Jogador.VOCE, Jogador.COMPUTADOR


def montar(mao_voce, mao_pc, baralho=(), primeiro=VOCE):
    """Cria uma partida de trunfo Copas em uma situação específica."""
    return Partida(
        carta_trunfo=Carta(Naipe.COPAS, Valor.DOIS),
        baralho=list(baralho),
        maos={VOCE: list(mao_voce), PC: list(mao_pc)},
        lider=primeiro,
    )


def test_distribuicao_inicial():
    partida = Partida.nova(bateu=False)
    cartas = partida.maos[VOCE] + partida.maos[PC] + partida.baralho
    assert len(partida.maos[VOCE]) == len(partida.maos[PC]) == 3
    assert len(set(cartas)) == 40
    # A carta virada fica no fundo do monte: é a última a ser comprada.
    assert partida.baralho[0] == partida.carta_trunfo


def test_bater_vira_a_ultima_carta_do_baralho():
    ultima, meio, topo = (
        Carta(Naipe.PAUS, v) for v in (Valor.REI, Valor.DOIS, Valor.TRES)
    )
    baralho = [ultima, meio, topo]
    assert virar_trunfo(baralho, bateu=True) == ultima
    assert baralho == [ultima, meio, topo]


def test_bater_pula_sete_e_as_no_fundo_do_baralho():
    sete, as_, dama, topo = (
        Carta(Naipe.OUROS, v) for v in (Valor.SETE, Valor.AS, Valor.DAMA, Valor.TRES)
    )
    baralho = [sete, as_, dama, topo]
    assert virar_trunfo(baralho, bateu=True) == dama
    assert baralho == [dama, sete, as_, topo]


@pytest.mark.parametrize("bateu", [False, True])
def test_carta_virada_pode_ser_qualquer_uma_menos_sete_e_as(bateu):
    random.seed(0)
    viradas = {Partida.nova(bateu).carta_trunfo for _ in range(2000)}
    permitidos = set(Valor) - {Valor.SETE, Valor.AS}
    assert viradas == {Carta(n, v) for n in Naipe for v in permitidos}


def test_as_de_trunfo_so_e_liberado_apos_o_sete():
    as_trunfo = Carta(Naipe.COPAS, Valor.AS)
    sete = Carta(Naipe.COPAS, Valor.SETE)
    dois = Carta(Naipe.PAUS, Valor.DOIS)
    partida = montar([as_trunfo, dois], [sete, dois], primeiro=PC)

    assert partida.cartas_validas(VOCE) == [dois]
    partida.jogar(PC, sete)
    assert partida.cartas_validas(VOCE) == [as_trunfo, dois]


def test_as_de_trunfo_e_liberado_se_for_a_ultima_carta():
    as_trunfo = Carta(Naipe.COPAS, Valor.AS)
    partida = montar([as_trunfo], [Carta(Naipe.PAUS, Valor.DOIS)])
    assert partida.cartas_validas(VOCE) == [as_trunfo]


def test_recusa_carta_bloqueada_sem_alterar_a_mao():
    as_trunfo = Carta(Naipe.COPAS, Valor.AS)
    mao = [as_trunfo, Carta(Naipe.PAUS, Valor.DOIS)]
    partida = montar(mao, mao)
    with pytest.raises(ValueError):
        partida.jogar(VOCE, as_trunfo)
    assert partida.maos[VOCE] == mao


def test_recusa_jogada_fora_da_vez():
    carta = Carta(Naipe.PAUS, Valor.DOIS)
    partida = montar([carta], [carta])
    with pytest.raises(ValueError):
        partida.jogar(PC, carta)


def test_vencedor_da_rodada_pontua_compra_primeiro_e_lidera():
    dois, rei = Carta(Naipe.PAUS, Valor.DOIS), Carta(Naipe.PAUS, Valor.REI)
    fundo, topo = Carta(Naipe.COPAS, Valor.DOIS), Carta(Naipe.OUROS, Valor.SEIS)
    partida = montar([dois], [rei], baralho=[fundo, topo])
    partida.jogar(VOCE, dois)
    partida.jogar(PC, rei)
    resultado = partida.concluir_rodada()

    assert (resultado.vencedor, resultado.pontos) == (PC, 4)
    assert resultado.compras == {PC: topo, VOCE: fundo}
    assert partida.maos == {PC: [topo], VOCE: [fundo]}
    assert partida.pontos(PC) == 4 and partida.pontos(VOCE) == 0
    assert partida.lider == PC and partida.rodada == 2


def test_nao_conclui_rodada_incompleta():
    carta = Carta(Naipe.PAUS, Valor.DOIS)
    partida = montar([carta], [carta])
    partida.jogar(VOCE, carta)
    with pytest.raises(ValueError):
        partida.concluir_rodada()


@pytest.mark.parametrize(
    "voce, pc, esperado",
    [(Valor.AS, Valor.REI, VOCE), (Valor.REI, Valor.AS, PC), (None, None, None)],
)
def test_vencedor_da_partida(voce, pc, esperado):
    partida = montar([], [])
    if voce:
        partida.montes[VOCE].append(Carta(Naipe.PAUS, voce))
        partida.montes[PC].append(Carta(Naipe.PAUS, pc))
    assert partida.vencedor() == esperado


def test_partidas_completas_tem_20_rodadas_e_120_pontos():
    random.seed(0)
    for _ in range(200):
        partida = Partida.nova(bateu=False)
        while not partida.terminou:
            for jogador in partida.ordem():
                oponente = partida.mesa.get(jogador.oponente)
                carta, _ = escolher_carta_computador(
                    partida.maos[jogador],
                    partida.trunfo,
                    partida.sete_trunfo_jogado,
                    oponente,
                )
                partida.jogar(jogador, carta)
            partida.concluir_rodada()
        assert partida.rodada == 21
        assert partida.pontos(VOCE) + partida.pontos(PC) == 120


@pytest.mark.parametrize("bateu", [False, True])
def test_distribuicao_nao_favorece_nenhum_jogador(bateu):
    # A forma de escolher a carta virada não pode deixar as cartas com pontos
    # no topo do monte, que vai para quem recebe a mão primeiro.
    random.seed(0)
    partidas = 5000
    media = {
        jogador: sum(
            c.valor.pts()
            for partida in (Partida.nova(bateu) for _ in range(partidas))
            for c in partida.maos[jogador]
        )
        / partidas
        for jogador in Jogador
    }
    assert media[VOCE] == pytest.approx(media[PC], abs=0.5)
