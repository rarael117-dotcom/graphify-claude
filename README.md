# graphify-claude

Gerenciador de tarefas de linha de comando em Python, sem dependências externas.
Serve de projeto de exemplo para visualizar o código como grafo no Graphify.

## Como usar

```bash
python -m tarefas add "Estudar para a prova" --prioridade alta --prazo 2026-12-10 --etiqueta escola
python -m tarefas listar
python -m tarefas feito 1
python -m tarefas resumo
```

As tarefas ficam em `tarefas.json` (mude com `--arquivo`).

## Estrutura

| Módulo | O que faz |
| --- | --- |
| `tarefas/modelos.py` | `Tarefa` e `Prioridade` |
| `tarefas/armazenamento.py` | Lê e grava o JSON |
| `tarefas/gerenciador.py` | Adicionar, concluir, remover, filtrar e ordenar |
| `tarefas/relatorio.py` | Formata tarefas e o resumo |
| `tarefas/cli.py` | Comandos do terminal |

Fluxo das dependências: `cli` → `gerenciador` → `armazenamento` → `modelos`, e `relatorio` usa `gerenciador` e `modelos`.

## Testes

```bash
pip install pytest
pytest
```
