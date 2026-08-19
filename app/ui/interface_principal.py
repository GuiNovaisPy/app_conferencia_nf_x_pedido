from pathlib import Path
from tkinter import Button, Frame, Label, StringVar, Tk, filedialog, messagebox

from PIL import Image, ImageTk

from app.config.identidade import Identidade


class InterfacePrincipal:

    COR_FUNDO = "#F4F6F8"
    COR_BRANCO = "#FFFFFF"
    COR_TEXTO = "#1F2937"
    COR_TEXTO_SECUNDARIO = "#6B7280"
    COR_BORDA = "#E5E7EB"
    COR_PRINCIPAL = "#1F4E79"
    COR_PRINCIPAL_HOVER = "#173A5C"
    COR_SELECIONAR = "#E8F0F8"
    COR_SELECIONAR_HOVER = "#D9E6F2"
    COR_DESABILITADO = "#D1D5DB"

    def __init__(self, root, callback_processar=None):

        self.root = root
        self.callback_processar = callback_processar
        self.root.title(Identidade.NOME_APLICACAO)
        self.root.configure(bg=self.COR_FUNDO)
        self.root.geometry("900x650")
        self.root.minsize(800, 600)
        self._maximizar()
        self.caminho_planilha = ""
        self.caminho_nf = ""
        self.planilha_var = StringVar(value="Nenhuma planilha selecionada")
        self.nf_var = StringVar(value="Nenhuma Nota Fiscal selecionada")
        self.status_var = StringVar(value="Aguardando seleção dos arquivos.")
        self._logo = None
        self._criar_interface()

    def _maximizar(self):

        sistema = self.root.tk.call("tk", "windowingsystem")

        try:
            if sistema == "win32":
                self.root.state("zoomed")

            elif sistema == "x11":
                self.root.attributes("-zoomed", True)

            elif sistema == "aqua":
                self.root.attributes("-zoomed", True)

            else:
                self._centralizar()

        except Exception:
            self._centralizar()

    def _centralizar(self):

        largura = 900
        altura = 650
        self.root.update_idletasks()
        tela_largura = self.root.winfo_screenwidth()
        tela_altura = self.root.winfo_screenheight()
        x = (tela_largura - largura) // 2
        y = (tela_altura - altura) // 2
        self.root.geometry(f"{largura}x{altura}+{x}+{y}")

    def _criar_interface(self):

        principal = Frame(self.root, bg=self.COR_FUNDO)
        principal.pack(fill="both", expand=True)
        self._criar_cabecalho(principal)
        conteudo = Frame(principal, bg=self.COR_FUNDO)
        conteudo.pack(fill="both", expand=True, padx=80, pady=(35, 15))
        Label(
            conteudo,
            text="Conferência de documentos",
            font=("Segoe UI", 16, "bold"),
            fg=self.COR_TEXTO,
            bg=self.COR_FUNDO,
            anchor="w",
        ).pack(fill="x")

        Label(
            conteudo,
            text=(
                "Selecione a planilha de pedidos e a Nota Fiscal "
                "para iniciar a conferência automática."
            ),
            font=("Segoe UI", 10),
            fg=self.COR_TEXTO_SECUNDARIO,
            bg=self.COR_FUNDO,
            anchor="w",
        ).pack(fill="x", pady=(5, 25))

        self._criar_card_arquivo(
            conteudo,
            titulo="Planilha de Pedidos",
            descricao=("Arquivo Excel contendo os pedidos de compra."),
            tipo="planilha",
        )

        Frame(conteudo, height=15, bg=self.COR_FUNDO).pack(fill="x")

        self._criar_card_arquivo(
            conteudo,
            titulo="Nota Fiscal",
            descricao=("Arquivo PDF da Nota Fiscal de entrada."),
            tipo="nf",
        )

        Label(
            conteudo,
            textvariable=self.status_var,
            font=("Segoe UI", 9),
            fg=self.COR_TEXTO_SECUNDARIO,
            bg=self.COR_FUNDO,
            anchor="center",
        ).pack(fill="x", pady=(20, 5))

        self.botao_processar = Button(
            conteudo,
            text="PROCESSAR CONFERÊNCIA",
            command=self.processar,
            font=("Segoe UI", 11, "bold"),
            fg=self.COR_BRANCO,
            bg=self.COR_DESABILITADO,
            activeforeground=self.COR_BRANCO,
            activebackground=self.COR_PRINCIPAL_HOVER,
            disabledforeground="#6B7280",
            relief="flat",
            bd=0,
            cursor="arrow",
            padx=35,
            pady=14,
            state="disabled",
        )

        self.botao_processar.pack(pady=(5, 10))

        self._criar_rodape(principal)

    def _criar_cabecalho(self, container):

        cabecalho = Frame(container, bg=self.COR_PRINCIPAL, height=150)
        cabecalho.pack(fill="x")
        cabecalho.pack_propagate(False)
        interno = Frame(cabecalho, bg=self.COR_PRINCIPAL)
        interno.pack(fill="both", expand=True, padx=80, pady=20)
        self._criar_logo(interno)
        textos = Frame(interno, bg=self.COR_PRINCIPAL)
        textos.pack(side="left", fill="both", expand=True, pady=10)

        Label(
            textos,
            text=Identidade.NOME_APLICACAO,
            font=("Segoe UI", 20, "bold"),
            fg=self.COR_BRANCO,
            bg=self.COR_PRINCIPAL,
            anchor="w",
        ).pack(fill="x")

        Label(
            textos,
            text=Identidade.SUBTITULO,
            font=("Segoe UI", 10),
            fg="#D7E5F2",
            bg=self.COR_PRINCIPAL,
            anchor="w",
        ).pack(fill="x", pady=(6, 0))

    def _criar_logo(self, container):

        caminho_logo = Path(Identidade.CAMINHO_LOGO)
        print(f"Logo: {caminho_logo}")

        if not caminho_logo.exists():
            print("Logo não encontrada.")
            return

        try:

            imagem = Image.open(caminho_logo)
            imagem.thumbnail((180, 105), Image.Resampling.LANCZOS)
            self._logo = ImageTk.PhotoImage(imagem)
            Label(container, image=self._logo, bg=self.COR_PRINCIPAL).pack(
                side="left", padx=(0, 30)
            )

        except Exception as erro:
            print(f"Erro ao carregar logo: {erro}")

    def _criar_card_arquivo(self, container, titulo, descricao, tipo):

        card = Frame(
            container,
            bg=self.COR_BRANCO,
            highlightbackground=self.COR_BORDA,
            highlightthickness=1,
        )

        card.pack(fill="x")
        interno = Frame(card, bg=self.COR_BRANCO)
        interno.pack(fill="x", padx=25, pady=20)
        textos = Frame(interno, bg=self.COR_BRANCO)
        textos.pack(side="left", fill="x", expand=True)

        Label(
            textos,
            text=titulo,
            font=("Segoe UI", 11, "bold"),
            fg=self.COR_TEXTO,
            bg=self.COR_BRANCO,
            anchor="w",
        ).pack(fill="x")

        Label(
            textos,
            text=descricao,
            font=("Segoe UI", 9),
            fg=self.COR_TEXTO_SECUNDARIO,
            bg=self.COR_BRANCO,
            anchor="w",
        ).pack(fill="x", pady=(3, 10))

        if tipo == "planilha":

            variavel = self.planilha_var
            comando = self.selecionar_planilha

        else:

            variavel = self.nf_var
            comando = self.selecionar_nf

        Label(
            textos,
            textvariable=variavel,
            font=("Segoe UI", 9),
            fg=self.COR_TEXTO_SECUNDARIO,
            bg="#F8FAFC",
            anchor="w",
            padx=12,
            pady=8,
        ).pack(fill="x")

        botao = Button(
            interno,
            text="Selecionar",
            command=comando,
            font=("Segoe UI", 9, "bold"),
            fg=self.COR_PRINCIPAL,
            bg=self.COR_SELECIONAR,
            activeforeground=self.COR_PRINCIPAL,
            activebackground=self.COR_SELECIONAR_HOVER,
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=22,
            pady=10,
        )

        botao.pack(side="right", padx=(20, 0))
        botao.bind("<Enter>", lambda evento: botao.config(bg=self.COR_SELECIONAR_HOVER))
        botao.bind("<Leave>", lambda evento: botao.config(bg=self.COR_SELECIONAR))

    def _criar_rodape(self, container):

        rodape = Frame(container, bg=self.COR_FUNDO)

        rodape.pack(side="bottom", fill="x", padx=80, pady=(5, 15))

        Label(
            rodape,
            text=Identidade.DESENVOLVIDO_POR,
            font=("Segoe UI", 8),
            fg="#9CA3AF",
            bg=self.COR_FUNDO,
        ).pack(side="right")

    def selecionar_planilha(self):

        caminho = filedialog.askopenfilename(
            parent=self.root,
            title="Selecione a planilha de pedidos",
            filetypes=[("Planilhas Excel", "*.xlsx *.xls")],
        )

        if not caminho:
            return

        self.caminho_planilha = caminho
        self.planilha_var.set(Path(caminho).name)
        self._verificar_arquivos()

    def selecionar_nf(self):

        caminho = filedialog.askopenfilename(
            parent=self.root,
            title="Selecione a Nota Fiscal",
            filetypes=[("Nota Fiscal em PDF", "*.pdf")],
        )

        if not caminho:
            return

        self.caminho_nf = caminho
        self.nf_var.set(Path(caminho).name)
        self._verificar_arquivos()

    def _verificar_arquivos(self):

        pronto = bool(self.caminho_planilha) and bool(self.caminho_nf)

        if pronto:

            self.botao_processar.config(
                state="normal", bg=self.COR_PRINCIPAL, cursor="hand2"
            )

            self.status_var.set("Arquivos selecionados. Pronto para processar.")

            self.botao_processar.bind(
                "<Enter>",
                lambda evento: self.botao_processar.config(bg=self.COR_PRINCIPAL_HOVER),
            )

            self.botao_processar.bind(
                "<Leave>",
                lambda evento: self.botao_processar.config(bg=self.COR_PRINCIPAL),
            )

        else:

            self.botao_processar.config(
                state="disabled", bg=self.COR_DESABILITADO, cursor="arrow"
            )

    def processar(self):

        if not self.caminho_planilha:

            messagebox.showwarning(
                "Arquivo não selecionado",
                "Selecione a planilha de pedidos.",
                parent=self.root,
            )

            return

        if not self.caminho_nf:

            messagebox.showwarning(
                "Arquivo não selecionado", "Selecione a Nota Fiscal.", parent=self.root
            )

            return

        self.botao_processar.config(
            state="disabled",
            text="PROCESSANDO...",
            bg=self.COR_DESABILITADO,
            cursor="arrow",
        )

        self.status_var.set("Processando a conferência, aguarde...")

        self.root.update_idletasks()

        if self.callback_processar:

            self.callback_processar(self.caminho_planilha, self.caminho_nf)

    def processamento_finalizado(self):

        self.botao_processar.config(
            state="normal",
            text="PROCESSAR CONFERÊNCIA",
            bg=self.COR_PRINCIPAL,
            cursor="hand2",
        )

        self.status_var.set("Conferência concluída. Você pode realizar outra.")

    def executar(self):

        self.root.mainloop()
