from dataclasses import dataclass
from typing import Self

from naipe import Naipe
from valor import Valor


@dataclass(frozen=True)
class Carta:
    naipe: Naipe
    valor: Valor

    def __str__(self) -> str:
        return f"{self.valor}{self.naipe.simbolo()} ({self.naipe})"

    def rich_str(self) -> str:
        """Retorna a carta formatada com cores e símbolos do Rich."""
        pts = f" [dim](+{self.valor.pts()} pts)[/dim]" if self.valor.pts() else ""
        return f"[{self.naipe.cor()}]{self.valor}{self.naipe.simbolo()} {self.naipe}[/{self.naipe.cor()}]{pts}"

    def ganha_de(
        self,
        other: Self,
        trunfo: Naipe,
        self_jogou_primeiro: bool = True,
    ) -> bool:
        """Verifica se esta carta vence a outra considerando o trunfo e a ordem de jogada."""
        if self.naipe == trunfo and other.naipe != trunfo:
            return True
        if self.naipe != trunfo and other.naipe == trunfo:
            return False
        if self.naipe == other.naipe:
            return self.valor > other.valor
        return self_jogou_primeiro
