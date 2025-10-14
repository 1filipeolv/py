import sqlite3
from tkinter import Tk, StringVar  # precisa importar do tkinter
from PIL import Image, ImageTk

# Janela principal
tela = Tk()
tela.title("Controle de Pessoas")

var = StringVar()
var.set("m")  # corrigido: era .ste()

largura = 800
altura = 600

# cria database
conn = sqlite3.connect("MyDB.db")

# criar cursor
cur = conn.cursor()  # corrigido: era .curser

# Criar tabela
cur.execute("""
CREATE TABLE IF NOT EXISTS pessoas (
    codigo INT PRIMARY KEY,
    nome TEXT,
    idade INT,
    sexo TEXT,
    altura REAL,
    peso REAL,
    cidade TEXT,
    datamasc TEXT,
    dataAtual TEXT,
    dataCadastro TEXT,
    descricao TEXT
)
""")

conn.commit()  # corrigido: era .comit()

# Close connection
conn.close()
