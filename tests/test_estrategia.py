from carta import Carta
from estrategia import escolher_carta_computador
from naipe import Naipe
from valor import Valor

TRUNFO = Naipe.COPAS


def paus(valor):
    return Carta(Naipe.PAUS, valor)


def ouros(valor):
    return Carta(Naipe.OUROS, valor)


def copas(valor):
    return Carta(Naipe.COPAS, valor)


def escolher(mao, oponente=None, sete_jogado=True):
    return escolher_carta_computador(mao, TRUNFO, sete_jogado, oponente)[0]


def test_abre_com_trunfo_baixo_em_vez_de_expor_o_as():
    assert escolher([paus(Valor.AS), copas(Valor.DOIS)]) == copas(Valor.DOIS)


def test_abre_com_carta_sem_pontos_preservando_trunfo():
    mao = [copas(Valor.DOIS), paus(Valor.SEIS), ouros(Valor.AS)]
    assert escolher(mao) == paus(Valor.SEIS)


def test_nao_descarta_as_sobre_trunfo_imbativel():
    mao = [paus(Valor.AS), copas(Valor.DOIS)]
    assert escolher(mao, copas(Valor.SETE)) == copas(Valor.DOIS)


def test_vence_com_o_naipe_sem_gastar_trunfo():
    mao = [paus(Valor.SETE), copas(Valor.AS), copas(Valor.DOIS)]
    # Repetido porque a estratégia antiga sorteava entre naipe e trunfo.
    for _ in range(50):
        assert escolher(mao, paus(Valor.REI)) == paus(Valor.SETE)


def test_corta_carta_com_pontos_usando_o_menor_trunfo():
    mao = [copas(Valor.REI), copas(Valor.TRES), ouros(Valor.DOIS)]
    assert escolher(mao, paus(Valor.AS)) == copas(Valor.TRES)


def test_nao_gasta_trunfo_em_carta_sem_pontos():
    mao = [copas(Valor.TRES), ouros(Valor.DOIS)]
    assert escolher(mao, paus(Valor.QUATRO)) == ouros(Valor.DOIS)


def test_corta_carta_sem_pontos_para_nao_entregar_as():
    mao = [ouros(Valor.AS), copas(Valor.TRES)]
    carta, motivo = escolher_carta_computador(mao, TRUNFO, True, paus(Valor.QUATRO))
    assert carta == copas(Valor.TRES)
    assert "descart" not in motivo.lower()


def test_nao_joga_as_de_trunfo_bloqueado():
    mao = [copas(Valor.AS), ouros(Valor.REI)]
    assert escolher(mao, paus(Valor.SETE), sete_jogado=False) == ouros(Valor.REI)


def test_captura_sete_de_trunfo_com_o_as():
    mao = [copas(Valor.AS), ouros(Valor.DOIS)]
    assert escolher(mao, copas(Valor.SETE)) == copas(Valor.AS)
