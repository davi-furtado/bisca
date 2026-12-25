"""Exercita o programa inteiro, enviando teclas reais aos menus."""

import builtins

import pytest
from prompt_toolkit.application import create_app_session
from prompt_toolkit.input import create_pipe_input
from prompt_toolkit.output import DummyOutput

ENTER, BAIXO, CTRL_C = "\r", "\x1b[B", "\x03"


@pytest.fixture
def executar(monkeypatch, capsys):
    monkeypatch.setattr(builtins, "input", lambda *_: "")

    def _executar(teclas):
        from main import main

        with create_pipe_input() as entrada:
            entrada.send_text(teclas)
            # Fim da entrada: uma pergunta a mais faz o teste falhar, sem travar.
            entrada.close()
            with create_app_session(input=entrada, output=DummyOutput()):
                codigo = main()
        return codigo, capsys.readouterr().out

    return _executar


def test_joga_uma_partida_ate_o_fim(executar):
    codigo, saida = executar(ENTER * 22)
    assert codigo == 0
    assert "RODADA 20" in saida
    assert "FIM DE JOGO" in saida
    assert "MODO DE DEPURAÇÃO" not in saida
    assert "Regras da Bisca" not in saida


def test_opcoes_do_menu_sao_respeitadas(executar):
    codigo, saida = executar((BAIXO + ENTER) * 2 + ENTER * 20)
    assert codigo == 0
    assert "MODO DE DEPURAÇÃO" in saida
    assert "Regras da Bisca" in saida


def test_nao_pergunta_bate_ou_corta(executar, monkeypatch):
    import interface

    perguntas = []
    original = interface.select

    def registrar(pergunta, **kwargs):
        perguntas.append(pergunta)
        return original(pergunta, **kwargs)

    monkeypatch.setattr(interface, "select", registrar)
    executar(ENTER * 22)
    assert not any("Corta" in p for p in perguntas)


@pytest.mark.parametrize("respostas_antes", [0, 1, 2])
def test_ctrl_c_encerra_em_qualquer_pergunta(executar, respostas_antes):
    codigo, saida = executar(ENTER * respostas_antes + CTRL_C)
    assert codigo == 130
    assert "Partida cancelada" in saida
    assert "FIM DE JOGO" not in saida


def test_ctrl_c_na_pausa_inicial_encerra(executar, monkeypatch):
    def cancelar(*_):
        raise KeyboardInterrupt

    monkeypatch.setattr(builtins, "input", cancelar)
    codigo, saida = executar(ENTER * 2)
    assert codigo == 130
    assert "Partida cancelada" in saida


def test_fim_da_entrada_encerra_sem_travar(executar):
    codigo, saida = executar("")
    assert codigo == 130
    assert "Partida cancelada" in saida
