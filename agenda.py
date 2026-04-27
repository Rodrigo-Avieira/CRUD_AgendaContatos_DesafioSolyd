AGENDA = {}

def save_agenda():
    try:
        with open("db_agenda.csv", "w") as file:
            for nome, telefone in AGENDA.items():
                file.write(f"{nome}, {telefone}\n")
    except Exception as e:
        print(f"Erro ao salvar a agenda: {e}")

def create_contact():
    #Fazer inserir contatos
    nome = input("Digite o nome do contato: ")
    telefone= input("Digite o telefone do contato: ")
    AGENDA[nome] = telefone
    save_agenda()
    print("Contato criado com sucesso.")
    
def list_contacts():
    #listar contatos
    if not AGENDA:
        print("Agenda vazia.")
    else:
        for nome, telefone in AGENDA.items():
            print(f"Nome: {nome}, Telefone: {telefone} ")

def search_contact():
    nome = input("Digite o nome do contato para buscar: ")
    if nome in AGENDA:
        print(f"Nome: {nome}, Telefone: {AGENDA[nome]}")
    else:
        print("Contato não encontrado.")

def update_contact():
    #Atualizar contato
    nome = input("Digite o nome do contato para atualizar: ")
    if nome in AGENDA:
        telefone = input("Digite o novo telefone do contato: ")
        AGENDA[nome] = telefone
        save_agenda()
        print("Contato atualizado")
    else:
        print("Contato não encontrado.")

def delete_contact():
    #Deletar contato
    nome = input("Digite o nome do contato para deletar: ")
    if nome in AGENDA:
        del AGENDA[nome]
        save_agenda()
        print("Contato deletado")
    else:
        print("Contato não encontrado.")

def export_contacts_csv():
    try:
        with open("agenda.csv", "w") as file:
            file.write("Nome,Telefone\n")
            for nome, telefone in AGENDA.items():
                file.write(f"{nome}, {telefone}\n")
        print("Contatos exportados para agenda.csv")
    except Exception as e:
        print(f"Erro ao exportar contatos: {e}")

def import_contacts_csv():
    arquivo = input("Digite o nome do arquivo CSV para importar: ")
    try:
        with open(arquivo, "r") as file:
            next(file)
            for line in file:
                nome, telefone = line.strip().split(",")
                AGENDA[nome] = telefone
        print("Contatos importados com sucesso")
    except Exception as e:
        print(f"Erro ao importar contatos: {e}")

def load_agenda():
    try:
        with open("db_agenda.csv", "r") as file:
            for line in file:
                nome, telefone = line.strip().split(",")
                AGENDA[nome] = telefone
    except FileNotFoundError:
        print("Arquivo de agenda não encontrado. Iniciando com agenda vazia.")
    except Exception as e:
        print(f"Erro ao carregar a agenda: {e}")

load_agenda()


def menu():
    while True:
        print("\nMenu:")
        print("1. Criar contato")
        print("2. Listar contatos")
        print("3. Buscar contato")
        print("4. Atualizar contato")
        print("5. Deletar contato")
        print("6. Exportar contatos CSV")
        print("7. Importar contatos CSV")
        print("0. Sair")

        choice = input("Escolha uma opção: ")

        if choice == '1':
            create_contact()
        elif choice == '2':
            list_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            update_contact()
        elif choice == '5':
            delete_contact()
        elif choice == '6':
            export_contacts_csv()
        elif choice == '7':
            import_contacts_csv()
        elif choice == '0':
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()