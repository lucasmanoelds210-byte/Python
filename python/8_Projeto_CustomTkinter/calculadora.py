import customtkinter as ctk
from PIL import Image

def main():

    def calcula():
        valor1 = num1.get()
        valor2 = num2.get()
        oper = segemented_button_var.get()
        expressao = f"{valor1} {oper} {valor2}"

        if oper in ("X", "/", "+", "-", "RAIZ"):

            if oper in ("+", "-", "/"):
                resultado = eval(expressao)
            elif oper == "X":
                oper = "*"
                expressao = f"{valor1} {oper} {valor2}"
                resultado = eval(expressao)
            elif oper == "RAIZ":
                resultado = float(valor1) ** (1 / float(valor2))

            status.configure(text=round(resultado, 6), text_color="#A78BFA", font=("Roboto", 55, "bold"))
        else:
            status.configure(text="Valores invalidos!", text_color="#FF5555", font=("Roboto", 20, "bold"))

        status_tit.configure(text="Resultado", text_color="#C4B5FD", font=("Roboto", 15, "bold"))

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    janela = ctk.CTk()
    janela.geometry("400x650")
    janela.resizable(False, False)
    janela.title("Calculadora")
    janela.configure(fg_color="#191824")

    titulo = ctk.CTkLabel(janela, text="Calculadora", font=("Roboto", 40, "bold"), text_color="#C4B5FD")
    titulo.pack(pady=10)

    imagem = ctk.CTkImage(dark_image=Image.open("icon_calc.png"), size=(160, 160))
    visualizar = ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=10)

    num1 = ctk.CTkEntry(janela, placeholder_text="Digite um numero", width=300, height=45, corner_radius=10, border_color="#8B5CF6", fg_color="#292638")
    num1.pack(pady=10)

    segemented_button_var = ctk.StringVar(value="X")
    segemented_button = ctk.CTkSegmentedButton(janela, values=["X", "/", "+", "-", "RAIZ"], font=("Roboto", 25, "bold"), variable=segemented_button_var, selected_color="#7C3AED", selected_hover_color="#6D28D9", unselected_color="#292638", unselected_hover_color="#43345F")
    segemented_button.pack(pady=5)

    num2 = ctk.CTkEntry(janela, placeholder_text="Digite outro numero", width=300, height=45, corner_radius=10, border_color="#8B5CF6", fg_color="#292638")
    num2.pack(pady=10)

    botao = ctk.CTkButton(janela, text="CALCULAR", font=("Roboto", 15, "bold"), width=300, height=50, corner_radius=10, fg_color="#7C3AED", hover_color="#6D28D9", command=calcula)
    botao.pack(pady=20)

    status_tit = ctk.CTkLabel(janela, text="", font=("Roboto", 15, "bold"))
    status = ctk.CTkLabel(janela, text="", font=("Roboto", 40, "bold"))

    status_tit.pack(pady=5)
    status.pack()

    janela.mainloop()
