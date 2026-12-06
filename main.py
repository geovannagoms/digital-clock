
import tkinter as tk

janela = tk.Tk()

janela.title("Digital Clock")
janela.geometry("500x300")

titulo = tk.Label(
    janela,
    text=("my digital clock"),
    font=("Charm", 20),
    fg="pink",
    bg="#D8C3A5"
)

titulo.pack()

boas_vindas = tk.Label(
    janela,
    text=("bem-vinda!"),
    font=("Charm", 12),
    fg="white",
    bg="#800020"
)

boas_vindas.pack()

janela.mainloop()

