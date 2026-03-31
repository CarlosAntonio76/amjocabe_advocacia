def sugerir_area(texto):
    texto = texto.lower()

    regras = {
        "Trabalhista": ["demissão", "fgts", "rescisão"],
        "Família": ["divórcio", "pensão", "guarda"],
        "Penal": ["crime", "preso"],
        "Empresarial": ["empresa", "contrato"],
    }

    for area, palavras in regras.items():
        if any(p in texto for p in palavras):
            return area

    return "Geral"


def gerar_resumo(texto):
    return f"Resumo automático do caso: {texto[:150]}..."



