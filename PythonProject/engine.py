# Lógica do sistema especialista de recomendação

from movies import MOVIES_DATABASE

class RecommendationEngine:
    """Motor de recomendação baseado em regras"""
    
    def __init__(self):
        self.regras = [
            self._regra_triste_comedia,
            self._regra_feliz_acao,
            self._regra_entediado_misterioso,
            self._regra_estressado_relaxar,
            self._regra_animacao_curto,
            self._regra_profundo_drama,
            self._regra_adrenalina
        ]
    
    def recomendar(self, estado, generos, tempo, experiencia):
        """Executa todas as regras e retorna a melhor recomendação"""
        for regra in self.regras:
            resultado = regra(estado, generos, tempo, experiencia)
            if resultado:
                return resultado
        
        return self._recomendacao_padrao()
    
    def _regra_triste_comedia(self, estado, generos, tempo, experiencia):
        """Usuário triste + gosta de comédia → Filme leve"""
        if estado == "triste" and "comedia" in generos:
            return {
                "filme": "Divertida Mente",
                "motivo": "Uma comédia leve que vai animar seu dia",
                "regra": "Triste + Comédia = Alegria!"
            }
        return None
    
    def _regra_feliz_acao(self, estado, generos, tempo, experiencia):
        """Usuário feliz + gosta de ação → Filme energético"""
        if estado == "feliz" and "acao" in generos:
            return {
                "filme": "Velozes e Furiosos",
                "motivo": "Ação intensa que vai manter seu entusiasmo",
                "regra": "Feliz + Ação = Adrenalina!"
            }
        return None
    
    def _regra_entediado_misterioso(self, estado, generos, tempo, experiencia):
        """Entediado + quer algo misterioso → Suspense"""
        if estado == "entediado" and experiencia == "misterioso":
            return {
                "filme": "Ilha do Medo",
                "motivo": "Suspense repleto de reviravoltas que vai prender sua atenção",
                "regra": "Entediado + Misterioso = Tensão!"
            }
        return None
    
    def _regra_estressado_relaxar(self, estado, generos, tempo, experiencia):
        """Estressado + quer relaxar → Algo tranquilo e inspirador"""
        if estado == "estressado" and experiencia == "relaxar":
            return {
                "filme": "A Vida Secreta de Walter Mitty",
                "motivo": "Uma história tranquila e inspiradora para desestressar",
                "regra": "Estressado + Relaxar = Serenidade!"
            }
        return None
    
    def _regra_animacao_curto(self, estado, generos, tempo, experiencia):
        """Animação + tempo curto → Filme curto e envolvente"""
        if "animacao" in generos and tempo == "curto":
            return {
                "filme": "Os Incríveis",
                "motivo": "Animação divertida em tempo hábil",
                "regra": "Animação + Tempo Curto = Perfeito!"
            }
        return None
    
    def _regra_profundo_drama(self, estado, generos, tempo, experiencia):
        """Quer algo profundo + drama → Um clássico"""
        if experiencia == "profundo" and ("drama" in generos or "thriller" in generos):
            return {
                "filme": "Forrest Gump",
                "motivo": "Uma obra-prima que toca o coração",
                "regra": "Profundo + Drama = Transformação!"
            }
        return None
    
    def _regra_adrenalina(self, estado, generos, tempo, experiencia):
        """Quer adrenalina + ficção científica"""
        if experiencia == "adrenalina" and "ficção científica" in generos:
            return {
                "filme": "Inception",
                "motivo": "Ficção científica com ação de tirar o fôlego",
                "regra": "Adrenalina + Ficção = Explosão!"
            }
        return None
    
    def _recomendacao_padrao(self):
        """Recomendação padrão quando nenhuma regra se aplica"""
        return {
            "filme": "Forrest Gump",
            "motivo": "Um clássico excepcional para qualquer momento",
            "regra": "Recomendação Padrão"
        }
    
    def get_movie_details(self, nome_filme):
        """Retorna detalhes do filme recomendado"""
        return MOVIES_DATABASE.get(nome_filme)
