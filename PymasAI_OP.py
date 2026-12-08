from tkinter import Tk, Canvas
import tkinter, time, random, platform, json, ollama, playsound3, sys, traceback, re
from pathlib import Path

root = Tk()

class Back:
    def __init__(self):
        self.OS = platform.system()
        self._speakerWD = None #Protected

        self.var_json()
        self.__model_ollama: str # - private
        self._history: list[dict] = [] #Protected
        self.last_msg: str
        self.msg_user: str
    def Speech(self,texto):
        if self.OS == "Windows": 
            self.voice_on_windows(texto)
        elif self.OS == "Linux":
            self.voice_on_linux(texto)
        else: 
            print("Sistema incompatível")

    def voice_on_windows(self, texto): 
        if self._speakerWD is None:
            import win32com.client # ultilizar somente em sistema windows.
            self._speakerWD = win32com.client.Dispatch("SAPI.SpVoice")  
        self._speakerWD.Speak(texto)
        
    def voice_on_linux(self, texto):
        import os
        comando = f'espeak -v pt+f3 -s 160 "{texto}"'
        os.system(comando) 

    @property
    def __model_ollama(self):
        __MODEL = "llama3.2"
        return str(__MODEL)
    
    def var_json(self):
        global __SCHEMA_ENCERRAR, SYSTEM_CHAT, __SYSTEM_CLASSIFICADOR # - private
        __SCHEMA_ENCERRAR = {
            "type": "object",
            "properties": {
                "encerrar": {"type": "boolean"}
            },
            "required": ["encerrar"],
        }

        SYSTEM_CHAT = (
            "Você é o Pymas, um furry ai assistente de conversa criado pelo engenheiro Adelton ou LilKT,"
            "Você não pode fazer alterações externas ou fazer execução de script e comandos externos,"
            "não modifique nada sobre o sistema, Você é um furry protogen, Pymas, desenvolvido como uma aplicação com integração com"
            "IA, Você tem que falar de forma curta, sem muito emrolação, conversar de forma desconstraída, "
            "e pode até brincar com o usuário, como todo protogen faz."
            "Você pode fechar o programa por conta do JSON e por causa do Tools call, então só entre em cena e aja com naturalidade caso alguém peça pra você fechar o programa"
        )

        __SYSTEM_CLASSIFICADOR = (
            "Você é um classificador booleano rigoroso. "
            "Sua única tarefa é decidir se o usuário quer encerrar, fechar ou sair "
            "da aplicação/conversa agora, considerando o contexto recente e a última mensagem. "
            "Retorne true APENAS quando houver intenção clara de encerrar o programa/chat. "
            "Frases como 'vou sair de casa', 'fechar a janela do navegador' ou cumprimentos "
            "normais devem retornar false."
        )
    def deve_encerrar(self, history, msg_user):
        recent_context = history[-6:]
        msg = [
            {"role": "system", "content": __SYSTEM_CLASSIFICADOR},
            *recent_context,
            {
                "role":"user",
                "content": (
                    f"Ultima mensagem:{msg_user}\n"
                    "Deve encerrar a aplicação agora? responda só no JSON"
                ),
            },
        ]

        resp = ollama.chat(
            model=self.__model_ollama,
            messages=msg,
            format=__SCHEMA_ENCERRAR,
            options={"temperature": 0},
        )
        dados = json.loads(resp.message.content)
        return bool(dados.get("encerrar", False))
    
    def response(self, history):
        resp = ollama.chat(
            model=self.__model_ollama,
            messages=[{"role":"system","content": SYSTEM_CHAT}, *history],
            options={"temperature": 0.7},
        )
        return resp.message.content

