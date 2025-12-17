# Sistema Especialista simples para recomendação de filmes

def recomendar_filme(estado, generos, tempo, experiencia):
    # Regras de produção

    # Regra 1: Usuário triste + gosta de comédia → Filme leve
    if estado == "triste" and "comedia" in generos:
        return "Recomendação: 'Divertida Mente' - Uma comédia leve e motivadora."

    # Regra 2: Usuário feliz + gosta de ação → Filme energético
    if estado == "feliz" and "acao" in generos:
        return "Recomendação: 'Velozes e Furiosos' - Ação intensa e divertida."

    # Regra 3: Entediado + quer algo misterioso → Suspense
    if estado == "entediado" and experiencia == "misterioso":
        return "Recomendação: 'Ilha do Medo' - Suspense cheio de reviravoltas."

    # Regra 4: Estressado + quer relaxar → Algo leve
    # Regra 5: Gosta de animação e tem pouco tempo
    if estado == "estressado" and experiencia == "relaxar":
        return "Recomendação: 'A Vida Secreta de Walter Mitty' - Tranquilo e inspirador."

    if "animacao" in generos and tempo == "curto":
        return "Recomendação: 'Os Incríveis' - Curto, divertido e envolvente."

    # Regra padrão (fallback)
    return "Nenhuma regra encontrada. Recomendo tentar 'Forrest Gump', ótimo para qualquer momento."

# ------------------------------
# Entrada de dados do usuário
# ------------------------------

print("=== Sistema Especialista de Recomendação de Filmes ===")

estado = input("Como você está se sentindo? (feliz/triste/entediado/estressado/neutro): ").lower()

print("\nEscolha seus gêneros favoritos (separe por vírgula):")
print("acao, comedia, drama, terror, suspense, animacao, romance")
generos = input("Gêneros: ").lower().replace(" ", "").split(",")

tempo = input("\nQuanto tempo você tem? (curto/medio/longo): ").lower()

print("\nTipo de experiência desejada:")
print("relaxar / profundo / adrenalina / engraçado / misterioso")
experiencia = input("Escolha: ").lower()

# Processamento
resultado = recomendar_filme(estado, generos, tempo, experiencia)

# Saída
print("\n" + resultado)
