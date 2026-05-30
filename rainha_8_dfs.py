"""
Solução para o Problema das 8 Rainhas usando Busca em Profundidade (DFS)
Conta o número de nós visitados durante a busca
"""

class ProblemaOitoRainhas:
    """Classe para resolver o problema das 8 rainhas com DFS"""
    
    def __init__(self):
        self.tamanho = 8
        self.nos_criados = 0
        self.solucao = None
    
    def eh_valido(self, tabuleiro, linha, coluna):
        """
        Verifica se é seguro colocar uma rainha na posição (linha, coluna)
        
        Args:
            tabuleiro: Lista representando o tabuleiro (índice = coluna, valor = linha)
            linha: Linha onde deseja colocar a rainha
            coluna: Coluna onde deseja colocar a rainha
        
        Returns:
            True se é seguro colocar a rainha, False caso contrário
        """
        # Verifica conflitos com todas as rainhas ja posicionadas.
        # Isso e essencial quando o tabuleiro inicial tem rainhas em colunas futuras.
        for col, lin in enumerate(tabuleiro):
            if col == coluna or lin == -1:
                continue

            if lin == linha:
                return False

            if abs(lin - linha) == abs(col - coluna):
                return False
        
        return True
    
    def validar_tabuleiro_inicial(self, tabuleiro):
        """
        Valida se o tabuleiro inicial não tem rainhas em ataque
        
        Args:
            tabuleiro: Tabuleiro com posições iniciais (-1 = vazio)
        
        Returns:
            True se o tabuleiro é válido, False caso contrário
        """
        if len(tabuleiro) != self.tamanho:
            return False

        for linha in tabuleiro:
            if linha != -1 and (linha < 0 or linha >= self.tamanho):
                return False

        rainhas = [(i, tabuleiro[i]) for i in range(self.tamanho) if tabuleiro[i] != -1]
        
        # Verifica se há duas rainhas na mesma linha
        linhas = [r[1] for r in rainhas]
        if len(linhas) != len(set(linhas)):
            return False
        
        # Verifica diagonais
        for i, (col1, lin1) in enumerate(rainhas):
            for col2, lin2 in rainhas[i+1:]:
                if abs(lin1 - lin2) == abs(col1 - col2):
                    return False
        
        return True
    
    def dfs(self, tabuleiro, coluna):
        """
        Busca em Profundidade para resolver o problema das 8 rainhas
        
        Args:
            tabuleiro: Lista representando o tabuleiro (índice = coluna, valor = linha)
            coluna: Coluna atual para tentar colocar uma rainha
        
        Returns:
            True se encontrou uma solução, False caso contrário
        """
        self.nos_criados += 1
        
        # Caso base: todas as colunas foram preenchidas
        if coluna == self.tamanho:
            return True
        
        # Se a coluna já tem uma rainha (do tabuleiro inicial), passa para a próxima coluna
        if tabuleiro[coluna] != -1:
            return self.dfs(tabuleiro, coluna + 1)
        
        # Tenta colocar uma rainha em cada linha da coluna atual
        for linha in range(self.tamanho):
            if self.eh_valido(tabuleiro, linha, coluna):
                tabuleiro[coluna] = linha
                
                if self.dfs(tabuleiro, coluna + 1):
                    return True
                
                # Backtracking
                tabuleiro[coluna] = -1
        
        return False
    
    def resolver(self, tabuleiro_inicial=None):
        """
        Resolve o problema das 8 rainhas
        
        Args:
            tabuleiro_inicial: Tabuleiro com posições iniciais (-1 = vazio)
        
        Returns:
            Tupla (tabuleiro_solucao, numero_nos) ou (None, numero_nos) se não houver solução
        """
        # Se não houver tabuleiro inicial, cria um vazio
        if tabuleiro_inicial is None:
            tabuleiro = [-1] * self.tamanho
        else:
            tabuleiro = tabuleiro_inicial.copy()
            
            # Valida o tabuleiro inicial
            if not self.validar_tabuleiro_inicial(tabuleiro):
                print("Erro: Tabuleiro inicial inválido (tem rainhas em ataque)")
                return None, 0
        
        # Reseta o contador de nós
        self.nos_criados = 0
        
        # Executa a busca em profundidade
        if self.dfs(tabuleiro, 0):
            self.solucao = tabuleiro.copy()
            return tabuleiro, self.nos_criados
        
        return None, self.nos_criados
    
    def exibir_tabuleiro(self, tabuleiro):
        """
        Exibe o tabuleiro de forma visual
        
        Args:
            tabuleiro: Tabuleiro a ser exibido (índice = coluna, valor = linha)
        """
        print("\nTabuleiro:")
        print("  0 1 2 3 4 5 6 7")
        for linha in range(self.tamanho):
            linha_str = f"{linha}|"
            for coluna in range(self.tamanho):
                if tabuleiro[coluna] == linha:
                    linha_str += "♛|"
                else:
                    linha_str += " |"
            print(linha_str)
        print()
    
    def exibir_solucao_matriz(self, tabuleiro):
        """
        Exibe a solução em forma de matriz
        
        Args:
            tabuleiro: Tabuleiro a ser exibido (índice = coluna, valor = linha)
        """
        print("\nMatriz da solução (1 = rainha, 0 = vazio):")
        matriz = [[0] * self.tamanho for _ in range(self.tamanho)]
        for coluna in range(self.tamanho):
            matriz[tabuleiro[coluna]][coluna] = 1
        
        print("  0 1 2 3 4 5 6 7")
        for i, linha in enumerate(matriz):
            print(f"{i}|" + "|".join(str(x) for x in linha) + "|")
        print()


