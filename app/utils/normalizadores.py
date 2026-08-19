import re


class Normalizador:

    @staticmethod
    def texto(valor):
        if valor is None:
            return ""

        texto = str(valor).strip().upper()

        substituicoes = {
            "Á": "A",
            "À": "A",
            "Ã": "A",
            "Â": "A",
            "É": "E",
            "Ê": "E",
            "Í": "I",
            "Ó": "O",
            "Ô": "O",
            "Õ": "O",
            "Ú": "U",
            "Ç": "C",
        }

        for antigo, novo in substituicoes.items():
            texto = texto.replace(antigo, novo)

        return texto

    @staticmethod
    def codigo(valor):
        if valor is None:
            return ""

        texto = str(valor).upper().strip()

        return re.sub(r"[^A-Z0-9]", "", texto)

    @classmethod
    def codigo_existe_na_descricao(cls, codigo_nf, descricao):
        codigo_nf = cls.codigo(codigo_nf)

        descricao_normalizada = cls.codigo(descricao)

        if not codigo_nf:
            return False

        return codigo_nf in descricao_normalizada
