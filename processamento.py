def validar_grupo(texto):
    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""
    # 1. Substitua o pass pela sua validação.
    txt = texto.strip()
    if not txt:
        return None, "coloque  o tamanho do grupo."

    try:
        tamanho = int(txt)
    except ValueError:
        return None, "nnforme um número inteiro."

    if tamanho < 1 or tamanho > 8:
        return None, "O grupo deve ter entre 1 e 8 pessoas."

    return tamanho, None


def filtrar_oficinas(oficinas, tamanho):
    """Recebe uma lista e um inteiro válido. Devolve uma lista de oficinas."""  
    # 2. Substitua o pass pela sua consulta.
    return [
        oficina
        for oficina in oficinas
        if oficina["aberta"] is True and oficina["vagas"] >= tamanho
    ]


# 4. Explique uma decisão. Complete os comentários abaixo.

# Trecho que decide a inclusão:
# oficina["aberta"] is True and oficina["vagas"] >= tamanho

# Robótica e Cinema para um grupo de 4 pessoas:
# Robótica entra pq ta aberta e tem exatamente 4 vagas. cinema não entra porque ta fechada, mesmo tendo 8 vagas.

# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):
# A condição seria oficina["vagas"] >= tamanho + 1. Pra 4 pessoas, apenas Fotografia apareceria: esta aberta e tem 6 vagas, Robotica tem 4, e Cinema continua fechada.




