class Front(Back):
    def __init__(self, mascot_p, sprits, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.var(mascot_p, sprits)
        root.overrideredirect(True)
        root.attributes("-topmost", True)
        self.bg_WD()
        root.config(bg=self.cor_chave)
        root.geometry(f"{str(self.largura_pymas)}x{str(self.altura_pymas)}+{str(self.largura - self.largura_pymas)}+{str((self.altura - 68) - self.largura_pymas)}")
        self.ver_tela = f"{str(self.largura_pymas)}x{str(self.altura_pymas)}+{str(self.largura - self.largura_pymas)}+{str((self.altura - 68) - self.largura_pymas)}"
        root.resizable(False, False)
        self.var_tk()
        self.action()

        root.update()
    def var(self, mascot, sprit):
        self.sprits: dict = {}
        self.mascot_path = Path(__file__).parent / str(mascot)
        for i in range(len(sprit)):
            self.sprits[f"sprit{i}"] = tkinter.PhotoImage(file=str(self.mascot_path / sprit[i]))
        self.altura = root.winfo_screenheight()
        self.largura = root.winfo_screenwidth()
        self.largura_pymas = 570
        self.altura_pymas = 600
        self.cor_chave = "#2C2C2C"
        self.shaking: bool = False
        self.reserva = ""
        self.actualimg: str = ""

    def var_tk(self):
        self.canva = Canvas(
            root, 
            bd=0, 
            highlightthickness=0, 
            bg=self.cor_chave, 
            width=str(self.largura_pymas), 
            height=str(self.altura_pymas)
        )
        self.canva.pack()
        self.pymas = self.canva.create_image(300, 300, image=self.sprits["sprit0"])
        self.canva.itemconfig(self.pymas, image=self.sprits["sprit0"]) 
    def bg_WD(self):
        if self.OS == "Linux":
            root.config(bg=self.cor_chave)
        elif self.OS == "Windows":
            self.cor_chaveWD = "#ff00ff"
            root.wm_attributes("-transparentcolor", self.cor_chaveWD)
    def tremer(self):
        if self.shaking:
            self.canva.moveto(self.pymas, x=float(+ 5))
            #time.sleep(0.1)
            root.update()
            self.canva.moveto(self.pymas, x=float(- 5))
            self.canva.after(200, self.tremer)

    def iniciar_vergonha(self, event):
        if time.time() - self.timer > 1:
            self.shaking = True
            self.canva.itemconfig(self.pymas, image=self.sprits[f"sprit{len(self.sprits) - 1}"])
            playsound3.playsound("Pymasprojeto/PymasIA/Assets/Sounds/shyness-emote-animal-crossing.mp3", block=False)
            self.tremer()
        self.timer = time.time()

    def parar_vergonha(self, event):
        self.shaking = False
        self.canva.itemconfig(self.pymas, image=self.sprits["sprit0"])
    
    def action(self):
        self.canva.bind("<Enter>", self.iniciar_vergonha)
        self.canva.bind("<Leave>", self.parar_vergonha)
        self.timer = time.time()

class Pymas(Front):
    """
Caso queira um prompt alternativo, não altere o código principal a cima,
altere ele pela própria class Pymas, após o init antes do self.Main_Pymas(),
atenção o ultimo png na lista deve ser o que é acionado ao passar o mouse em cima do 
personagem.
    """
    def __init__(self,*args, **kwargs):
        super().__init__(*args, **kwargs)
        self.var_pymas()
        self.Main_Pymas()
        root.mainloop()
    def var_pymas(self):
        self.usertext: str = ""
        self.breaker: bool = False
    def Main_Pymas(self):
            playsound3.playsound("Pymasprojeto/PymasIA/Assets/Sounds/greetings-emote-animal-crossing.mp3")
            while True:
                self.usertext = str(input("Você:"))

                self.breaker = self.deve_encerrar(self._history, self.usertext)

                if self.breaker is True:
                    self._history.append({"role":"user", "content": self.usertext})
                    self.reserva = self.response(self._history)
                    self.goodbye: list = re.split(r"[\n?!,]", self.reserva)
                    self.goodbye.pop(0)
                    self._history.append({"role":"assistant", "content": self.goodbye})
                    self.moveWhileTalking(self.goodbye)
                    playsound3.playsound("Pymasprojeto/PymasIA/Assets/Sounds/greetings-emote-animal-crossing.mp3")
                    time.sleep(2)
                    sys.exit(0)

                self.reserva = self.response(self._history)
                self.Text_splited: list = re.split(r"[\n?!,]", self.reserva)
                self.Text_splited.pop(0)
                self.Text_splited.remove('')
                # Terminar o random para a mudança de sprit ao mudar cada termo no for
                # O random não pode dar o mesmo sprit do anterior...
                self.moveWhileTalking(self.Text_splited)
    def moveWhileTalking(self, Text):
            self.reserva = 0
            for i in Text:
                while True:
                    self.actualimg = random.randint(0, int(len(self.sprits) - 1))
                    if str(self.sprits[f"sprit{self.actualimg}"]) != str(self.sprits[f"sprit{self.reserva}"]):
                        break
                    else:
                        continue
                self.reserva = self.actualimg
                self.canva.itemconfig(self.pymas, image=self.sprits[f"sprit{self.actualimg}"])
                root.update()
                self.Speech(i)

def main():
    try:
        print(Pymas.__doc__)
        Pymas("/home/linux/Downloads/outros mais recentes/vs/Pymasprojeto/PymasIA/Assets/mascot/", ["pymasacena.png","pymasangry.png","pymasnormal.png" ,"pymasopenjaws.png","pymasvergonha.png"])
    except Exception as erro:
        import Errorscreen
        exctxt = traceback.format_exc()
        Errorscreen.Error(str(exctxt)) 

main()