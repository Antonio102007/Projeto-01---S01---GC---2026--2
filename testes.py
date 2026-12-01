from tabuleiro import(criar_tabuleiro, mostrar_tabuleiro, posicao_valida, mover_peca)

from pecas_linha import(caminho_livre, movimento_torre, movimento_bispo, movimento_dama)

from capturas import(movimento_rei, movimento_cavalo, mesma_cor, captura_permitida, capturar_peca)

from peao import(movimento_peao)

from turno import(controlar_turno, trocar_turno)

#função auxiliar
def tabuleiro_vazio():
    return [["." for coluna in range(8)] for linha in range(8)]

#testes das tarefas do integrante 1

def test_criar_tabuleiro():
    ''' testa se o tabuleiro está sendo criado
    corretamente de acordo com as orientações'''
    tabuleiro = criar_tabuleiro()

    assert len(tabuleiro) == 8
    assert all(len(linha) == 8 for linha in tabuleiro)

    assert tabuleiro[0][0] == "♜"
    assert tabuleiro[1][0] == "♟"
    assert tabuleiro[6][0] == "♙"
    assert tabuleiro[7][0] == "♖"

def test_mostrar_tabuleiro():
    '''se assegura que o tabuleiro esta sendo mostrado
    e retornando none corretamente'''
    tabuleiro = criar_tabuleiro()

    resultado = mostrar_tabuleiro(tabuleiro)

    assert resultado is None

def test_posicao_valida():
    '''checa posições valida e invalidas e uma resposta
    esperada sobre elas'''
    assert posicao_valida((0, 0)) == True
    assert posicao_valida((7, 7)) == True
    assert posicao_valida((4, 5)) == True

    assert posicao_valida((-1, 0)) == False
    assert posicao_valida((8, 4)) == False
    assert posicao_valida((4, 8)) == False
    

def test_mover_peca():
    '''cria um tabuleiro vazio com uma peça e tenta mover '''
    tabuleiro = criar_tabuleiro_vazio()

    tabuleiro[6][4] = "♙"

    mover_peca(tabuleiro, (6, 4), (4, 4))

    assert tabuleiro[4][4] == "♙"
    assert tabuleiro[6][4] == "."
    

#testes das tarefas do integrante 2

def test_caminho_livre():
    '''Cria um tabuleiro vazio e assegura que os
    espaços entre as posições do movimento estão vazias'''
    tabuleiro = criar_tabuleiro_vazio()

    assert caminho_livre(tabuleiro, (0, 0), (0, 3)) == True

    tabuleiro[0][2] = "♙"

    assert caminho_livre(tabuleiro, (0, 0), (0, 3)) == False

def test_movimento_torre():
    '''Testa se a torre se movimenta corretamente apenas em lacunas '''
    tabuleiro = criar_tabuleiro_vazio()

    assert movimento_torre(tabuleiro, (0, 0), (0, 4)) == True
    assert movimento_torre(tabuleiro, (0, 0), (4, 0)) == True
    assert movimento_torre(tabuleiro, (0, 0), (2, 2)) == False
    assert movimento_torre(tabuleiro, (0, 0), (0, 0)) == False

def test_movimento_bispo():
    '''Testa se o bispo se movimenta corretamente apenas em diagonais '''
    tabuleiro = criar_tabuleiro_vazio()

    assert movimento_bispo(tabuleiro, (0, 0), (3, 3)) == True
    assert movimento_bispo(tabuleiro, (0, 0), (3, 0)) == False
    assert movimento_bispo(tabuleiro, (0, 0), (0, 0)) == False


def test_movimento_dama():
    '''Testa se a dama se movimenta corretamente, sem onipresença completa'''
    tabuleiro = criar_tabuleiro_vazio()

    assert movimento_dama(tabuleiro, (3, 3), (3, 6)) == True
    assert movimento_dama(tabuleiro, (3, 3), (6, 6)) == True
    assert movimento_dama(tabuleiro, (3, 3), (5, 4)) == False


#testes das tarefas do integrante 3

def test_movimento_rei():
    '''Testa se o rei se movimenta corretamente, apenas 1
    quadrado para qualquer direção'''
    tabuleiro = criar_tabuleiro_vazio()

    assert movimento_rei(tabuleiro, (4, 4), (4, 5)) == True
    assert movimento_rei(tabuleiro, (4, 4), (3, 3)) == True
    assert movimento_rei(tabuleiro, (4, 4), (4, 4)) == False
    assert movimento_rei(tabuleiro, (4, 4), (6, 4)) == False

def test_movimento_cavalo():
    '''testa se o cavalo se movimenta corretamente, apenas
    em L, se movendo 2 e depois 1 para o lado'''
    tabuleiro = criar_tabuleiro_vazio()

    assert movimento_cavalo(tabuleiro, (4, 4), (6, 5)) == True
    assert movimento_cavalo(tabuleiro, (4, 4), (5, 6)) == True
    assert movimento_cavalo(tabuleiro, (4, 4), (5, 5)) == False
    assert movimento_cavalo(tabuleiro, (4, 4), (4, 4)) == False

