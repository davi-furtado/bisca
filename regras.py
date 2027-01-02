from carta import Carta
from naipe import Naipe
from valor import Valor


def pode_jogar_carta(
    carta: Carta,
    mao: list[Carta],
    trunfo: Naipe,
    sete_trunfo_jogado: bool,
) -> bool:
    """
    Verifica se a carta pode ser jogada respeitando a trava do Ás de trunfo.

    O Ás é liberado quando o 7 de trunfo já saiu ou quando é a única carta da mão.
    """
    if carta == Carta(trunfo, Valor.AS) and not sete_trunfo_jogado:
        return len(mao) == 1
    return True
