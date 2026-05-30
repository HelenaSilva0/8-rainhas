"""
Exemplos avançados de uso da solução do Problema das 8 Rainhas
Demonstra customizações e usos alternativos do solver
"""

from rainha_8_dfs import ProblemaOitoRainhas


def exemplo_1_multiplas_solucoes():
    """Modifica o algoritmo para encontrar múltiplas soluções"""
    print("=" * 70)
    print("EXEMPLO 1: Encontrando as primeiras 3 soluções")
    print("=" * 70)
    
    class ProblemaMultiplosSolucoes(ProblemaOitoRainhas):
        """Variante que encontra múltiplas soluções"""
        
        def __init__(self):
            super().__init__()
            self.solucoes = []
            self.max_solucoes = 3
        
        def dfs_multiplo(self, tabuleiro, coluna):
            """DFS que continua procurando após encontrar uma solução"""
            self.nos_criados += 1
            
            # Se encontrou uma solução, salva e continua procurando
            if coluna == self.tamanho:
                self.solucoes.append(tabuleiro.copy())
                return len(self.solucoes) < self.max_solucoes
            
            if tabuleiro[coluna] != -1:
                return self.dfs_multiplo(tabuleiro, coluna + 1)
            
            for linha in range(self.tamanho):
                if self.eh_valido(tabuleiro, linha, coluna):
                    tabuleiro[coluna] = linha
                    
                    if not self.dfs_multiplo(tabuleiro, coluna + 1):
                        tabuleiro[coluna] = -1
                        return False
                    
                    tabuleiro[coluna] = -1
            
            return True
        
        def encontrar_multiplas(self, tabuleiro_inicial=None):
            """Encontra múltiplas soluções"""
            if tabuleiro_inicial is None:
                tabuleiro = [-1] * self.tamanho
            else:
                tabuleiro = tabuleiro_inicial.copy()
                if not self.validar_tabuleiro_inicial(tabuleiro):
                    print("Erro: Tabuleiro inicial inválido")
                    return [], 0
            
            self.nos_criados = 0
            self.solucoes = []
            self.dfs_multiplo(tabuleiro, 0)
            
            return self.solucoes, self.nos_criados
    
    solver = ProblemaMultiplosSolucoes()
    solucoes, nos = solver.encontrar_multiplas()
    
    print(f"Encontradas {len(solucoes)} solução(ões) em {nos} nós\n")
    
    for i, sol in enumerate(solucoes, 1):
        print(f"Solução {i}:")
        solver.exibir_tabuleiro(sol)


def exemplo_2_tabuleiro_customizado():
    """Exemplo com tabuleiro customizado"""
    print("\n" + "=" * 70)
    print("EXEMPLO 2: Tabuleiro com 4 rainhas em posições específicas")
    print("=" * 70)
    
    # Cria um tabuleiro com 4 rainhas estrategicamente posicionadas
    tabuleiro = [-1] * 8
    tabuleiro[1] = 4   # Coluna 1, Linha 4
    tabuleiro[3] = 0   # Coluna 3, Linha 0
    tabuleiro[5] = 7   # Coluna 5, Linha 7
    tabuleiro[7] = 2   # Coluna 7, Linha 2
    
    solver = ProblemaOitoRainhas()
    print("Tabuleiro inicial com 4 rainhas:")
    solver.exibir_tabuleiro(tabuleiro)
    
    solucao, nos = solver.resolver(tabuleiro)
    
    if solucao:
        print(f"✓ Solução encontrada em {nos} nós!")
        solver.exibir_tabuleiro(solucao)
    else:
        print(f"✗ Nenhuma solução encontrada após {nos} nós")


