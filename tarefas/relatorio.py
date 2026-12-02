"""Formata tarefas e resumos para exibir no terminal."""

from datetime import date

from tarefas.gerenciador import GerenciadorDeTarefas
from tarefas.modelos import Tarefa

SIMBOLOS = {"BAIXA": "·", "MEDIA": "•", "ALTA": "!"}


def formatar_tarefa(tarefa: Tarefa, hoje: date) -> str:
    marca = "[x]" if tarefa.concluida else "[ ]"
    linha = f"{marca} #{tarefa.id} {SIMBOLOS[tarefa.prioridade.name]} {tarefa.titulo}"
    if tarefa.prazo:
        linha += f" (prazo {tarefa.prazo.strftime('%d/%m/%Y')})"
    if tarefa.atrasada(hoje):
        linha += " ATRASADA"
    if tarefa.etiquetas:
        linha += " " + " ".join(f"#{e}" for e in tarefa.etiquetas)
    return linha


def resumo(gerenciador: GerenciadorDeTarefas, hoje: date) -> str:
    total = len(gerenciador.tarefas)
    feitas = sum(1 for t in gerenciador.tarefas if t.concluida)
    atrasadas = len(gerenciador.atrasadas(hoje))
    progresso = round(100 * feitas / total) if total else 0
    return f"{feitas}/{total} concluídas ({progresso}%), {atrasadas} atrasada(s)"
