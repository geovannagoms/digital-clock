
import tkinter as tk
from datetime import datetime

# Janela principal
janela = tk.Tk()

janela.title("Digital Clock")
janela.geometry("500x300")
janela.configure(bg="#1A1418")

# Título
titulo = tk.Label(
    janela,
    text="my digital clock",
    font=("Charm", 20),
    fg="#D8C3A5",
    bg="#1A1418"
)
titulo.pack(pady=(20, 10))

# Horário
horario = tk.Label(
    janela,
    text="00:00:00",
    font=("Georgia", 42),
    fg="#D8C3A5",
    bg="#1A1418"
)
horario.pack(pady=5)

# Data
data = tk.Label(
    janela,
    text="",
    font=("Charm", 14),
    fg="white",
    bg="#1A1418"
)
data.pack(pady=5)

# Saudação
saudacao = tk.Label(
    janela,
    text="",
    font=("Charm", 14),
    fg="#D8C3A5",
    bg="#1A1418"
)
saudacao.pack(pady=5)


# Função para atualizar o relógio
def atualizar_relogio():

    agora = datetime.now()

    horario.config(
        text=agora.strftime("%H:%M:%S")
    )

    data.config(
        text=agora.strftime("%d/%m/%Y")
    )

    if agora.hour < 12:
        saudacao.config(text="bom dia!")
    elif agora.hour < 18:
        saudacao.config(text="boa tarde!")
    else:
        saudacao.config(text="boa noite!")

    janela.after(1000, atualizar_relogio)


# Iniciar relógio
atualizar_relogio()

janela.mainloop()

