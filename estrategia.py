from carta import Carta
from naipe import Naipe
from regras import pode_jogar_carta

# Quanto vale, em pontos, guardar um trunfo para depois. Com 3, um trunfo sem
# pontos é gasto antes de um Rei, 7 ou Ás, mas depois de uma Dama.
VALOR_DE_GUARDAR_TRUNFO = 3

# Pontos mínimos na mesa para que valha a pena gastar um trunfo.
PONTOS_PARA_CORTAR = 2


def _carta_menos_valiosa(cartas: list[Carta], trunfo: Naipe) -> Carta:
    """Retorna a carta que menos faz falta, pesando pontos, trunfo e força."""

    def custo(carta: Carta) -> tuple[int, int]:
        bonus = VALOR_DE_GUARDAR_TRUNFO if carta.naipe == trunfo else 0
        return carta.valor.pts() + bonus, carta.valor.forca()

    return min(cartas, key=custo)


def escolher_carta_computador(
    mao: list[Carta],
    trunfo: Naipe,
    sete_trunfo_jogado: bool,
    carta_oponente: Carta | None = None,
) -> tuple[Carta, str]:
    """Escolhe a carta do computador e retorna também o motivo da decisão."""
    validas = [c for c in mao if pode_jogar_carta(c, mao, trunfo, sete_trunfo_jogado)]
    menos_valiosa = _carta_menos_valiosa(validas, trunfo)

    if carta_oponente is None:
        return menos_valiosa, "Iniciando rodada: jogou a carta menos valiosa."

    vencedoras = [
        c
        for c in validas
        if c.ganha_de(carta_oponente, trunfo, self_jogou_primeiro=False)
    ]
    vencedoras_do_naipe = [c for c in vencedoras if c.naipe != trunfo]
    if vencedoras_do_naipe:
        escolhida = max(vencedoras_do_naipe, key=lambda c: c.valor)
        return escolhida, "Seguiu o naipe com a maior carta para ganhar pontos."

    if vencedoras and carta_oponente.valor.pts() >= PONTOS_PARA_CORTAR:
        escolhida = min(vencedoras, key=lambda c: c.valor)
        return escolhida, "Ganhou os pontos da mesa com o menor trunfo suficiente."

    if menos_valiosa in vencedoras:
        return menos_valiosa, "Usou um trunfo para não entregar carta mais valiosa."

    return menos_valiosa, "Não valia a pena vencer: descartou a carta menos valiosa."
