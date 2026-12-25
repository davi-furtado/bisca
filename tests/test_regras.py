import pytest

from carta import Carta
from naipe import Naipe
from regras import pode_jogar_carta
from valor import Valor

AS_TRUNFO = Carta(Naipe.COPAS, Valor.AS)
OUTRA = Carta(Naipe.PAUS, Valor.DOIS)


@pytest.mark.parametrize(
    "carta, mao, sete_jogado, permitida",
    [
        (AS_TRUNFO, [AS_TRUNFO, OUTRA], False, False),
        (AS_TRUNFO, [AS_TRUNFO, OUTRA], True, True),
        (AS_TRUNFO, [AS_TRUNFO], False, True),
        (OUTRA, [AS_TRUNFO, OUTRA], False, True),
        # O Ás de outro naipe nunca é bloqueado.
        (Carta(Naipe.PAUS, Valor.AS), [AS_TRUNFO, OUTRA], False, True),
    ],
)
def test_trava_do_as_de_trunfo(carta, mao, sete_jogado, permitida):
    assert pode_jogar_carta(carta, mao, Naipe.COPAS, sete_jogado) is permitida
