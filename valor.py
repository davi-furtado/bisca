from functools import total_ordering
from enum import StrEnum


@total_ordering
class Valor(StrEnum):
    AS = "A"
    DOIS = "2"
    TRES = "3"
    QUATRO = "4"
    CINCO = "5"
    SEIS = "6"
    SETE = "7"
    DAMA = "Q"
    VALETE = "J"
    REI = "K"

    def _ordem(self) -> list["Valor"]:
        return [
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

    def __gt__(self, other: object) -> bool:
        if not isinstance(other, Valor):
            return NotImplemented
        ordem = self._ordem()
        return ordem.index(self) > ordem.index(other)

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Valor):
            return NotImplemented
        ordem = self._ordem()
        return ordem.index(self) < ordem.index(other)

    def pts(self) -> int:
        pts_por_valor = {
            Valor.AS: 11,
            Valor.DOIS: 0,
            Valor.TRES: 0,
            Valor.QUATRO: 0,
            Valor.CINCO: 0,
            Valor.SEIS: 0,
            Valor.SETE: 10,
            Valor.DAMA: 2,
            Valor.VALETE: 3,
            Valor.REI: 4,
        }
        return pts_por_valor[self]
