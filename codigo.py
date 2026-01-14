import pyautogui
import time

# Intervalo de tempo entre as acoes
pyautogui.PAUSE = 0.5

# Variavel do link
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/tabela"

# Abrir navegador
pyautogui.press("Win")
# Digitar chrome no navegador
pyautogui.write("chrome")
# Clicar enter
pyautogui.press("enter")

# Endereco do site
pyautogui.write(link)
pyautogui.press("enter") # Enter para entrar no site
# Fazer pausa maior para o programa carregar
time.sleep(3)

# Passo 2 Fazer login

# Clicar no campo de email
pyautogui.click(x=773, y=376)
# Escrever email
pyautogui.write("eduardocarvalho@gmail.com")
# Escrever senha
pyautogui.press("tab") # Passar para o proximo campo
pyautogui.write("12345678")
# Logar
pyautogui.click(x=947, y=527) # Clicar no botao de login
# Fazer pausa maior para o programa carregar
time.sleep(3)

# Passo 3: Abrir a base de dados
import pandas as pd

tabela = pd.read_csv("produtos.csv")

print(tabela)

for linha in tabela.index:
    # Passo 4: Cadastrar 1 produto
    pyautogui.click(x=748, y=255) # Clicar no campo do codigo
    
    # Codigo
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab") # passar para proximo campo
    # Marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui. write(marca)
    pyautogui.press("tab")
    # Tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")
    # Categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab") 
    # Preco
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")
    # Custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")
    # Obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab") # passa para o botao enviar

    # Enviar
    pyautogui.press("enter")

    # Voltar para o inicio da tela
    pyautogui.scroll(5000)

# Passo 5: Repetir o passo 4 ate acabar a lista de produtos
