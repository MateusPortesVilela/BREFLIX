"""
POBREFLIX - Versão Web com Streamlit
Sistema Especialista de Recomendação de Filmes
"""

import streamlit as st
from engine import RecommendationEngine
from movies import get_all_genres, get_movie_by_name

# Configurações da página
st.set_page_config(
    page_title="🎬 Pobreflix",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# CSS customizado
st.markdown("""
    <style>
        :root {
            --primary-color: #1a1a2e;
            --secondary-color: #16213e;
            --accent-color: #e94560;
            --text-color: #eaeaea;
            --success-color: #00d4ff;
        }
        
        body {
            background-color: var(--primary-color);
            color: var(--text-color);
        }
        
        .main {
            background-color: var(--primary-color);
        }
        
        h1, h2, h3 {
            color: var(--accent-color);
        }
        
        .stButton>button {
            background-color: var(--accent-color);
            color: var(--primary-color);
            font-weight: bold;
            padding: 12px 24px;
            font-size: 16px;
            border-radius: 8px;
            border: none;
            width: 100%;
        }
        
        .stButton>button:hover {
            background-color: #ff5a6f;
        }
        
        .result-box {
            background-color: var(--secondary-color);
            padding: 20px;
            border-radius: 10px;
            border-left: 4px solid var(--success-color);
            margin-top: 20px;
        }
        
        .stSelectbox, .stMultiSelect, .stCheckbox, .stRadio {
            color: var(--text-color);
        }
    </style>
""", unsafe_allow_html=True)

# Inicializar engine
@st.cache_resource
def load_engine():
    return RecommendationEngine()

engine = load_engine()

# Header
st.markdown("# 🎬 POBREFLIX")
st.markdown("### Seu Assistente de Recomendação de Filmes")
st.markdown("---")

# Criar colunas para melhor layout
col1, col2 = st.columns([1, 1])

# Coluna 1: Inputs
with col1:
    st.markdown("## 😊 Suas Preferências")
    
    # Estado emocional
    estado = st.radio(
        "Como você está se sentindo?",
        ["feliz", "triste", "entediado", "estressado", "neutro"],
        horizontal=False
    )
    
    # Gêneros
    st.markdown("**🎭 Seus Gêneros Favoritos**")
    generos_disponiveis = get_all_genres()
    generos_selecionados = st.multiselect(
        "Selecione seus gêneros favoritos:",
        generos_disponiveis,
        label_visibility="collapsed"
    )
    
    # Tempo disponível
    tempo = st.select_slider(
        "⏱️ Quanto tempo você tem?",
        options=["curto", "medio", "longo"],
        value="medio"
    )
    
    # Experiência desejada
    experiencia = st.selectbox(
        "🎯 Tipo de Experiência Desejada",
        ["relaxar", "profundo", "adrenalina", "engraçado", "misterioso"]
    )

# Coluna 2: Resultado
with col2:
    st.markdown("## 🎥 Recomendação")
    
    # Botão para obter recomendação
    if st.button("🎬 OBTER RECOMENDAÇÃO", use_container_width=True):
        # Validações
        if not generos_selecionados:
            st.error("⚠️ Por favor, selecione pelo menos um gênero!")
        else:
            # Obter recomendação
            try:
                resultado = engine.recomendar(
                    estado=estado,
                    generos=generos_selecionados,
                    tempo=tempo,
                    experiencia=experiencia
                )
                
                # Exibir resultado
                st.markdown(
                    f"""
                    <div class="result-box">
                        <h3>✨ Recomendação para você:</h3>
                        <p>{resultado}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
                # Tentar obter detalhes do filme se aplicável
                if "Recomendação:" in resultado:
                    # Extrair nome do filme
                    partes = resultado.split("'")
                    if len(partes) >= 2:
                        filme_nome = partes[1]
                        st.success(f"🎬 Filme sugerido: **{filme_nome}**")
                
            except Exception as e:
                st.error(f"❌ Erro ao obter recomendação: {str(e)}")

# Footer
st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #888; font-size: 12px; padding: 20px;">
        <p>🎬 Pobreflix - Sistema Especialista de Recomendação de Filmes</p>
        <p>Desenvolvido com ❤️ usando Streamlit</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar - Info
st.sidebar.markdown("## ℹ️ Sobre")
st.sidebar.markdown("""
    **Pobreflix** é um sistema especialista que recomenda filmes
    baseado em:
    
    - 😊 Seu estado emocional
    - 🎭 Seus gêneros favoritos
    - ⏱️ Tempo disponível
    - 🎯 Tipo de experiência desejada
    
    Aproveite as recomendações personalizadas!
""")
