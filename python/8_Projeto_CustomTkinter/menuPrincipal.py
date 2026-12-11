import customtkinter as ctk
from PIL import Image
import calculadora
import cotacaoFrete

def main():

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    janela = ctk.CTk()
    janela.geometry("400x550")
    janela.resizable(False, False)
    janela.title("Menu do Sistema")

    imagem = ctk.CTkImage(dark_image=Image.open("logo.png"), size=(250, 130))
    visualizar = ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=10)

    titulo = ctk.CTkLabel(janela, text="Menu", font=("Roboto", 35, "bold"))
    titulo.pack(pady=5)

    botao = ctk.CTkButton(janela, text="Calculadora", font=("Roboto", 15, "bold"), width=300, height=60, hover_color="#4876FF", command=abre_calculadora)
    botao.pack(pady=5)

    botao = ctk.CTkButton(janela, text="CotacaoFrete", font=("Roboto", 15, "bold"), width=300, height=60, fg_color="#551A8B", hover_color="#9B30FF", command=abre_cotacao)
    botao.pack(pady=5)

    botao = ctk.CTkButton(janela, text="Sair", font=("Roboto", 15, "bold"), width=300, height=60, fg_color="#CD0000", hover_color="#FF0000", command=lambda:fechar_janela(janela))
    botao.pack(pady=5)

    janela.mainloop()

def abre_calculadora():
    calculadora.main()

def abre_cotacao():
    cotacaoFrete.main()

def fechar_janela(janela):
    janela.destroy()