def testar_problema_rainhas():
    """Executa testes com diferentes configurações de tabuleiros"""

    print("=" * 60)
    print("FORMULACAO DO PROBLEMA")
    print("=" * 60)
    print("Estado: vetor de 8 posicoes, onde indice = coluna e valor = linha.")
    print("Estado inicial: tabuleiro vazio ou com rainhas pre-colocadas sem ataque.")
    print("Acoes: colocar uma rainha valida na proxima coluna vazia.")
    print("Teste objetivo: 8 rainhas no tabuleiro sem ataque em linha, coluna ou diagonal.")
    print("Algoritmo: busca em profundidade (DFS) com backtracking.\n")

    def montar_tabuleiro(posicoes):
        tabuleiro = [-1] * 8
        for coluna, linha in posicoes:
            tabuleiro[coluna] = linha
        return tabuleiro

    testes = [
        ("TESTE 1: TABULEIRO VAZIO", None),
        ("TESTE 2: TABULEIRO COM 1 RAINHA (Coluna 0, Linha 0)",
         montar_tabuleiro([(0, 0)])),
        ("TESTE 3: TABULEIRO COM 2 RAINHAS (Coluna 0-Linha 0, Coluna 1-Linha 4)",
         montar_tabuleiro([(0, 0), (1, 4)])),
        ("TESTE 4: TABULEIRO COM 3 RAINHAS (Coluna 0-Linha 0, Coluna 1-Linha 4, Coluna 2-Linha 7)",
         montar_tabuleiro([(0, 0), (1, 4), (2, 7)])),
    ]

    resultados = []
    for titulo, tabuleiro_inicial in testes:
        print("\n" + "=" * 60)
        print(titulo)
        print("=" * 60)

        solver = ProblemaOitoRainhas()
        if tabuleiro_inicial is not None:
            print("Tabuleiro inicial:")
            solver.exibir_tabuleiro(tabuleiro_inicial)

        solucao, nos = solver.resolver(tabuleiro_inicial)
        resultados.append((titulo.replace("TESTE ", "").split(": ", 1)[1], nos, solucao))

        if solucao:
            print("✓ Solução encontrada!")
            print(f"Número de nós criados: {nos}")
            print(f"Representação: {solucao}")
            solver.exibir_tabuleiro(solucao)
            solver.exibir_solucao_matriz(solucao)
        else:
            print(f"✗ Nenhuma solução encontrada após {nos} nós")
    
    # Resumo comparativo
    print("\n" + "=" * 60)
    print("RESUMO COMPARATIVO")
    print("=" * 60)
    
    print(f"{'Configuração':<35} {'Nós Criados':>15} {'Solução':>10}")
    print("-" * 64)
    for nome, nos, solucao in resultados:
        status = "Sim" if solucao else "Não"
        print(f"{nome:<35} {nos:>15} {status:>10}")


if __name__ == "__main__":
    testar_problema_rainhas()
