import random
import os
import time

def limpar_tela():
    """Limpa o terminal para uma melhor visualização do jogo."""
    # 'nt' é para Windows, o resto (Linux, macOS) usa 'posix'
    os.system('cls' if os.name == 'nt' else 'clear')

def exibir_tabuleiro(tabuleiro):
    """Exibe o tabuleiro do jogo no formato 3x3."""
    limpar_tela()
    print("=== JOGO DA VELHA ===")
    print("")
    print(f" {tabuleiro[0]} | {tabuleiro[1]} | {tabuleiro[2]} ")
    print("---|---|---")
    print(f" {tabuleiro[3]} | {tabuleiro[4]} | {tabuleiro[5]} ")
    print("---|---|---")
    print(f" {tabuleiro[6]} | {tabuleiro[7]} | {tabuleiro[8]} ")
    print("")

def exibir_tabuleiro_referencia():
    """Mostra um tabuleiro com as posições numeradas para guiar o jogador."""
    print("Use os números a seguir para escolher sua posição:")
    print(" 1 | 2 | 3 ")
    print("---|---|---")
    print(" 4 | 5 | 6 ")
    print("---|---|---")
    print(" 7 | 8 | 9 ")
    print("-" * 20)

def sortear_moeda():
    """Decide aleatoriamente qual jogador ('X' ou 'O') começa."""
    print("Sorteando quem começa...")
    time.sleep(1.5) # Pausa para dar um efeito dramático
    if random.randint(0, 1) == 0:
        print("Jogador 'X' começa!")
        return 'X'
    else:
        print("Jogador 'O' começa!")
        return 'O'

def verificar_vencedor(tabuleiro, jogador):
    """Verifica todas as condições de vitória para um determinado jogador."""
    # Linhas
    if (tabuleiro[0] == jogador and tabuleiro[1] == jogador and tabuleiro[2] == jogador) or \
       (tabuleiro[3] == jogador and tabuleiro[4] == jogador and tabuleiro[5] == jogador) or \
       (tabuleiro[6] == jogador and tabuleiro[7] == jogador and tabuleiro[8] == jogador):
        return True
    # Colunas
    if (tabuleiro[0] == jogador and tabuleiro[3] == jogador and tabuleiro[6] == jogador) or \
       (tabuleiro[1] == jogador and tabuleiro[4] == jogador and tabuleiro[7] == jogador) or \
       (tabuleiro[2] == jogador and tabuleiro[5] == jogador and tabuleiro[8] == jogador):
        return True
    # Diagonais
    if (tabuleiro[0] == jogador and tabuleiro[4] == jogador and tabuleiro[8] == jogador) or \
       (tabuleiro[2] == jogador and tabuleiro[4] == jogador and tabuleiro[6] == jogador):
        return True
    return False

def tabuleiro_cheio(tabuleiro):
    """Verifica se o tabuleiro está completamente preenchido."""
    return ' ' not in tabuleiro

def obter_jogada_jogador(tabuleiro, jogador_atual):
    """Solicita e valida a jogada do usuário."""
    while True:
        try:
            posicao = int(input(f"Jogador '{jogador_atual}', escolha sua posição (1-9): "))
            if 1 <= posicao <= 9:
                if tabuleiro[posicao - 1] == ' ':
                    return posicao - 1 # Retorna o índice da lista (0-8)
                else:
                    print("Erro: Esta posição já está ocupada. Tente outra.")
            else:
                print("Erro: Posição inválida. Escolha um número entre 1 e 9.")
        except ValueError:
            print("Erro: Entrada inválida. Por favor, digite um número.")

def exibir_placar(placar):
    """Mostra o placar atual do jogo."""
    print("--- PLACAR ---")
    print(f"Vitórias 'X': {placar['X']}")
    print(f"Vitórias 'O': {placar['O']}")
    print(f"Empates: {placar['Empates']}")
    print("-" * 14)


def jogar_partida():
    """Executa uma única partida do Jogo da Velha."""
    tabuleiro = [' '] * 9
    jogador_atual = sortear_moeda()
    time.sleep(1.5) # Pausa para o jogador ler quem começa
    
    while True:
        exibir_tabuleiro(tabuleiro)
        exibir_tabuleiro_referencia()
        
        # Obter jogada
        indice_jogada = obter_jogada_jogador(tabuleiro, jogador_atual)
        tabuleiro[indice_jogada] = jogador_atual
        
        # Verificar vencedor
        if verificar_vencedor(tabuleiro, jogador_atual):
            exibir_tabuleiro(tabuleiro)
            print(f"Parabéns! O jogador '{jogador_atual}' venceu a partida!")
            return jogador_atual # Retorna o vencedor
            
        # Verificar empate
        if tabuleiro_cheio(tabuleiro):
            exibir_tabuleiro(tabuleiro)
            print("A partida terminou em empate!")
            return 'Empate' # Retorna o status de empate
            
        # Trocar de jogador
        jogador_atual = 'O' if jogador_atual == 'X' else 'X'

def main():
    """Função principal que gerencia o jogo e as partidas."""
    placar = {'X': 0, 'O': 0, 'Empates': 0}
    
    while True:
        resultado = jogar_partida()
        
        # Atualizar placar
        if resultado == 'X':
            placar['X'] += 1
        elif resultado == 'O':
            placar['O'] += 1
        else:
            placar['Empates'] += 1
            
        print("\n")
        exibir_placar(placar)
        
        # Perguntar se quer jogar novamente
        jogar_novamente = input("Deseja jogar outra partida? (s/n): ").lower().strip()
        if jogar_novamente != 's':
            break
            
    print("\nObrigado por jogar! Até a próxima.")

# Garante que o jogo só inicie quando o script for executado diretamente
if __name__ == "__main__":
    main()