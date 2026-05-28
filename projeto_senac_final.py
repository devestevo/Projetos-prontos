from datetime import datetime

# Banco de dados temporário
usuarios_cadastrados = []
equipamentos_de_treino = ["halteres", "barras", "anilhas", "cinto", "munhequeira", "joelheiras"]
suplementos = ["whey protein", "creatina", "pre-treinos", "beta-alanina", "BCAA"]

def criar_conta():
    print("\n--- Registro de Conta ---")
    usuario = {
        "username": input("Digite seu nome de usuário: "),
        "email": input("Digite seu gmail: "),
        "senha": input("Crie uma senha forte: ")
    }
    return usuario

def registrar_login(usuario):
    data_hora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    with open('login_acessos.txt', 'a', encoding='utf-8') as f:
        f.write(f"LOGIN: {usuario['username']} ({usuario['email']}) em {data_hora}\n")

def coletar_dados_pessoais(conta):
    print("\n--- Informações de Perfil ---")
    try:
        nome = input("Digite seu nome completo: ")
        idade = int(input("Digite sua idade: "))
        peso = float(input("Digite seu peso: "))
        
        usuario_completo = {**conta, "nome_completo": nome, "idade": idade, "peso": peso}
        usuarios_cadastrados.append(usuario_completo)
        
        with open('usuario.txt', 'a', encoding='utf-8') as f:
            f.write(f"Usuário: {usuario_completo['username']} | Email: {usuario_completo['email']} | Peso: {usuario_completo['peso']}kg\n")
        
        print("\nCadastro realizado e salvo com sucesso!")
        return usuario_completo
    except ValueError:
        print("Erro: Digite apenas números para idade/peso. Cadastro cancelado.")
        return None

def loja_produtos():
    print("\n--- LOJA DE PRODUTOS ---")
    print("1 - Equipamentos de Treino")
    print("2 - Suplementos")
    opcao = input("Escolha a categoria: ")
    
    try:
        if opcao == "1":
            print("\nEquipamentos disponíveis:")
            for i, item in enumerate(equipamentos_de_treino, 1):
                print(f"{i} - {item}")
            escolha = int(input("Digite o número do item para comprar: "))
            print(f"Sucesso! {equipamentos_de_treino[escolha-1]} adicionado ao carrinho.")
        elif opcao == "2":
            print("\nSuplementos disponíveis:")
            for i, item in enumerate(suplementos, 1):
                print(f"{i} - {item}")
            escolha = int(input("Digite o número do item para comprar: "))
            print(f"Sucesso! {suplementos[escolha-1]} adicionado ao carrinho.")
        else:
            print("Opção inválida.")
    except (ValueError, IndexError):
        print("Erro: Seleção de item inválida.")

def gerar_conteudo_personalizado():
    print("\n--- GERADOR DE PLANOS ---")
    print("1 - Gerar Treino")
    print("2 - Gerar Dieta")
    escolha = input("O que deseja gerar? ")
    
    if escolha == "1":
        objetivo = input("Qual seu foco? (Força/Resistência/Massa): ").lower()
        print("\n--- SEU TREINO GERADO ---")
        if "massa" in objetivo:
            print("- Supino Reto: 4x10\n- Agachamento: 4x10\n- Remada: 4x10")
        else:
            print("- Circuito Funcional: 30 min\n- Corrida: 15 min")
            
    elif escolha == "2":
        foco = input("Foco da dieta? (Perda de peso/Ganho de massa): ").lower()
        print("\n--- SUA DIETA SUGERIDA ---")
        if "ganho" in foco:
            print("- Café: Ovos e Aveia\n- Almoço: Arroz, Feijão e Frango\n- Janta: Macarrão e Carne")
        else:
            print("- Café: Frutas e Iogurte\n- Almoço: Salada e Peixe\n- Janta: Sopa de legumes")

def buscar_usuario():
    print("\n--- Buscar Usuário ---")
    busca = input("Nome ou username: ").lower()
    encontrados = [u for u in usuarios_cadastrados if busca in u['nome_completo'].lower() or busca in u['username'].lower()]
    
    if not encontrados:
        print("Nenhum usuário encontrado.")
    for u in encontrados:
        print(f"-> Nome: {u['nome_completo']} | User: {u['username']}")

def login():
    print("\n--- Tela de Login ---")
    if not usuarios_cadastrados:
        print("Nenhum usuário cadastrado no sistema.")
        return None
    
    while True:
        email_login = input("Email: ")
        senha_login = input("Senha: ")
        
        usuario = next((u for u in usuarios_cadastrados if u['email'] == email_login), None)
        
        if usuario and usuario['senha'] == senha_login:
            print(f"\nBem-vindo, {usuario['username']}!")
            registrar_login(usuario)
            return usuario
        else:
            if input("Erro! Email ou senha incorretos. Tentar de novo? (s/n): ").lower() != 's':
                return None

#fluxo principal do programa
def main():
    while True:
        print("\n=== SISTEMA ACADEMIA ===")
        print("1 - Criar Conta")
        print("2 - Login")
        print("3 - Sair")
        
        inicio = input("Escolha uma opção: ")
        
        if inicio == "1":
            dados_conta = criar_conta()
            coletar_dados_pessoais(dados_conta)
            
        elif inicio == "2":
            usuario_logado = login()
            
            if usuario_logado:
                while True:
                    print(f"\n--- MENU PRINCIPAL ({usuario_logado['username']}) ---")
                    print("1 - Buscar por usuário")
                    print("2 - Gerar Treinos ou Dietas")
                    print("3 - Comprar Produtos (Loja)")
                    print("4 - Logout")
                    
                    try:
                        opc = int(input("Escolha: "))
                        if opc == 1: buscar_usuario()
                        elif opc == 2: gerar_conteudo_personalizado()
                        elif opc == 3: loja_produtos()
                        elif opc == 4: break
                        else: print("Opção inválida.")
                    except ValueError:
                        print("Erro: Digite um número válido.")
        
        elif inicio == "3":
            print("Encerrando sistema...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()