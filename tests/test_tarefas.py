from datetime import date

import pytest

from tarefas.armazenamento import Armazenamento
from tarefas.cli import main
from tarefas.gerenciador import GerenciadorDeTarefas
from tarefas.modelos import Prioridade, Tarefa
from tarefas.relatorio import formatar_tarefa, resumo

HOJE = date(2026, 12, 2)


@pytest.fixture
def gerenciador(tmp_path):
    return GerenciadorDeTarefas(Armazenamento(tmp_path / "t.json"))


def test_prioridade_de_texto():
    assert Prioridade.de_texto("Alta") is Prioridade.ALTA
    assert Prioridade.de_texto("média") is Prioridade.MEDIA
    with pytest.raises(ValueError):
        Prioridade.de_texto("urgente")


def test_tarefa_ida_e_volta_dict():
    t = Tarefa(1, "Estudar", Prioridade.ALTA, date(2026, 12, 10), etiquetas=["escola"])
    assert Tarefa.de_dict(t.para_dict()) == t


def test_adicionar_salva_e_recarrega(gerenciador, tmp_path):
    gerenciador.adicionar("Comprar pão")
    recarregado = GerenciadorDeTarefas(Armazenamento(tmp_path / "t.json"))
    assert [t.titulo for t in recarregado.tarefas] == ["Comprar pão"]


def test_titulo_vazio_e_recusado(gerenciador):
    with pytest.raises(ValueError):
        gerenciador.adicionar("   ")


def test_ordem_por_prioridade_e_prazo(gerenciador):
    gerenciador.adicionar("baixa", Prioridade.BAIXA)
    gerenciador.adicionar("alta sem prazo", Prioridade.ALTA)
    gerenciador.adicionar("alta com prazo", Prioridade.ALTA, date(2026, 12, 5))
    assert [t.titulo for t in gerenciador.pendentes()] == ["alta com prazo", "alta sem prazo", "baixa"]


def test_concluir_remover_e_atrasadas(gerenciador):
    a = gerenciador.adicionar("vencida", prazo=date(2026, 11, 30))
    b = gerenciador.adicionar("outra")
    assert gerenciador.atrasadas(HOJE) == [a]
    gerenciador.concluir(a.id)
    assert gerenciador.atrasadas(HOJE) == []
    gerenciador.remover(b.id)
    assert gerenciador.tarefas == [a]
    with pytest.raises(KeyError):
        gerenciador.concluir(99)


def test_relatorio(gerenciador):
    t = gerenciador.adicionar("Prova", Prioridade.ALTA, date(2026, 12, 1), ["escola"])
    assert formatar_tarefa(t, HOJE) == "[ ] #1 ! Prova (prazo 01/12/2026) ATRASADA #escola"
    assert resumo(gerenciador, HOJE) == "0/1 concluídas (0%), 1 atrasada(s)"


def test_cli(tmp_path, capsys):
    arquivo = str(tmp_path / "cli.json")
    main(["--arquivo", arquivo, "add", "Ler livro", "--prioridade", "alta", "--etiqueta", "lazer"], HOJE)
    main(["--arquivo", arquivo, "feito", "1"], HOJE)
    main(["--arquivo", arquivo, "resumo"], HOJE)
    saida = capsys.readouterr().out
    assert "Adicionada: [ ] #1 ! Ler livro #lazer" in saida
    assert "1/1 concluídas (100%), 0 atrasada(s)" in saida