def exemplo_3_analise_profundidade():
    """Analisa a profundidade de busca para diferentes configurações"""
    print("\n" + "=" * 70)
    print("EXEMPLO 3: Análise de eficiência com diferentes números de rainhas")
    print("=" * 70)
    
    class AnalisadorProfundidade(ProblemaOitoRainhas):
        """Versão que rastreia profundidade"""
        
        def __init__(self):
            super().__init__()
            self.profundidade_max = 0
        
        def dfs_com_profundidade(self, tabuleiro, coluna):
            """DFS que rastreia profundidade máxima"""
            self.nos_criados += 1
            self.profundidade_max = max(self.profundidade_max, coluna)
            
            if coluna == self.tamanho:
                return True
            
            if tabuleiro[coluna] != -1:
                return self.dfs_com_profundidade(tabuleiro, coluna + 1)
            
            for linha in range(self.tamanho):
                if self.eh_valido(tabuleiro, linha, coluna):
                    tabuleiro[coluna] = linha
                    
                    if self.dfs_com_profundidade(tabuleiro, coluna + 1):
                        return True
                    
                    tabuleiro[coluna] = -1
            
            return False
        
        def resolver_com_analise(self, tabuleiro_inicial=None):
            """Resolve e retorna análise"""
            if tabuleiro_inicial is None:
                tabuleiro = [-1] * self.tamanho
            else:
                tabuleiro = tabuleiro_inicial.copy()
                if not self.validar_tabuleiro_inicial(tabuleiro):
                    return None, 0, 0
            
            self.nos_criados = 0
            self.profundidade_max = 0
            self.dfs_com_profundidade(tabuleiro, 0)
            
            return tabuleiro, self.nos_criados, self.profundidade_max
    
    # Teste com diferentes configurações
    configuracoes = [
        ("0 rainhas", [-1]*8),
        ("2 rainhas", [-1]*8 or (lambda t: (t.__setitem__(0, 0), t.__setitem__(3, 5), t)[2])( [-1]*8)),
        ("4 rainhas", None)  # Será customizado abaixo
    ]
    
    # Ajusta configuração de 2 rainhas
    config_2 = [-1]*8
    config_2[0] = 0
    config_2[3] = 5
    
    # Ajusta configuração de 4 rainhas
    config_4 = [-1]*8
    config_4[0] = 0
    config_4[2] = 3
    config_4[4] = 6
    config_4[6] = 1
    
    configuracoes = [
        ("0 rainhas", [-1]*8),
        ("2 rainhas", config_2),
        ("4 rainhas", config_4),
    ]
    
    print(f"{'Configuração':<20} {'Nós Criados':>12} {'Profundidade':>15}")
    print("-" * 50)
    
    for nome, tabuleiro in configuracoes:
        solver = AnalisadorProfundidade()
        _, nos, prof = solver.resolver_com_analise(tabuleiro)
        print(f"{nome:<20} {nos:>12} {prof:>15}")


def exemplo_4_performance_teste():
    """Compara performance entre diferentes tamanhos de tabuleiro"""
    print("\n" + "=" * 70)
    print("EXEMPLO 4: Teste de Performance - N Rainhas em tabuleiro NxN")
    print("=" * 70)
    
    class ProblemaVariavelRainhas(ProblemaOitoRainhas):
        """Versão para N rainhas em tabuleiro NxN"""
        
        def __init__(self, tamanho):
            super().__init__()
            self.tamanho = tamanho
    
    print(f"{'Tamanho':>8} {'Rainhas':>10} {'Nós Criados':>15} {'Tempo (est)':>15}")
    print("-" * 50)
    
    for tamanho in [4, 5, 6, 7, 8]:
        solver = ProblemaVariavelRainhas(tamanho)
        tabuleiro = [-1] * tamanho
        _, nos = solver.resolver(tabuleiro)
        # Estimativa: ~5ms por nó em média
        tempo_est = nos * 0.005
        print(f"{tamanho:>8} {tamanho:>10} {nos:>15} {tempo_est:>14.2f}ms")


def exemplo_5_representacao_alternativa():
    """Mostra representações alternativas da solução"""
    print("\n" + "=" * 70)
    print("EXEMPLO 5: Diferentes representações da mesma solução")
    print("=" * 70)
    
    solver = ProblemaOitoRainhas()
    solucao, _ = solver.resolver()
    
    print("\n1. Representação por coluna (índice=coluna, valor=linha):")
    print(f"   {solucao}")
    
    print("\n2. Representação por posição (linha, coluna):")
    posicoes = [(solucao[col], col) for col in range(8)]
    for linha, coluna in posicoes:
        print(f"   Rainha em ({linha}, {coluna})", end="")
        if coluna < 7:
            print(", ", end="")
        else:
            print()
    
    print("\n3. Representação em matriz 8x8:")
    solver.exibir_solucao_matriz(solucao)
    
    print("4. Representação visual:")
    solver.exibir_tabuleiro(solucao)


if __name__ == "__main__":
    exemplo_1_multiplas_solucoes()
    exemplo_2_tabuleiro_customizado()
    exemplo_3_analise_profundidade()
    exemplo_4_performance_teste()
    exemplo_5_representacao_alternativa()
    
    print("\n" + "=" * 70)
    print("Exemplos concluídos!")
    print("=" * 70)
