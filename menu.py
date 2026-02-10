def pegar_int_seguro(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Digite um número válido.")
