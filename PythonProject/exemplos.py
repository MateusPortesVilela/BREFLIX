#!/usr/bin/env python3
"""
Exemplo de Uso da API do Pobreflix
Demonstra como usar o sistema programaticamente
"""

from engine import RecommendationEngine
from movies import get_all_movies, get_all_genres, get_movie_by_name

def exemplo_1_uso_simples():
    """Exemplo 1: Uso básico"""
    print("=" * 60)
    print("EXEMPLO 1: Uso Simples do Engine")
    print("=" * 60)
    
    engine = RecommendationEngine()
    
    # Seus parâmetros
    estado = "triste"
    generos = ["comedia", "animacao"]
    tempo = "medio"
    experiencia = "relaxar"
    
    # Obter recomendação
    resultado = engine.recomendar(estado, generos, tempo, experiencia)
    
    print(f"\nParâmetros:")
    print(f"  Estado: {estado}")
    print(f"  Gêneros: {', '.join(generos)}")
    print(f"  Tempo: {tempo}")
    print(f"  Experiência: {experiencia}")
    
    print(f"\nResultado:")
    print(f"  Filme: {resultado['filme']}")
    print(f"  Motivo: {resultado['motivo']}")
    print(f"  Regra: {resultado['regra']}")

def exemplo_2_detalhes():
    """Exemplo 2: Obter detalhes completos do filme"""
    print("\n" + "=" * 60)
    print("EXEMPLO 2: Detalhes Completos do Filme")
    print("=" * 60)
    
    engine = RecommendationEngine()
    
    # Obter recomendação
    resultado = engine.recomendar("feliz", ["acao"], "longo", "adrenalina")
    nome_filme = resultado['filme']
    
    # Obter detalhes
    detalhes = engine.get_movie_details(nome_filme)
    
    print(f"\nFilme: {nome_filme}")
    print(f"Sinopse: {detalhes['sinopse']}")
    print(f"Rating: {detalhes['rating']}/10 {'⭐' * int(detalhes['rating']/2)}")
    print(f"Duração: {detalhes['duracao']}")
    print(f"Gêneros: {', '.join(detalhes['generos'])}")

def exemplo_3_todos_filmes():
    """Exemplo 3: Listar todos os filmes"""
    print("\n" + "=" * 60)
    print("EXEMPLO 3: Todos os Filmes Disponíveis")
    print("=" * 60)
    
    filmes = get_all_movies()
    
    print(f"\nTotal: {len(filmes)} filmes\n")
    
    for i, filme in enumerate(filmes, 1):
        detalhes = get_movie_by_name(filme)
        print(f"{i}. {filme}")
        print(f"   ⭐ {detalhes['rating']}/10 | ⏱️  {detalhes['duracao']}")
        print()

def exemplo_4_generos():
    """Exemplo 4: Trabalhar com gêneros"""
    print("=" * 60)
    print("EXEMPLO 4: Gêneros Disponíveis")
    print("=" * 60)
    
    generos = get_all_genres()
    
    print(f"\nTotal: {len(generos)} gêneros\n")
    print("Gêneros:", ", ".join(generos))

def exemplo_5_multiplas_recomendacoes():
    """Exemplo 5: Múltiplas recomendações para diferentes situações"""
    print("\n" + "=" * 60)
    print("EXEMPLO 5: Recomendações para Diferentes Situações")
    print("=" * 60)
    
    engine = RecommendationEngine()
    
    cenarios = [
        {
            "nome": "Dia chuvoso e triste",
            "estado": "triste",
            "generos": ["comedia", "drama"],
            "tempo": "longo",
            "experiencia": "relaxar"
        },
        {
            "nome": "Final de semana animado",
            "estado": "feliz",
            "generos": ["acao", "aventura"],
            "tempo": "longo",
            "experiencia": "adrenalina"
        },
        {
            "nome": "Noite tranquila",
            "estado": "neutro",
            "generos": ["romance", "drama"],
            "tempo": "medio",
            "experiencia": "profundo"
        },
        {
            "nome": "Intervalo rápido",
            "estado": "entediado",
            "generos": ["animacao", "comedia"],
            "tempo": "curto",
            "experiencia": "engraçado"
        }
    ]
    
    for cenario in cenarios:
        resultado = engine.recomendar(
            cenario["estado"],
            cenario["generos"],
            cenario["tempo"],
            cenario["experiencia"]
        )
        
        print(f"\n📍 {cenario['nome']}")
        print(f"   → Recomendação: {resultado['filme']}")
        print(f"   → {resultado['motivo']}")

def exemplo_6_comparacao():
    """Exemplo 6: Comparar diferentes recomendações"""
    print("\n" + "=" * 60)
    print("EXEMPLO 6: Comparação de Recomendações")
    print("=" * 60)
    
    engine = RecommendationEngine()
    
    # Dois usuários, mesmos gêneros, diferentes estados
    print("\nMesmo Interesse: Gêneros ['drama', 'suspense']")
    print("Tempo: 'medio' | Experiência: 'profundo'\n")
    
    for estado in ["feliz", "triste", "estressado"]:
        resultado = engine.recomendar(
            estado,
            ["drama", "suspense"],
            "medio",
            "profundo"
        )
        print(f"  👤 Estado '{estado.upper()}': {resultado['filme']}")

if __name__ == "__main__":
    print("\n" + "🎬 " * 10)
    print("EXEMPLOS DE USO - POBREFLIX")
    print("🎬 " * 10 + "\n")
    
    exemplo_1_uso_simples()
    exemplo_2_detalhes()
    exemplo_3_todos_filmes()
    exemplo_4_generos()
    exemplo_5_multiplas_recomendacoes()
    exemplo_6_comparacao()
    
    print("\n" + "=" * 60)
    print("✅ EXEMPLOS CONCLUÍDOS!")
    print("=" * 60)
    print("\nPróximas etapas:")
    print("  → python main.py         (GUI gráfica)")
    print("  → python entrada.py      (CLI)")
    print("  → Abrir em VS Code para explorar o código")
    print("\n" + "=" * 60 + "\n")
