# Editor de Texto com Desfazer/Refazer (Python)

Trabalho individual de **Modelagem UML e Padrões de Projeto** (Aulas 9 a 15).

Um editor de texto simples, feito para rodar no console, que permite escrever,
apagar, **desfazer (Undo)** e **refazer (Redo)** ações.

## Padrões de projeto usados

| Padrão | Categoria | Onde aparece |
|--------|-----------|--------------|
| **Command** | Comportamental | `Command`, `InsertCommand`, `DeleteCommand` (implementado em código) |
| **Facade** | Estrutural | Classe `Editor`, que esconde `Document`, `History` e os comandos |

## Como rodar

Precisa apenas do Python 3 instalado (nenhuma biblioteca extra).

```bash
python editor_texto.py     # abre o menu do editor
python test_editor.py      # roda os testes
```

## Arquivos

- `editor_texto.py`: o código do editor (classes e menu)
- `test_editor.py`: testes simples para conferir o funcionamento
