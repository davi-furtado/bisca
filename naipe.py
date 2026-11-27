from enum import StrEnum


class Naipe(StrEnum):
    ESPADAS = "ESPADAS"
    PAUS = "PAUS"
    OUROS = "OUROS"
    COPAS = "COPAS"

    def simbolo(self) -> str:
        simbolos = {
            Naipe.ESPADAS: "♠",
            Naipe.PAUS: "♣",
            Naipe.OUROS: "♦",
            Naipe.COPAS: "♥",
        }
        return simbolos[self]

    def cor(self) -> str:
        if self in (Naipe.OUROS, Naipe.COPAS):
            return "bold red"
        return "bold cyan"
