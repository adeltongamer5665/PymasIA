from tkinter import Tk, Label, PhotoImage
import tkinter, time, random, platform, json, ollama
from pathlib import Path

class Back:
    def __init__(self):
        self._speakerWD is None #Protected

        self.var_json()
        self.__model_ollama: str # - private
        self._history: list[dict] = [] #Protected
        self.last_msg: str
        self.msg_user: str
    def Speech(self,texto):
        self.OS = platform.system()
        if self.OS == "Windows": 
            self.voice_on_windows(texto)
        elif self.OS == "Linux":
            self.voice_on_linux(texto)
        else: 
            print("")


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
        global __SCHEMA_ENCERRAR, __SYSTEM_CHAT, __SYSTEM_CLASSIFICADOR # - private
        __SCHEMA_ENCERRAR = {
            "type": "object",
            "properties": {
                "encerrar": {"type": "boolean"}
            },
            "required": ["encerrar"],
        }

        __SYSTEM_CHAT = (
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
        recent_context = history[-6]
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
            model=self.__model_ollama(),
            messages=msg,
            format=__SCHEMA_ENCERRAR,
            options={"temperature": 0},
        )
        dados = json.loads(resp.message.content)
        return bool(dados.get("encerrar", False))
    
    def response(self):
        pass

class Front(Back):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)