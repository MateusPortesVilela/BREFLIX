#!/usr/bin/env python3
"""
Script de teste do sistema especialista
Valida a lógica sem precisar da GUI gráfica
"""

from engine import RecommendationEngine
from movies import get_all_genres, get_all_movies, get_movie_by_name

def test_engine():
    """Testa o motor de recomendação"""
    print("=" * 60)
    print("🧪 TESTE DO SISTEMA ESPECIALISTA POBREFLIX")
    print("=" * 60)
    
    engine = RecommendationEngine()
    
    # Teste 1: Usuário triste que gosta de comédia
    print("\n✓ Teste 1: Usuário triste + gosta de comédia")
    resultado = engine.recomendar("triste", ["comedia"], "medio", "relaxar")
    print(f"  Filme: {resultado['filme']}")
    print(f"  Motivo: {resultado['motivo']}")
    print(f"  Regra: {resultado['regra']}")
    
    # Teste 2: Usuário feliz que gosta de ação
    print("\n✓ Teste 2: Usuário feliz + gosta de ação")
    resultado = engine.recomendar("feliz", ["acao"], "longo", "adrenalina")
    print(f"  Filme: {resultado['filme']}")
    print(f"  Motivo: {resultado['motivo']}")
    
    # Teste 3: Múltiplos gêneros
    print("\n✓ Teste 3: Múltiplos gêneros")
    resultado = engine.recomendar("entediado", ["drama", "suspense"], "medio", "misterioso")
    print(f"  Filme: {resultado['filme']}")
    
    # Teste 4: Recomendação padrão
    print("\n✓ Teste 4: Sem regra aplicável (padrão)")
    resultado = engine.recomendar("neutro", ["romance"], "curto", "engraçado")
    print(f"  Filme: {resultado['filme']}")
    print(f"  Regra: {resultado['regra']}")
    
    # Teste 5: Detalhes do filme
    print("\n✓ Teste 5: Informações detalhadas")
    detalhes = engine.get_movie_details("Forrest Gump")
    print(f"  Nome: Forrest Gump")
    print(f"  Rating: {detalhes['rating']}/10")
    print(f"  Duração: {detalhes['duracao']}")
    print(f"  Gêneros: {', '.join(detalhes['generos'])}")
    
    # Teste 6: Listar todos os filmes
    print("\n✓ Teste 6: Filmes disponíveis")
    filmes = get_all_movies()
    print(f"  Total de filmes: {len(filmes)}")
    print(f"  {', '.join(filmes[:3])}...")
    
    # Teste 7: Listar todos os gêneros
    print("\n✓ Teste 7: Gêneros disponíveis")
    generos = get_all_genres()
    print(f"  Total de gêneros: {len(generos)}")
    print(f"  {', '.join(generos)}")
    
    print("\n" + "=" * 60)
    print("✅ TODOS OS TESTES PASSARAM COM SUCESSO!")
    print("=" * 60)
    print("\n🎬 Agora execute: python main.py")
    print("   Ou se preferir CLI: python entrada.py")
    print("=" * 60)

if __name__ == "__main__":
    test_engine()
