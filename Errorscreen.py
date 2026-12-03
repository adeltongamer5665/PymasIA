import tkinter as tk
from tkinter import *
from tkinter import scrolledtext
from playsound3 import playsound
import time, sys, emoji

root = Tk()
class Error:
    """
Error(
    "Something is wrong",
    "cause of error Ex:Speech error", 
    "Log of error Ex Traceback (most recent call last): File ~/..."
) <-- Can Input your variables in each!
    """
    def __init__(self, log = "Traceback not loaded"):
        self.error_sounds()
        self.var(log)
        self.tela()
        root.update()
        root.mainloop()
    def var(self, log):
        self._msg_error: str = emoji.emojize(f":prohibited: Something is wrong")
        self.log: str = log
    def error_sounds(self):
        playsound("Pymasprojeto/PymasIA/Assets/Sounds/windows7error.mp3", block=False)

    def tela(self):
        root.geometry("400x200")
        root.title("@Msg_APP")
        root.config(background="#f5f2ea")
        root.resizable(False,False)
        self.labels()
        self.buttons()
        self.list()
    def buttons(self):
        self.button = Button(root, text="Close", fg="#ff0000",background="#ffffff", font=("Arial",8,"bold"))
        self.button.place(anchor="center",relx=0.92,rely=0.9, height=30, width=50)
        self.button.bind("<Button-1>", self.close)
    def list(self):
        self.log_list = scrolledtext.ScrolledText(root,wrap=tk.WORD)

        self.log_list.place(relx=0.01, rely=0.13, relwidth=0.95, relheight=0.68)  
        self.log_list.pack(anchor="center",padx=10, pady=35, fill=tk.BOTH, expand=True)
        self.log_list.insert(tk.INSERT, self.log)
        
    def labels(self):
        self.label = Label(root, text=self._msg_error, font=("Arial",12,"bold"), background="#f5f2ea")
        self.label.place(anchor="center",relx=0.5,rely=0.07)
    def close(self, event):
        playsound("Pymasprojeto/PymasIA/Assets/Sounds/metallicwindows7.mp3", block=False)
        time.sleep(0.5)
        sys.exit(0)

log="""ntes/vs/.venv/bin/python" "/home/linux/Downloads/outros mais recentes/vs/Pymasprojeto/PymasIA/Errorscreen.py"
Traceback (most recent call last):
  File "/home/linux/Downloads/outros mais recentes/vs/Pymasprojeto/PymasIA/Errorscreen.py", line 26, in <module>
    c1 = Error()
         ^^^^^^^
TypeError: Error.__init__() missing 1 required positional argument: 'msg_error
ntes/vs/.venv/bin/python" "/home/linux/Downloads/outros mais recentes/vs/Pymasprojeto/PymasIA/Errorscreen.py"
Traceback (most recent call last):
  File "/home/linux/Downloads/outros mais recentes/vs/Pymasprojeto/PymasIA/Errorscreen.py", line 26, in <module>
    c1 = Error()
         ^^^^^^^
TypeError: Error.__init__() missing 1 required positional argument: 'msg_error
ntes/vs/.venv/bin/python" "/home/linux/Downloads/outros mais recentes/vs/Pymasprojeto/PymasIA/Errorscreen.py"
Traceback (most recent call last):
  File "/home/linux/Downloads/outros mais recentes/vs/Pymasprojeto/PymasIA/Errorscreen.py", line 26, in <module>
    c1 = Error()
         ^^^^^^^
TypeError: Error.__init__() missing 1 required positional argument: 'msg_error
ntes/vs/.venv/bin/python" "/home/linux/Downloads/outros mais recentes/vs/Pymasprojeto/PymasIA/Errorscreen.py"
Traceback (most recent call last):
  File "/home/linux/Downloads/outros mais recentes/vs/Pymasprojeto/PymasIA/Errorscreen.py", line 26, in <module>
    c1 = Error()
         ^^^^^^^
TypeError: Error.__init__() missing 1 required positional argument: 'msg_error'"""


Error(str(log))