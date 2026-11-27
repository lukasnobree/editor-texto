
# Editor de texto com undo e redo.

# Como rodar:  python editor_texto.py



# guarda o texto e sabe inserir e apagar.

class Document:
    def __init__(self):
        self.text = "" 

    def insert(self, position, new_text):

        self.text = self.text[:position] + new_text + self.text[position:]

    def delete(self, position, length):
        deleted = self.text[position:position + length]
        self.text = self.text[:position] + self.text[position + length:]
        return deleted


# meio q molde dos comandos 

class Command:
    def execute(self):
        raise NotImplementedError("Cada comando deve criar o seu execute()")

    def undo(self):
        raise NotImplementedError("Cada comando deve criar o seu undo()")



# transforma ação em classe

class InsertCommand(Command):
    def __init__(self, document, position, text):
        self.document = document
        self.position = position
        self.text = text

    def execute(self):
        self.document.insert(self.position, self.text)

    def undo(self):
        self.document.delete(self.position, len(self.text))


class DeleteCommand(Command):
    def __init__(self, document, position, length):
        self.document = document
        self.position = position
        self.length = length
        self.deleted_text = ""  

    def execute(self):
        self.deleted_text = self.document.delete(self.position, self.length)

    def undo(self):
        self.document.insert(self.position, self.deleted_text)



# guarda os comandos
# undo
# redo

class History:
    def __init__(self):
        self.undo_stack = []
        self.redo_stack = []

    def add(self, command):
        self.undo_stack.append(command)
        self.redo_stack.clear()

    def take_for_undo(self):
        if len(self.undo_stack) == 0:
            return None
        command = self.undo_stack.pop()   
        self.redo_stack.append(command)   
        return command

    def take_for_redo(self):
        if len(self.redo_stack) == 0:
            return None
        command = self.redo_stack.pop()   
        self.undo_stack.append(command)   
        return command


# porta de entrada

class Editor:
    def __init__(self):
        self.document = Document()
        self.history = History()

    def insert_text(self, text, position=None):
        if position is None:
            position = len(self.document.text)  
        if position < 0 or position > len(self.document.text):
            print("Posição inválida!")
            return
        command = InsertCommand(self.document, position, text)
        command.execute()
        self.history.add(command)

    def delete_text(self, position, length):
        tamanho_texto = len(self.document.text)
        if position < 0 or length <= 0 or position + length > tamanho_texto:
            print("Posição ou tamanho inválido!")
            return
        command = DeleteCommand(self.document, position, length)
        command.execute()
        self.history.add(command)

    def undo(self):
        command = self.history.take_for_undo()
        if command is None:
            print("Não há nada para desfazer.")
            return
        command.undo()

    def redo(self):
        command = self.history.take_for_redo()
        if command is None:
            print("Não há nada para refazer.")
            return
        command.execute()

    def show(self):
        print("-" * 40)
        print('Texto atual: "' + self.document.text + '"')
        print("Ações para desfazer:", len(self.history.undo_stack))
        print("Ações para refazer: ", len(self.history.redo_stack))
        print("-" * 40)


# menu no console.

def read_number(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Digite um número inteiro.")


def main():
    editor = Editor()

    while True:
        print()
        print("=== EDITOR DE TEXTO ===")
        print("1 - Escrever no final do texto")
        print("2 - Escrever em uma posição")
        print("3 - Apagar texto")
        print("4 - Desfazer (Undo)")
        print("5 - Refazer (Redo)")
        print("6 - Mostrar texto")
        print("0 - Sair")
        option = input("Escolha: ")

        if option == "1":
            text = input("Texto: ")
            editor.insert_text(text)
        elif option == "2":
            position = read_number("Posição (0 = começo): ")
            text = input("Texto: ")
            editor.insert_text(text, position)
        elif option == "3":
            position = read_number("Posição inicial: ")
            length = read_number("Quantos caracteres apagar: ")
            editor.delete_text(position, length)
        elif option == "4":
            editor.undo()
        elif option == "5":
            editor.redo()
        elif option == "6":
            pass 
        elif option == "0":
            print("Até mais!")
            break
        else:
            print("Opção inválida.")

        editor.show()


# só roda o menu se este arquivo for executado diretamente
if __name__ == "__main__":
    main()
