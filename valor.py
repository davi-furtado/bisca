from enum import StrEnum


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

    # Os quatro operadores são explícitos porque StrEnum já os herda de str em
    # ordem alfabética, e functools.total_ordering não substitui os herdados.
    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Valor):
            return NotImplemented
        return self.forca() < other.forca()

    def __le__(self, other: object) -> bool:
        if not isinstance(other, Valor):
            return NotImplemented
        return self.forca() <= other.forca()

    def __gt__(self, other: object) -> bool:
        if not isinstance(other, Valor):
            return NotImplemented
        return self.forca() > other.forca()

    def __ge__(self, other: object) -> bool:
        if not isinstance(other, Valor):
            return NotImplemented
        return self.forca() >= other.forca()

    def forca(self) -> int:
        """Posição do valor na ordem da Bisca, da mais fraca à mais forte."""
        return _ORDEM.index(self)

    def pts(self) -> int:
        return _PONTOS.get(self, 0)


_ORDEM = (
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
)

_PONTOS = {
    Valor.AS: 11,
    Valor.SETE: 10,
    Valor.REI: 4,
    Valor.VALETE: 3,
    Valor.DAMA: 2,
}
