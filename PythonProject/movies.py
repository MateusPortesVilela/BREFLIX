# Base de dados de filmes com informações detalhadas

MOVIES_DATABASE = {
    "Divertida Mente": {
        "generos": ["comedia", "animacao", "drama"],
        "rating": 8.0,
        "duracao": "96 min",
        "sinopse": "Uma comédia animada que explora as emoções de uma menina."
    },
    "Velozes e Furiosos": {
        "generos": ["acao", "thriller"],
        "rating": 7.0,
        "duracao": "147 min",
        "sinopse": "Ação intensa com cenas de carros incríveis."
    },
    "Ilha do Medo": {
        "generos": ["suspense", "drama", "thriller"],
        "rating": 8.2,
        "duracao": "128 min",
        "sinopse": "Um suspense psicológico repleto de reviravoltas."
    },
    "A Vida Secreta de Walter Mitty": {
        "generos": ["drama", "comedia", "aventura"],
        "rating": 7.3,
        "duracao": "120 min",
        "sinopse": "Uma história inspiradora sobre seguir seus sonhos."
    },
    "Os Incríveis": {
        "generos": ["animacao", "acao", "aventura"],
        "rating": 8.0,
        "duracao": "115 min",
        "sinopse": "Família de super-heróis em missões emocionantes."
    },
    "Forrest Gump": {
        "generos": ["drama", "romance"],
        "rating": 8.8,
        "duracao": "142 min",
        "sinopse": "A extraordinária vida de um homem comum."
    },
    "Coringa": {
        "generos": ["drama", "thriller", "crime"],
        "rating": 8.4,
        "duracao": "122 min",
        "sinopse": "Uma história perturbadora do vilão mais icônico."
    },
    "Inception": {
        "generos": ["ficção científica", "acao", "thriller"],
        "rating": 8.8,
        "duracao": "148 min",
        "sinopse": "Um roubo dentro dos sonhos. Visualmente deslumbrante."
    },
    "Titanic": {
        "generos": ["romance", "drama", "desastre"],
        "rating": 7.8,
        "duracao": "194 min",
        "sinopse": "Amor no navio condenado. Um clássico atemporal."
    },
    "O Rei Leão": {
        "generos": ["animacao", "aventura", "drama"],
        "rating": 8.5,
        "duracao": "118 min",
        "sinopse": "Uma odisseia épica na savana africana."
    }
}

def get_movie_by_name(name):
    """Retorna informações de um filme pelo nome"""
    return MOVIES_DATABASE.get(name)

def get_all_movies():
    """Retorna lista de todos os filmes"""
    return list(MOVIES_DATABASE.keys())

def get_all_genres():
    """Retorna lista de todos os gêneros únicos"""
    genres = set()
    for movie_info in MOVIES_DATABASE.values():
        genres.update(movie_info["generos"])
    return sorted(list(genres))
