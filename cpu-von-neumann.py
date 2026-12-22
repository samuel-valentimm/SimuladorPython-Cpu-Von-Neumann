# Memória com 100 posições com início em 0
memoria = [0] * 100


def endereco_valido(endereco):
    return isinstance(endereco, int) and 0 <= endereco < len(memoria)


# Função para escrever na memória
def escrever_memoria(endereco, valor):
    if not endereco_valido(endereco):
        raise IndexError(f"Endereço {endereco} fora do alcance da memória.")
    memoria[endereco] = valor


# Função para ler a memória
def ler_memoria(endereco):
    if not endereco_valido(endereco):
        raise IndexError(f"Endereço {endereco} inválido!")
    return memoria[endereco]


# Registradores (CPU)
ACC = 0  # Acumulador
PC = 0  # Program Counter

# CONJUNTO DE INSTRUÇÕES (ISA)
# 10: LOAD  - Carrega o valor (operando) para o ACC
# 20: ADD   - Soma o valor (operando) ao ACC atual
# 30: STORE - Armazena o ACC no endereço indicado pelo operando
# 0:  HALT  - Para a execução do programa


def carregar_programa():
    """Lê pares (opcode, operando) do teclado e grava na memória."""
    proximo_end = 0
    while proximo_end < len(memoria):
        try:
            opcode = int(input(f"Endereço [{proximo_end}] - Opcode: "))
        except ValueError:
            print("Entrada inválida! Digite apenas números.")
            continue
        except EOFError:
            print("\nEntrada encerrada. Programa carregado até aqui.")
            break

        escrever_memoria(proximo_end, opcode)

        if opcode == 0:  # HALT
            break

        if proximo_end + 1 >= len(memoria):
            print("Memória cheia: sem espaço para o operando da instrução.")
            break

        while True:
            try:
                dado = int(input(f"Endereço [{proximo_end + 1}] - Dado: "))
                break
            except ValueError:
                print("Entrada inválida! Digite apenas números.")
            except EOFError:
                print("\nEntrada encerrada sem operando. Instrução ignorada.")
                escrever_memoria(proximo_end, 0)  # HALT no lugar da instrução incompleta
                return

        escrever_memoria(proximo_end + 1, dado)
        proximo_end += 2  # Avança para o próximo par


def executar_programa():
    global ACC, PC

    while True:
        # FETCH - Busca a instrução no endereço que o PC indicar
        try:
            instrucao = ler_memoria(PC)
        except IndexError:
            print(f"Erro: PC fora da memória (PC = {PC}). Execução encerrada.")
            break

        if instrucao == 0:  # HALT
            print("Execução finalizada via Opcode 0 (HALT)")
            break

        if instrucao not in (10, 20, 30):
            print(f"Erro: Instrução inválida {instrucao} no PC {PC}")
            break

        # Toda instrução (exceto HALT) precisa do operando na posição seguinte
        try:
            operando = ler_memoria(PC + 1)
        except IndexError:
            print(f"Erro: instrução no PC {PC} sem operando. Execução encerrada.")
            break

        match instrucao:
            case 10:  # LOAD - Carrega o valor do operando para o ACC
                ACC = operando
                print(f"Executando LOAD: ACC = {ACC}")

            case 20:  # ADD - Soma o valor do operando ao ACC
                ACC += operando
                print(f"Executando ADD: Somando {operando}, ACC = {ACC}")

            case 30:  # STORE - Salva o ACC no endereço indicado pelo operando
                try:
                    escrever_memoria(operando, ACC)
                except IndexError:
                    print(
                        f"Erro: endereço de destino {operando} inválido. "
                        "Execução encerrada."
                    )
                    break
                print(f"Executando STORE: Salvando {ACC} no endereço {operando}")

        PC += 2  # Avança opcode + operando


if __name__ == "__main__":
    carregar_programa()
    executar_programa()
