repertorio = []

def add_musica():
    # Remove espaços extras e padroniza para minúsculo
    musica_e = int(input("Digite o nome da música que deseja adicionar: ").strip().lower())
    if musica_e:
        repertorio.append(musica_e)
        print(f"'{musica_e}' foi adicionada com sucesso!")

def buscar_musica():
    # Removido o int(), pois a busca é por texto (string)
    busca = int(input("Qual música você deseja buscar?: ").strip().lower())
    if busca in repertorio:
        print(f"Sim! '{busca}' está no seu repertório.")
    else:
        print(f"Não encontramos '{busca}' no repertório.")

def exibir_r():
    if not repertorio:
        print("\nO repertório ainda está vazio.")
    else:
        print("\nLista atual do repertório:")
        for i, musica in enumerate(repertorio, 1):
            print(f"{i}. {musica.title()}") # .title() deixa a primeira letra maiúscula

def salvar_repertorio():
    if not repertorio:
        print("O repertório está vazio. Nada para salvar.")
        return 
    try:
        with open("repertorio.txt", "w", encoding="utf-8") as arquivo:
            for musica in repertorio:
                arquivo.write(f"{musica}\n")
        print("\nArquivo 'repertorio.txt' gerado com sucesso!")
    except Exception as e:
        print(f"Erro ao salvar o arquivo: {e}")

def menu():
    while True: # Adicionado um loop para o menu não fechar após uma única ação
        print("""
            O que Deseja?
            
            1 | Adicionar música
            2 | Buscar música
            3 | Exibir repertório atual
            4 | Salvar e Sair
            """)
        
        try:
            escolha = int(input("Escolha: "))
            
            if escolha == 1:
                add_musica()
            elif escolha == 2:
                buscar_musica()
            elif escolha == 3:
                exibir_r()
            elif escolha == 4:
                salvar_repertorio()
                break # Sai do loop e encerra o programa
            else:
                print("Erro! Escolha uma opção válida entre 1 e 4.")
        except ValueError:
            print("Por favor, digite apenas números.")

# Inicia o programa
menu()