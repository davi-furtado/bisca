from itertools import combinations

import pytest

from carta import Carta
from naipe import Naipe
from valor import Valor

FORCA_CRESCENTE = [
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


@pytest.mark.parametrize("menor, maior", list(combinations(FORCA_CRESCENTE, 2)))
def test_todos_os_operadores_seguem_a_forca_da_bisca(menor, maior):
    assert menor < maior and menor <= maior
    assert maior > menor and maior >= menor
    assert not (menor > maior or menor >= maior)
    assert not (maior < menor or maior <= menor)


def test_valor_e_menor_ou_igual_a_si_mesmo():
    assert Valor.REI <= Valor.REI
    assert Valor.REI >= Valor.REI


def test_baralho_soma_120_pontos():
    assert sum(v.pts() for v in Valor) * len(Naipe) == 120


def test_cartas_iguais_contam_uma_vez_em_conjunto():
    assert len({Carta(Naipe.PAUS, Valor.AS), Carta(Naipe.PAUS, Valor.AS)}) == 1


@pytest.mark.parametrize(
    "carta, outra, primeiro, vence",
    [
        # Trunfo baixo vence Ás de outro naipe, mesmo jogando depois.
        ((Naipe.COPAS, Valor.DOIS), (Naipe.PAUS, Valor.AS), False, True),
        ((Naipe.PAUS, Valor.AS), (Naipe.COPAS, Valor.DOIS), True, False),
        # Mesmo naipe: vence a força.
        ((Naipe.PAUS, Valor.SETE), (Naipe.PAUS, Valor.REI), False, True),
        # Naipes diferentes sem trunfo: vence quem começou.
        ((Naipe.PAUS, Valor.DOIS), (Naipe.OUROS, Valor.AS), True, True),
        ((Naipe.OUROS, Valor.AS), (Naipe.PAUS, Valor.DOIS), False, False),
    ],
)
def test_ganha_de(carta, outra, primeiro, vence):
    assert Carta(*carta).ganha_de(Carta(*outra), Naipe.COPAS, primeiro) is vence


@pytest.mark.parametrize(
    "valor, pontos",
    list(zip(FORCA_CRESCENTE, [0, 0, 0, 0, 0, 2, 3, 4, 10, 11], strict=True)),
)
def test_pontos_de_cada_valor(valor, pontos):
    assert valor.pts() == pontos


@pytest.mark.parametrize(
    "comparar",
    [
        Valor.__lt__,
        Valor.__le__,
        Valor.__gt__,
        Valor.__ge__,
    ],
)
def test_comparacao_com_outro_tipo_nao_e_suportada(comparar):
    assert comparar(Valor.AS, "A") is NotImplemented


def test_texto_da_carta():
    assert str(Carta(Naipe.PAUS, Valor.AS)) == "A♣ (PAUS)"


def test_texto_colorido_so_mostra_pontos_quando_ha():
    assert Carta(Naipe.PAUS, Valor.AS).rich_str() == (
        "[bold cyan]A♣ PAUS[/bold cyan] [dim](+11 pts)[/dim]"
    )
    assert Carta(Naipe.COPAS, Valor.DOIS).rich_str() == (
        "[bold red]2♥ COPAS[/bold red]"
    )
