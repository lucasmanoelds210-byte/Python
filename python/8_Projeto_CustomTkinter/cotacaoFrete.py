import customtkinter as ctk
from PIL import Image

def main():

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")


    janela = ctk.CTkToplevel()
    janela.geometry("820x800")
    janela.resizable(False, False)
    janela.title("Cotacao de Frete")

    titulo = ctk.CTkLabel(janela, text="COTACAO DE FRETE", font=("Roboto", 28, "bold"))
    titulo.pack(pady=5)

    imagem = ctk.CTkImage(dark_image=Image.open("icon_ctfrete.png"), size=(75, 75))
    visualizar = ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=2)

    frame = ctk.CTkFrame(janela, corner_radius=0)
    frame.pack(padx=20, pady=10, fill="both", expand=True)

    titulo_destino = ctk.CTkLabel(frame, text="SELECIONE UM DESTINO", font=("Roboto", 17, "bold"))
    titulo_destino.pack(pady=8)

    destino = ctk.IntVar(value=0)

    destinos = ["Congonhas-SP", "Guarulhos-SP", "Campo de Marte-SP", "Pinto Martins-CE", "Eduardo Gomes-AM"]

    frame_radio = ctk.CTkFrame(frame, fg_color="transparent")
    frame_radio.pack(pady=5)

    for numero, nome in enumerate(destinos, start=1):
        opcao = ctk.CTkRadioButton(frame_radio, text=nome, variable=destino, value=numero, font=("Arial", 12))
        opcao.pack(anchor="w", padx=10, pady=3)

    titulo_dimensoes = ctk.CTkLabel(frame, text="ESCOLHA AS DIMENSOES", font=("Roboto", 17, "bold"))
    titulo_dimensoes.pack(pady=10)

    dimensoes = ctk.CTkFrame(frame, fg_color="transparent")
    dimensoes.pack(fill="x", padx=10)

    def criar_campo(container, texto):
        campo = ctk.CTkFrame(container, fg_color="transparent")
        campo.pack(side="left", expand=True, fill="x", padx=5)
        label = ctk.CTkLabel(campo, text=texto, font=("Arial", 11, "bold"))
        label.pack(pady=5)
        entrada = ctk.CTkEntry(campo, placeholder_text="0.00", height=35, corner_radius=0)
        entrada.pack(fill="x")
        return entrada

    largura = criar_campo(dimensoes, "Largura (M)")
    altura = criar_campo(dimensoes, "Altura (M)")
    profundidade = criar_campo(dimensoes, "Profundidade (M)")

    titulo_peso = ctk.CTkLabel(frame, text="PESO DA MERCADORIA (KG)", font=("Roboto", 17, "bold"))
    titulo_peso.pack(pady=10)

    peso = ctk.CTkEntry(frame, placeholder_text="Digite o peso", height=40, font=("Arial", 18), justify="center", corner_radius=0)
    peso.pack(fill="x", padx=15)

    def calcular():
        if destino.get() == 0 or not largura.get() or not altura.get() or not profundidade.get() or not peso.get():
            txt_result.configure(text="Preencha todos os campos!")
            return

        try:
            l = float(largura.get().replace(",", "."))
            a = float(altura.get().replace(",", "."))
            p = float(profundidade.get().replace(",", "."))
            kg = float(peso.get().replace(",", "."))

            if l <= 0 or a <= 0 or p <= 0 or kg <= 0:
                txt_result.configure(text="Digite valores maiores que zero!")
                return

            nome_destino = destinos[destino.get() - 1]
            volume = l * a * p

            txt_result.configure(text=f"Destino: {nome_destino}\nVolume: {volume:.2f} m³\nPeso: {kg:.2f} KG")

        except ValueError:
            txt_result.configure(text="Digite apenas numeros!")

    botao = ctk.CTkButton(frame, text="CALCULAR FRETE", height=40, font=("Arial", 15, "bold"), corner_radius=0, command=calcular)
    botao.pack(pady=12)

    frame_result = ctk.CTkFrame(frame, corner_radius=0)
    frame_result.pack(padx=5, pady=5, fill="x")

    titulo_resultado = ctk.CTkLabel(frame_result, text="RESULTADO", font=("Arial", 15, "bold"))
    titulo_resultado.pack(pady=5)

    frame_info = ctk.CTkFrame(frame, corner_radius=0)
    frame_info.pack(padx=5, pady=5, fill="x")

    txt_result = ctk.CTkLabel(frame_info, text="Aguardando cotacao...", font=("Arial", 14, "bold"), justify="center")
    txt_result.pack(pady=10)

    botao_sair = ctk.CTkButton(janela, text="SAIR", fg_color="#CD0000", hover_color="#FF0000", command=janela.destroy)
    botao_sair.pack(pady=10)

    janela.mainloop()
    
