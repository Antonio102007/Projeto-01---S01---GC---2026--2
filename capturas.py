#movimento do rei

PECAS_BRANCAS = "♔♕♖♗♘♙"
PECAS_PRETAS = "♚♛♜♝♞♟"

def movimento_rei(tabuleiro, origem, destino):
    """
    Verifica se o movimento do rei é válido.

    O rei pode se movimentar exatamente uma casa em
    qualquer direção.

    tabuleiro: Matriz que representa o tabuleiro.
    origem: Tupla com a posição atual do rei (linha, coluna).
    destino: Tupla com a posição desejada (linha, coluna).

    Returns:
        True se o movimento for válido, False caso contrário.
    """
    linha_origem = origem[0]
    coluna_origem = origem[1]

    linha_destino = destino[0]
    coluna_destino = destino[1]

    dif_linha = abs(linha_destino - linha_origem)
    dif_coluna = abs(coluna_destino - coluna_origem)

    if dif_linha <= 1 and dif_coluna <= 1:
        if dif_linha != 0 or dif_coluna != 0:
            return True

    return False


def movimento_cavalo(tabuleiro, origem, destino):
    """
    Verifica se o movimento do cavalo é válido.

    O cavalo se movimenta em formato de L, deslocando
    duas casas em uma direção e uma casa na outra.
    Pode saltar outras peças.


    tabuleiro: Matriz que representa o tabuleiro.
    origem: Tupla com a posição atual do cavalo (linha, coluna).
    destino: Tupla com a posição desejada (linha, coluna).

    Returns:
        True se o movimento for válido, False caso contrário.
    """
    linha_origem = origem[0]
    coluna_origem = origem[1]

    linha_destino = destino[0]
    coluna_destino = destino[1]

    dif_linha = abs(linha_destino - linha_origem)
    dif_coluna = abs(coluna_destino - coluna_origem)

    if (dif_linha == 2 and dif_coluna == 1) or (dif_linha == 1 and dif_coluna == 2):
        return True


def mesma_cor(peca1, peca2):
    """
    Verifica se duas peças pertencem à mesma cor.

    Peças brancas são representadas pelos símbolos Unicode do grupo
    ♔♕♖♗♘♙, e peças pretas pelos símbolos do grupo ♚♛♜♝♞♟.

    peca1: Primeira peça a ser comparada.
    peca2: Segunda peça a ser comparada.

    Returns:
        True se as peças forem da mesma cor, False caso contrário.
    """
    if peca1 in PECAS_BRANCAS and peca2 in PECAS_BRANCAS:
        return True

    if peca1 in PECAS_PRETAS and peca2 in PECAS_PRETAS:
        return True

    return False


def captura_permitida(tabuleiro, origem, destino):
    """
    Verifica se uma peça pode capturar outra.

    A captura é permitida quando a origem e o destino
    possuem peças de cores opostas.

    tabuleiro: Matriz que representa o tabuleiro.
    origem: Tupla com a posição da peça que captura.
    destino: Tupla com a posição da peça a ser capturada.

    Returns:
        True se a captura for permitida, False caso contrário.
    """
    peca_origem = tabuleiro[origem[0]][origem[1]]
    peca_destino = tabuleiro[destino[0]][destino[1]]

    if peca_origem != "." and peca_destino != ".":
        if not mesma_cor(peca_origem, peca_destino):
            return True

    return False


def capturar_peca(tabuleiro, origem, destino):
    """
    Realiza a captura de uma peça adversária e atualiza o tabuleiro.

    Quando a captura é permitida, a peça da origem é
    colocada no destino e a posição de origem fica vazia.

    tabuleiro: Matriz que representa o tabuleiro.
    origem: Tupla com a posição da peça que captura.
    destino: Tupla com a posição da peça capturada.

    Returns:
        True se a captura for realizada, False caso contrário.
    """

    if captura_permitida(tabuleiro, origem, destino):

        peca = tabuleiro[origem[0]][origem[1]]

        tabuleiro[destino[0]][destino[1]] = peca
        tabuleiro[origem[0]][origem[1]] = "."

    return True


