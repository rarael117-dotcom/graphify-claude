"""Interface de linha de comando: python -m tarefas <comando> ..."""

import argparse
from datetime import date

from tarefas.armazenamento import Armazenamento
from tarefas.gerenciador import GerenciadorDeTarefas
from tarefas.modelos import Prioridade
from tarefas.relatorio import formatar_tarefa, resumo


def criar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="tarefas", description="Gerenciador de tarefas simples")
    parser.add_argument("--arquivo", default="tarefas.json", help="arquivo JSON onde as tarefas ficam")
    sub = parser.add_subparsers(dest="comando", required=True)

    add = sub.add_parser("add", help="adiciona uma tarefa")
    add.add_argument("titulo")
    add.add_argument("--prioridade", default="media", type=Prioridade.de_texto)
    add.add_argument("--prazo", type=date.fromisoformat, help="AAAA-MM-DD")
    add.add_argument("--etiqueta", action="append", default=[])

    feito = sub.add_parser("feito", help="marca uma tarefa como concluída")
    feito.add_argument("id", type=int)

    rm = sub.add_parser("rm", help="remove uma tarefa")
    rm.add_argument("id", type=int)

    listar = sub.add_parser("listar", help="lista as tarefas pendentes")
    listar.add_argument("--etiqueta")

    sub.add_parser("resumo", help="mostra o progresso geral")
    return parser


def main(argv: list[str] | None = None, hoje: date | None = None) -> int:
    args = criar_parser().parse_args(argv)
    hoje = hoje or date.today()
    gerenciador = GerenciadorDeTarefas(Armazenamento(args.arquivo))

    if args.comando == "add":
        tarefa = gerenciador.adicionar(args.titulo, args.prioridade, args.prazo, args.etiqueta)
        print(f"Adicionada: {formatar_tarefa(tarefa, hoje)}")
    elif args.comando == "feito":
        print(f"Concluída: {formatar_tarefa(gerenciador.concluir(args.id), hoje)}")
    elif args.comando == "rm":
        gerenciador.remover(args.id)
        print(f"Removida: #{args.id}")
    elif args.comando == "listar":
        tarefas = gerenciador.por_etiqueta(args.etiqueta) if args.etiqueta else gerenciador.pendentes()
        for tarefa in tarefas:
            print(formatar_tarefa(tarefa, hoje))
        if not tarefas:
            print("Nenhuma tarefa.")
    elif args.comando == "resumo":
        print(resumo(gerenciador, hoje))
    return 0
