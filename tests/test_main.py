"""Exercita o programa inteiro, enviando teclas reais aos menus."""

import builtins

import pytest
from prompt_toolkit.application import create_app_session
from prompt_toolkit.input import create_pipe_input
from prompt_toolkit.output import DummyOutput

from partida import Partida

ENTER, BAIXO, CTRL_C = "\r", "\x1b[B", "\x03"


@pytest.fixture
def executar(monkeypatch, capsys):
    monkeypatch.setattr(builtins, "input", lambda *_: "")

    def _executar(teclas):
        from main import main

        with create_pipe_input() as entrada:
            entrada.send_text(teclas)
            with create_app_session(input=entrada, output=DummyOutput()):
                codigo = main()
        return codigo, capsys.readouterr().out

    return _executar


def test_joga_uma_partida_ate_o_fim(executar):
    codigo, saida = executar(ENTER * 23)
    assert codigo == 0
    assert "RODADA 20" in saida
    assert "FIM DE JOGO" in saida
    assert "MODO DE DEPURAÇÃO" not in saida
    assert "Regras da Bisca" not in saida


def test_opcoes_do_menu_sao_respeitadas(executar, monkeypatch):
    escolhas = []
    nova = Partida.nova
    monkeypatch.setattr(
        Partida, "nova", lambda bateu: escolhas.append(bateu) or nova(bateu)
    )
    codigo, saida = executar((BAIXO + ENTER) * 3 + ENTER * 20)
    assert codigo == 0
    assert "MODO DE DEPURAÇÃO" in saida
    assert "Regras da Bisca" in saida
    assert escolhas == [True]


@pytest.mark.parametrize("respostas_antes", [0, 1, 2, 3])
def test_ctrl_c_encerra_em_qualquer_pergunta(executar, respostas_antes):
    codigo, saida = executar(ENTER * respostas_antes + CTRL_C)
    assert codigo == 130
    assert "Partida cancelada" in saida
    assert "FIM DE JOGO" not in saida


def test_ctrl_c_na_pausa_inicial_encerra(executar, monkeypatch):
    def cancelar(*_):
        raise KeyboardInterrupt

    monkeypatch.setattr(builtins, "input", cancelar)
    codigo, saida = executar(ENTER * 3)
    assert codigo == 130
    assert "Partida cancelada" in saida
