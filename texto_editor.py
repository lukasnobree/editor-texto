# Testes simples para conferir se o editor funciona
# Como rodar:  python test_editor.py
# Se aparecer "Todos os testes passaram!", ta td certo

from editor_texto import Editor


def test_inserir_e_desfazer():
    editor = Editor()
    editor.insert_text("Olá")
    editor.insert_text(" mundo")
    assert editor.document.text == "Olá mundo"

    editor.undo()
    assert editor.document.text == "Olá"
    editor.undo()
    assert editor.document.text == ""


def test_apagar_e_desfazer():
    editor = Editor()
    editor.insert_text("Olá mundo")
    editor.delete_text(0, 4)  # apaga "Olá "
    assert editor.document.text == "mundo"

    editor.undo()  # o texto apagado volta
    assert editor.document.text == "Olá mundo"


def test_refazer():
    editor = Editor()
    editor.insert_text("Olá")
    editor.undo()
    assert editor.document.text == ""

    editor.redo()
    assert editor.document.text == "Olá"


def test_acao_nova_limpa_o_refazer():
    editor = Editor()
    editor.insert_text("A")
    editor.undo()
    editor.insert_text("B")  # ação nova
    assert len(editor.history.redo_stack) == 0


def test_inserir_no_meio():
    editor = Editor()
    editor.insert_text("Ol mundo")
    editor.insert_text("á", 2)  
    assert editor.document.text == "Olá mundo"


def test_posicoes_invalidas_nao_mudam_o_texto():
    editor = Editor()
    editor.insert_text("abc")
    editor.insert_text("X", 99)
    editor.delete_text(50, 2)
    assert editor.document.text == "abc"


def test_desfazer_sem_historico():
    editor = Editor()
    editor.undo()  
    editor.redo() 
    assert editor.document.text == ""


test_inserir_e_desfazer()
test_apagar_e_desfazer()
test_refazer()
test_acao_nova_limpa_o_refazer()
test_inserir_no_meio()
test_posicoes_invalidas_nao_mudam_o_texto()
test_desfazer_sem_historico()
print("Todos os testes passaram!")
