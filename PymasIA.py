import platform
from pathlib import Path
sistema = platform.system()
if sistema == "Windows":   
    import win32com.client # ultilizar somente em sistema windows.
    speaker = win32com.client.Dispatch("SAPI.SpVoice")

else:
    import os
    def voz_linux(texto):
        comando = f'espeak -v pt+f3 -s 160 "{texto}"'
        os.system(comando) 
import random, time
from tkinter import Tk, Label, PhotoImage
import tkinter
#from import Image, ImageTk 
termo_saida = ["quero sair"
               ,"quero parar de pesquisar"
               ,"tchau"
               ,"flw"
               ,"vlw"
               ,"exit"
               ,"sair"
               ,"parar"
               ,"até logo"
               ,"não quero mais pesquisar"
               ,"sai"
               ]

if sistema == "Windows":
    cor_invisivel = "grey"
else:
    cor_invisivel = "#222222"
root = Tk()

mascot = Path(__file__).parent / "/home/linux/Downloads/outros mais recentes/vs/Pymasprojeto/PymasIA/Assets/mascot"

sprits = {
    "bravo": tkinter.PhotoImage(file=str(mascot / "pymasangry.png")),
    "normal": tkinter.PhotoImage(file=str(mascot / "pymasnormal.png")),
    "acena": tkinter.PhotoImage(file=str(mascot / "pymasacena.png")),
    "vergonha": tkinter.PhotoImage(file=str(mascot / "pymasvergonha.png")),
    "sorrindo": tkinter.PhotoImage(file=str(mascot / "pymasopenjaws.png"))
}   

# As Três Funções do projeto foram desenvolvidos de forma autodidata para fins de estudo de interface desktop e automação em ambiente Linux Mint. Utilizou-se assistência de Inteligência Artificial para otimização de trechos de código e geração de boilerplate, com arquitetura lógica e integração de sistemas desenvolvidas pelo autor.

tremendo = False # Variável de controle fora da função

def tremer():
    if tremendo:
        root.geometry("500x600+866+200")
        root.update()
        time.sleep(0.05)
        root.geometry("505x600+866+200")
        
root.after(50, tremer) 


def inicia_vergonha(event):
    global tremendo
    tremendo = True
    label_pymas.config(image=sprits["vergonha"])
    tremer()
    root.update()

def para_vergonha(event):
    global tremendo
    tremendo = False
    label_pymas.config(image=sprits["normal"])
    root.geometry("500x600+866+200")
    root.update()

root.overrideredirect(True)
root.attributes("-topmost", True)
root.geometry("500x600+866+200")

label_pymas = Label(root, image=sprits["normal"], bg=cor_invisivel)
label_pymas.pack()
if sistema == "Windows":
    root.attributes("-transparentcolor", cor_invisivel)
    root.attributes("-topmost", True)
else:
    # Lógica de Chroma Key para Linux usando comandos de sistema:
    root.attributes("-topmost", True)
    root.update()
    
    # Executa um comando que pega a janela ativa vermelha e remove a opacidade do fundo dela
    import os
    os.system("xdotool search --onlyvisible --class Toplevel windowsize 500 600")
    # Nota: O Linux vai usar a transparência Alpha geral por cima da cor configurada
    root.attributes("-alpha", 1.0) 
root.update_idletasks()
root.update()

while True:
    root.update() 

    quadros = random.choice(["normal","sorrindo","bravo"])
    
    label_pymas.config(image=sprits[quadros]) 
    
    label_pymas.pack()

    label_pymas.bind("<Enter>", inicia_vergonha)
    label_pymas.bind("<Leave>", para_vergonha)

    root.update()

    entrada_usuario = input("O que quer pesquisar? ").lower()
    
    if any(termo in entrada_usuario for termo in termo_saida):
        label_pymas.config(image=sprits["acena"]) 
        label_pymas.pack()
        root.geometry("550x600+866+200")
        root.update()

        if sistema == "Windows":
            speaker.Speak("Tchau, usuário")
        else: 
            voz_linux("Tchau, usuário")
        break
    
    resposta_bruta = "Meu nome é PAImas, criado pelo desenvolvedor Adelton que foi arquiteto de código e lógica e junto com a IA, que forneceu codigos crús e especificos das bibliotecas"
    
    resposta_ia = resposta_bruta.split(",")
    for item in resposta_ia:
        root.update()
        quadros = random.choice(["normal","sorrindo","bravo"])
        label_pymas.config(image=sprits[quadros]) 
        label_pymas.pack()
        root.update()
        if sistema == "Windows":
            speaker.Speak(item)
        else: 
            voz_linux(item)
        time.sleep(0.5)

