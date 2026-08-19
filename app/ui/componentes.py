from tkinter import Frame, Label, Tk

from PIL import Image, ImageTk

from app.config.identidade import Identidade


class InterfaceBase:

    def __init__(self, titulo=None, largura=520, altura=230):

        self.root = Tk()
        self.root.title(titulo or Identidade.NOME_APLICACAO)
        self.root.geometry(f"{largura}x{altura}")
        self.root.resizable(False, False)
        self._centralizar()
        self._logo = None
        self._criar_cabecalho()

    def _centralizar(self):
        self.root.update_idletasks()
        largura = self.root.winfo_width()
        altura = self.root.winfo_height()
        tela_largura = self.root.winfo_screenwidth()
        tela_altura = self.root.winfo_screenheight()
        x = (tela_largura - largura) // 2
        y = (tela_altura - altura) // 2
        self.root.geometry(f"{largura}x{altura}+{x}+{y}")

    def _criar_cabecalho(self):

        cabecalho = Frame(self.root)
        cabecalho.pack(fill="x", padx=20, pady=(15, 5))

        try:
            caminho_logo = Identidade.CAMINHO_LOGO
            print(f"Carregando logo: {caminho_logo}")
            print(f"Logo existe: {caminho_logo.exists()}")
            imagem = Image.open(caminho_logo)
            imagem.thumbnail((140, 70))
            self._logo = ImageTk.PhotoImage(imagem)
            logo = Label(cabecalho, image=self._logo)
            logo.pack(side="left", padx=(0, 15))

        except Exception as erro:
            print(f"Erro ao carregar logo: {erro}")

        textos = Frame(cabecalho)
        textos.pack(side="left", fill="x", expand=True)
        titulo = Label(
            textos,
            text=Identidade.NOME_APLICACAO,
            font=("Segoe UI", 12, "bold"),
            anchor="w",
        )

        titulo.pack(fill="x")
        subtitulo = Label(
            textos, text=Identidade.SUBTITULO, font=("Segoe UI", 9), anchor="w"
        )

        subtitulo.pack(fill="x", pady=(2, 0))

    def criar_rodape(self):

        rodape = Frame(self.root)
        rodape.pack(side="bottom", fill="x", padx=20, pady=(5, 10))
        credito = Label(
            rodape,
            text=Identidade.DESENVOLVIDO_POR,
            font=("Segoe UI", 7),
            fg="#888888",
            anchor="e",
        )
        credito.pack(side="right")

    def executar(self):
        self.root.mainloop()

    def fechar(self):
        try:
            self.root.destroy()
        except Exception:
            pass
