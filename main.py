from tkinter import Tk, messagebox

from app.excel.excel_service import ExcelService
from app.services.conferencia_service import ConferenciaService
from app.ui.interface_principal import InterfacePrincipal
from app.ui.selecao_arquivos import SelecaoArquivos


class Aplicacao:

    def __init__(self):

        self.root = Tk()

        self.interface = InterfacePrincipal(
            self.root, callback_processar=self.processar
        )

        self.root.protocol("WM_DELETE_WINDOW", self.fechar)

    def processar(self, caminho_planilha, caminho_nf):

        try:

            print("=" * 70)
            print("INICIANDO CONFERÊNCIA")
            print("=" * 70)

            print(f"Planilha: {caminho_planilha}")

            print(f"Nota Fiscal: {caminho_nf}")

            conferencia = ConferenciaService()

            resultado, dados_nf = conferencia.processar(caminho_planilha, caminho_nf)

            caminho_saida = SelecaoArquivos.saida(self.root)

            if not caminho_saida:

                self.interface.processamento_finalizado()

                return

            excel = ExcelService()

            excel.salvar(resultado, dados_nf, caminho_saida)

            print("\n")
            print("=" * 70)
            print("PROCESSAMENTO CONCLUÍDO")
            print("=" * 70)

            print(f"NF: {dados_nf.numero_nf}")

            print(
                "Pedidos: "
                + (
                    ", ".join(dados_nf.pedidos_nf)
                    if dados_nf.pedidos_nf
                    else "Não identificado"
                )
            )

            print(f"Itens da NF: " f"{len(dados_nf.itens)}")

            print("\nSTATUS:")

            if not resultado.empty:

                print(resultado["Status"].value_counts().to_string())

            print("\nArquivo:")
            print(caminho_saida)

            self.interface.processamento_finalizado()

            messagebox.showinfo(
                "Conferência concluída",
                (
                    "Conferência concluída!\n\n"
                    f"NF: {dados_nf.numero_nf}\n"
                    f"Pedidos: "
                    f"{', '.join(dados_nf.pedidos_nf)}\n\n"
                    "Resultado salvo em:\n"
                    f"{caminho_saida}"
                ),
                parent=self.root,
            )

        except Exception as erro:

            print("\nERRO:")
            print(str(erro))

            self.interface.processamento_finalizado()

            messagebox.showerror(
                "Erro durante a conferência", str(erro), parent=self.root
            )

    def fechar(self):

        try:

            self.root.destroy()

        except Exception:

            pass

    def executar(self):

        self.root.mainloop()


def main():

    print("=" * 70)
    print("AUTOMAÇÃO NF x PEDIDO x ORDEM DE COMPRA")
    print("=" * 70)

    aplicacao = Aplicacao()

    aplicacao.executar()


if __name__ == "__main__":
    main()
