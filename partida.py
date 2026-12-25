"""Estado e andamento de uma partida, sem nenhuma entrada ou saída na tela."""

from dataclasses import dataclass, field
from enum import Enum, auto
from random import choice, shuffle
from typing import Self

from carta import Carta
from naipe import Naipe
from regras import pode_jogar_carta
from valor import Valor

CARTAS_NA_MAO = 3


class Jogador(Enum):
    VOCE = auto()
    COMPUTADOR = auto()

    @property
    def oponente(self) -> "Jogador":
        return Jogador.COMPUTADOR if self is Jogador.VOCE else Jogador.VOCE


@dataclass(frozen=True)
class ResultadoRodada:
    vencedor: Jogador
    pontos: int
    compras: dict[Jogador, Carta]


def _montes_vazios() -> dict[Jogador, list[Carta]]:
    return {jogador: [] for jogador in Jogador}


def virar_trunfo(baralho: list[Carta], bateu: bool) -> Carta:
    """Vira a carta do trunfo e a coloca no fundo do baralho.

    A carta virada nunca é 7 nem Ás. Quem bate vira a última carta do baralho (ou
    a permitida mais próxima do fundo); quem corta vira uma em posição aleatória.
    """
    # Ao cortar, é preciso sortear entre todas as permitidas: procurar a partir
    # do topo daria mais 7 e Ás a quem recebe a primeira mão.
    permitidas = [c for c in baralho if c.valor not in (Valor.SETE, Valor.AS)]
    carta = permitidas[0] if bateu else choice(permitidas)
    baralho.remove(carta)
    baralho.insert(0, carta)
    return carta


@dataclass
class Partida:
    carta_trunfo: Carta
    baralho: list[Carta]  # O topo do monte é o fim da lista.
    maos: dict[Jogador, list[Carta]]
    lider: Jogador
    montes: dict[Jogador, list[Carta]] = field(default_factory=_montes_vazios)
    mesa: dict[Jogador, Carta] = field(default_factory=dict)
    sete_trunfo_jogado: bool = False
    rodada: int = 1

    @classmethod
    def nova(cls, bateu: bool) -> Self:
        """Embaralha, vira o trunfo, distribui as mãos e sorteia quem começa."""
        baralho = [Carta(naipe, valor) for naipe in Naipe for valor in Valor]
        shuffle(baralho)

        carta_trunfo = virar_trunfo(baralho, bateu)
        maos = {j: [baralho.pop() for _ in range(CARTAS_NA_MAO)] for j in Jogador}
        return cls(carta_trunfo, baralho, maos, lider=choice(list(Jogador)))

    @property
    def trunfo(self) -> Naipe:
        return self.carta_trunfo.naipe

    @property
    def terminou(self) -> bool:
        return not self.mesa and not any(self.maos.values())

    def ordem(self) -> tuple[Jogador, Jogador]:
        """Ordem de jogada da rodada atual."""
        return self.lider, self.lider.oponente

    def cartas_validas(self, jogador: Jogador) -> list[Carta]:
        mao = self.maos[jogador]
        return [
            c
            for c in mao
            if pode_jogar_carta(c, mao, self.trunfo, self.sete_trunfo_jogado)
        ]

    def jogar(self, jogador: Jogador, carta: Carta) -> None:
        """Coloca na mesa uma carta da mão do jogador."""
        if len(self.mesa) == 2 or jogador != self.ordem()[len(self.mesa)]:
            raise ValueError(f"Não é a vez de {jogador.name}")
        if carta not in self.cartas_validas(jogador):
            raise ValueError(f"{jogador.name} não pode jogar {carta}")

        self.maos[jogador].remove(carta)
        self.mesa[jogador] = carta
        if carta == Carta(self.trunfo, Valor.SETE):
            self.sete_trunfo_jogado = True

    def concluir_rodada(self) -> ResultadoRodada:
        """Apura o vencedor, recolhe a mesa e compra as novas cartas."""
        if len(self.mesa) != 2:
            raise ValueError("A rodada ainda não terminou")

        primeiro, segundo = self.ordem()
        vencedor = (
            primeiro
            if self.mesa[primeiro].ganha_de(self.mesa[segundo], self.trunfo)
            else segundo
        )
        pontos = sum(c.valor.pts() for c in self.mesa.values())
        self.montes[vencedor].extend(self.mesa.values())
        self.mesa.clear()
        self.lider = vencedor
        self.rodada += 1

        compras: dict[Jogador, Carta] = {}
        for jogador in self.ordem():
            if self.baralho:
                compras[jogador] = self.baralho.pop()
                self.maos[jogador].append(compras[jogador])
        return ResultadoRodada(vencedor, pontos, compras)

    def pontos(self, jogador: Jogador) -> int:
        return sum(c.valor.pts() for c in self.montes[jogador])

    def vencedor(self) -> Jogador | None:
        """Retorna quem tem mais pontos, ou None em caso de empate."""
        voce, computador = self.pontos(Jogador.VOCE), self.pontos(Jogador.COMPUTADOR)
        if voce == computador:
            return None
        return Jogador.VOCE if voce > computador else Jogador.COMPUTADOR