def testar_mesma_cor():
    '''testa se está acertando a verificação das cores'''
    #brancas
    assert mesma_cor("♙", "♖") == True

    #pretas
    assert mesma_cor("♟", "♜") == True

    #cores diferentes
    assert mesma_cor("♙", "♟") == False

def testar_captura_permitida():
    '''testa se as capturas estão funcionando de acordo com
    capturar a peça de outra cor e sem capturar espaços vazios como peao'''
    tabuleiro = criar_tabuleiro_vazio()

    tabuleiro[4][4] = "♙"
    tabuleiro[3][3] = "♟"

    assert captura_permitida(tabuleiro, (4, 4), (3, 3)) == True

    #peças da mesma cor
    tabuleiro[3][3] = "♖"

    assert captura_permitida(tabuleiro, (4, 4), (3, 3)) == False

    #destino vazio
    tabuleiro[3][3] = "."

    assert captura_permitida(tabuleiro, (4, 4), (3, 3)) == False

def testar_capturar_peca():
    '''assegura que as capturas estão funcionando corretamente
    e sem capturar peças da mesma cor, as mantendo no lugar'''
    tabuleiro = criar_tabuleiro_vazio()

    tabuleiro[4][4] = "♙"
    tabuleiro[3][3] = "♟"

    resultado = capturar_peca(tabuleiro, (4, 4), (3, 3))

    assert resultado == True
    assert tabuleiro[3][3] == "♙"
    assert tabuleiro[4][4] == "."

    #captura não permitida
    tabuleiro = criar_tabuleiro_vazio()

    tabuleiro[4][4] = "♙"
    tabuleiro[3][3] = "♖"

    resultado = capturar_peca(tabuleiro, (4, 4), (3, 3))

    assert resultado == False
    assert tabuleiro[4][4] == "♙"
    assert tabuleiro[3][3] == "♖"


#testes das tarefas do integrante 4

def test_movimento_peao():
    '''testa se os peoes se movimentam corretamente de
    acordo com sua cor'''
    tabuleiro = criar_tabuleiro_vazio()

    # branco
    tabuleiro[6][0] = "♙"

    assert movimento_peao(tabuleiro, (6, 0), (5, 0)) == True
    assert movimento_peao(tabuleiro, (6, 0), (4, 0)) == True
    assert movimento_peao(tabuleiro, (5, 0), (3, 0)) == False

    # preto
    tabuleiro = criar_tabuleiro_vazio()
    tabuleiro[1][0] = "♟"

    assert movimento_peao(tabuleiro, (1, 0), (2, 0)) == True
    assert movimento_peao(tabuleiro, (1, 0), (3, 0)) == True
    assert movimento_peao(tabuleiro, (2, 0), (4, 0)) == False


def test_controlar_turno():
    '''Testa se a peça sendo movida é da cor do turno'''
    assert controlar_turno("brancas", "♙") == True
    assert controlar_turno("pretas", "♟") == True

    assert controlar_turno("brancas", "♟") == False
    assert controlar_turno("pretas", "♙") == False

    assert controlar_turno("invalido", "♙") == False

def test_trocar_turno():
    '''testa se os turnos estão trocando corretamente'''
    assert trocar_turno("brancas") == "pretas"
    assert trocar_turno("pretas") == "brancas"

#legenda dos testes e sua execução

def executar_teste(nome, funcao):
    try:
        funcao()
        print("Sucesso:", nome) #todos os assert do grupo passou

    except AssertionError:
        print("Falha:", nome) #resultado diferente do esperado

    except Exception as erro:
        print("Erro: ", nome, "-", erro) #erro na execução, como função inexistente

#execução

if __name__ == "__main__":
    # cria uma lista para executar os testes
    testes = [
        ("Criar tabuleiro", testar_criar_tabuleiro),
        ("Mostrar tabuleiro", testar_mostrar_tabuleiro),
        ("Posição válida", testar_posicao_valida),
        ("Mover peça", testar_mover_peca),

        ("Caminho livre", testar_caminho_livre),
        ("Movimento da torre", testar_movimento_torre),
        ("Movimento do bispo", testar_movimento_bispo),
        ("Movimento da dama", testar_movimento_dama),

        ("Movimento do rei", testar_movimento_rei),
        ("Movimento do cavalo", testar_movimento_cavalo),
        ("Mesma cor", testar_mesma_cor),
        ("Captura permitida", testar_captura_permitida),
        ("Capturar peça", testar_capturar_peca),

        ("Movimento do peão", testar_movimento_peao),

        ("Controle de turno", testar_controlar_turno),
        ("Troca de turno", testar_trocar_turno)
    ]

    for nome, funcao in testes:
        executar_teste(nome, funcao)

    print("\nTestes executados")
