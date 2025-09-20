#importando a biblioteca e apelidando de "ctk" para facilitar a escrita das funções
import customtkinter as ctk  


#configurando a aparência
ctk.set_appearance_mode('dark')

# criação da janela principal
app = ctk.CTk()
app.title('Sistema de Login') #É o título da tela (aparexce o no topo)
app.geometry('300x300') # Define o tamanho da tela do programa

#### Função simples que valida o login
def validar_login():
    #obter os dados inseridos pelo usuário
    usuario = campo_usuario.get()
    senha = campo_senha.get()
    
    #Verificar se o usuário é legítimo
    
    if usuario == "berd" and senha == "123":
        resultado_login.configure(text='Login feito com sucesso!', text_color='green') #o .configure manipula 1 elemento, no caso. Exibe a mensagem no campo text='' do label do 'feedback de login"
        
    else:
        resultado_login.configure(text='Login inválido" Usuário ou Senha Incorretos!', text_color='red')    


# Criação dos Campos

## label(texto "usuario") e entry usuario (é o campo onde o usuário vai adicionar o seu nome)
texto_usuario = ctk.CTkLabel(app, text='Usuário', font=("Arial", 18))
texto_usuario.pack(pady=5)  #o .pack() adiciona o campo label na tela / #o (pady=10) define que o label deve ter um espaçamento de 10px do topo da tela

campo_usuario = ctk.CTkEntry(app, placeholder_text='Digite seu usuário')
campo_usuario.pack(pady=10)


## label(texto "senha") senha e entry senha (Campo onde o usuário vai adicionar a sua senha)
texto_senha = ctk.CTkLabel(app, text="Senha", font=("Arial", 18))
texto_senha.pack(pady=5)

campo_senha = ctk.CTkEntry(app, placeholder_text='Digite sua senha', show='*')
campo_senha.pack(pady=10)


#botão
btn = ctk.CTkButton(app, text='Login', command=validar_login)
btn.pack(pady=10)


# campo feedback login
resultado_login = ctk.CTkLabel(app, text='')
resultado_login.pack(pady=10)

#Iniciar a aplicação
app.mainloop()