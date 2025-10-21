
def format_file(input_file:str, output_file:str):
    try:
        # Lê o conteúdo bruto do arquivo
        with open(input_file, "r", encoding="utf-8") as f:
            raw_text = f.read()

        # Converte as sequências de escape literais (\n, \t) em quebras reais
        formatted_text = raw_text.encode("latin1").decode("unicode_escape")

        # Salva no novo arquivo
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(formatted_text)

        return True
    except Exception:
        return False

