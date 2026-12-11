import customtkinter as ctk
from PIL import Image

def main():

    def calcula():
        try:
            valor1 = float(num1.get().replace(",", "."))
            valor2 = float(num2.get().replace(",", "."))
        except ValueError:
            print("Valores invalidos!")
            return

        oper = segemented_button_var.get()

        if oper == "+":
            resultado = valor1 + valor2
        elif oper == "-":
            resultado = valor1 - valor2
        elif oper == "X":
            resultado = valor1 * valor2
        elif oper == "/":
            if valor2 == 0:
                print("Divisao por zero!")
                return
            resultado = valor1 / valor2
        elif oper == "RAIZ":
            if valor2 == 0 or valor1 < 0:
                print("Valores invalidos!")
                return
            resultado = valor1 ** (1 / valor2)

        status_tit.configure(text="Resultado", text_color="#C4B5FD", font=("Roboto", 15, "bold"))
        status.configure(text=round(resultado, 6), text_color="#A78BFA", font=("Roboto", 40, "bold"))

    janela = ctk.CTkToplevel()
    janela.geometry("400x650")
    janela.resizable(False, False)
    janela.title("Calculadora")
    janela.configure(fg_color="#191824")
    janela.after(100, janela.lift)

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

    botao_sair = ctk.CTkButton(janela, text="SAIR", fg_color="#CD0000", hover_color="#FF0000", command=janela.destroy)
    botao_sair.pack(pady=10)


    status_tit = ctk.CTkLabel(janela, text="", font=("Roboto", 15, "bold"))
    status = ctk.CTkLabel(janela, text="", font=("Roboto", 40, "bold"))
    status_tit.pack(pady=5)
    status.pack()
