from tkinter import *
import subprocess
from PIL import Image, ImageTk

tela = Tk()
tela.title("TELA MENU SISTEMAS")
largura = 1000
altura = 700
tela.geometry(f"{largura}x{altura}")
tela.resizable(False, False)

def abrir_tela_clientes():
    subprocess.run(["python", "clientes.py"])

def abrir_tela_animais():
    subprocess.run(["python", "animais.py"])

def logout():
    tela.destroy()
    subprocess.run(["python", "login.py"])

barra_menus = Menu(tela)
opcoes_menus_arquivos = Menu(barra_menus, tearoff=0)
opcoes_menus_gestao = Menu(barra_menus, tearoff=0)
opcoes_novo = Menu(opcoes_menus_arquivos, tearoff=0)

barra_menus.add_cascade(label="Arquivo", menu=opcoes_menus_arquivos)
barra_menus.add_cascade(label="Gestão", menu=opcoes_menus_gestao)

opcoes_menus_arquivos.add_cascade(label="Novo", menu=opcoes_novo)
opcoes_menus_arquivos.add_command(label="Abrir")
opcoes_menus_arquivos.add_command(label="Salvar")
opcoes_menus_arquivos.add_command(label="Salvar como...")
opcoes_menus_arquivos.add_separator()
opcoes_menus_arquivos.add_command(label="Sair", command=tela.quit)

opcoes_novo.add_command(label="Cadastrar")

opcoes_menus_gestao.add_command(label="Animais", command=abrir_tela_animais)
opcoes_menus_gestao.add_command(label="Clientes", command=abrir_tela_clientes)

tela.config(menu=barra_menus)

caminho_imagem = "icones\imagem_fundo.jpg"
try:
    imagem_pil = Image.open(caminho_imagem)
    imagem_pil = imagem_pil.resize((largura, altura))
    imagem_tk = ImageTk.PhotoImage(imagem_pil)
    lbl_imagem = Label(tela, image=imagem_tk)
    lbl_imagem.image = imagem_tk
    lbl_imagem.place(x=0, y=0)
except FileNotFoundError:
    pass

try:
    foto_logo = PhotoImage(file=r"icones\logo.png") 
    foto_animais = PhotoImage(file=r"icones\logo_animais.png")
    foto_usuarios = PhotoImage(file=r"icones\logo_usuarios.png")
    foto_servicos = PhotoImage(file=r"icones\logo_servicos.png")
    foto_logout = PhotoImage(file=r"icones\logout.png")
except TclError:
    foto_logo, foto_animais, foto_usuarios, foto_servicos, foto_logout = None, None, None, None, None

lbl_logo = Label(tela, text="SISTEMA MENU", compound=TOP, image=foto_logo)
lbl_logo.place(x=890, y=580)

btn_animais = Button(tela, text="Animais", image=foto_animais, compound=TOP, command=abrir_tela_animais)
btn_animais.place(x=100, y=200)

btn_clientes = Button(tela, text="Clientes", image=foto_usuarios, compound=TOP, command=abrir_tela_clientes)
btn_clientes.place(x=350, y=200)

btn_servicos = Button(tela, text="Serviços", image=foto_servicos, compound=TOP)
btn_servicos.place(x=550, y=200)

btn_logout = Button(tela, text="Logout", image=foto_logout, compound=TOP, command=logout)
btn_logout.place(x=800, y=200)

tela.mainloop()