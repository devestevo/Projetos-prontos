import tkinter as tk

def adicionar_digito(digito):
    current = entrada.get()
    entrada.delete(0, tk.END)
    entrada.insert(0, current + str(digito))

def adicionar_operador(op):
    global primeiro_numero
    global operacao
    primeiro_numero = float(entrada.get())
    operacao = op
    entrada.delete(0, tk.END)

def calcular():
    global primeiro_numero
    segundo_numero = float(entrada.get())
    entrada.delete(0, tk.END)
    if operacao == '+':
        entrada.insert(0, primeiro_numero + segundo_numero)
    elif operacao == '-':
        entrada.insert(0, primeiro_numero - segundo_numero)
    elif operacao == '*':
        entrada.insert(0, primeiro_numero * segundo_numero)
    elif operacao == '/':
        if segundo_numero != 0:
            entrada.insert(0, primeiro_numero / segundo_numero)
        else:
            entrada.insert(0, "Erro: Divisão por zero!")

def limpar():
    entrada.delete(0, tk.END)
    global primeiro_numero
    global operacao
    primeiro_numero = 0
    operacao = ''

# Configuração da janela principal
janela = tk.Tk()
janela.title("Calculadora Simples")

# Campo de entrada
entrada = tk.Entry(janela, width=35, borderwidth=5)
entrada.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Botões numéricos
botoes = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row_num = 1
col_num = 0
for botao_texto in botoes:
    if botao_texto == '=':
        tk.Button(janela, text=botao_texto, padx=30, pady=10, command=calcular).grid(row=row_num, column=col_num)
    elif botao_texto in ['+', '-', '*', '/']:
        tk.Button(janela, text=botao_texto, padx=30, pady=10, command=lambda bt=botao_texto: adicionar_operador(bt)).grid(row=row_num, column=col_num)
    else:
        tk.Button(janela, text=botao_texto, padx=30, pady=10, command=lambda bt=botao_texto: adicionar_digito(bt)).grid(row=row_num, column=col_num)
    
    col_num += 1
    if col_num > 3:
        col_num = 0
        row_num += 1

# Botão de limpar
tk.Button(janela, text="Limpar", padx=60, pady=10, command=limpar).grid(row=row_num, column=0, columnspan=2)

# Variáveis para armazenar o primeiro número e a operação
primeiro_numero = 0
operacao = ''

janela.mainloop()
