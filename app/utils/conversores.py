from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

import pandas as pd


class Conversor:

    @staticmethod
    def decimal(valor):
        if valor is None:
            return Decimal("0")

        if isinstance(valor, Decimal):
            return valor

        if isinstance(valor, (int, float)):
            return Decimal(str(valor))

        texto = str(valor).strip()

        if not texto:
            return Decimal("0")

        texto = texto.replace("R$", "")
        texto = texto.replace(" ", "")

        if "," in texto and "." in texto:
            texto = texto.replace(".", "")
            texto = texto.replace(",", ".")

        elif "," in texto:
            texto = texto.replace(",", ".")

        try:
            return Decimal(texto)

        except InvalidOperation:
            return Decimal("0")

    @classmethod
    def dinheiro(cls, valor):
        return cls.decimal(valor).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    @staticmethod
    def numero_excel(valor):
        if pd.isna(valor):
            return ""

        try:
            numero = float(valor)

            if numero.is_integer():
                return str(int(numero))

            return str(numero)

        except Exception:
            return str(valor).strip()
