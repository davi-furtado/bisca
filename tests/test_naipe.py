import pytest

from naipe import Naipe


@pytest.mark.parametrize(
    "naipe, simbolo, cor",
    [
        (Naipe.ESPADAS, "♠", "bold cyan"),
        (Naipe.PAUS, "♣", "bold cyan"),
        (Naipe.OUROS, "♦", "bold red"),
        (Naipe.COPAS, "♥", "bold red"),
    ],
)
def test_simbolo_e_cor(naipe, simbolo, cor):
    assert naipe.simbolo() == simbolo
    assert naipe.cor() == cor
