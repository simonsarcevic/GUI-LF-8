import tkinter as tk
from tkinter import ttk

frmMain = tk.Tk() ##Main window registrieren
frmMain.title("Main Window") ##Titel des Fensters
frmMain.geometry("500x300") ##Height / Width

style = ttk.Style(frmMain)
style.theme_use("clam") ##Theme hinzufügen um backgroundcolor anzupassen
style.configure("Color.TButton", background="white") ## 0 state vom Button

colors = 0

def button_close():
    frmMain.destroy()

def change_color():
    global colors ##Variable ausserhalb der Methode im change_color aufrufen

    match colors:
        case 0:
            style.configure("Color.TButton", background="blue")
            colors = 1
        case 1:
            style.configure("Color.TButton", background="red")
            colors = 2
        case 2:
            style.configure("Color.TButton", background="green")
            colors = 0


btnClose = ttk.Button(frmMain, text="Close", command=button_close)
btnClose.place(relx=0.5, rely=0.5, anchor="center")

colorBtn = ttk.Button(frmMain, text="Color",
                      style="Color.TButton", ##Id Name des Buttons
                      command=change_color)
colorBtn.place(relx=0.5, rely=0.7, anchor="center") ##Position des Buttons bestimmen

frmMain.mainloop()