# 🎬 Pobreflix IDE - Guia Completo

## O que foi criado?

Uma **IDE completa** para o projeto Pobreflix com:

### 1. 🖥️ Interface Gráfica (GUI) Moderna
- Interface dark theme profissional
- Componentes interativos (radio buttons, checkboxes)
- Display de resultados detalhado
- Validação de entradas

### 2. 🧠 Sistema Especialista Refatorado
- Código modular e bem organizado
- 7 regras de produção para recomendações
- Engine testável e extensível

### 3. 💾 Base de Dados Estruturada
- 10 filmes com informações completas
- 11 gêneros disponíveis
- Sistema de ratings e durações

### 4. 🛠️ Ferramentas de Desenvolvimento
- Testes automáticos (`test.py`)
- Configuração do VS Code
- Launch configs para debug
- Tasks para automatização

## 📁 Estrutura do Projeto

```
BREFLIX/
├── .vscode/
│   ├── settings.json          # Configurações do VS Code
│   ├── launch.json            # Configurações de debug
│   └── tasks.json             # Tarefas automáticas
├── PythonProject/
│   ├── main.py                # 🚀 Ponto de entrada da GUI
│   ├── gui.py                 # 🖥️ Interface gráfica (tkinter)
│   ├── engine.py              # 🧠 Sistema especialista
│   ├── movies.py              # 💾 Base de dados
│   ├── entrada.py             # 📝 Versão CLI original
│   ├── test.py                # 🧪 Testes
│   ├── requirements.txt        # 📦 Dependências
│   └── README_GUI.md           # 📖 Documentação
├── run.sh                     # 🚀 Script de execução
└── README.md                  # 📋 Documentação geral
```

## 🚀 Como Usar

### Opção 1: GUI Gráfica (Recomendado)
```bash
cd PythonProject
python main.py
```

### Opção 2: CLI Terminal
```bash
cd PythonProject
python entrada.py
```

### Opção 3: Executar Testes
```bash
cd PythonProject
python test.py
```

## 🎯 No VS Code

### Via Debug
1. Abra o Debug (Ctrl+Shift+D)
2. Selecione uma das configurações:
   - "Pobreflix - GUI"
   - "Pobreflix - CLI"
   - "Pobreflix - Testes"
3. Clique em Play

### Via Tasks
1. Abra o Command Palette (Ctrl+Shift+P)
2. Digite "Run Task"
3. Selecione a tarefa desejada

### Via Terminal
```bash
# Terminal integrado do VS Code
cd PythonProject
python main.py
```

## 🔧 Configurações do VS Code

Arquivo `.vscode/settings.json` inclui:
- ✅ Python linting
- ✅ Auto-format ao salvar
- ✅ Rulers para código limpo
- ✅ Exclusão de arquivos desnecessários

## 📊 Estrutura do Código

### gui.py - Interface Gráfica
```python
class PobreflixGUI:
    - setup_styles()         # Configura temas
    - create_interface()     # Cria componentes
    - add_section()          # Adiciona seções
    - add_genres_section()   # Adiciona gêneros
    - recomendar()           # Processa recomendação
```

### engine.py - Sistema Especialista
```python
class RecommendationEngine:
    - recomendar()           # Aplica regras
    - _regra_*()             # 7 regras de produção
    - get_movie_details()    # Retorna info do filme
```

### movies.py - Base de Dados
```python
MOVIES_DATABASE = {
    "Nome": {
        "generos": [...],
        "rating": 8.5,
        "duracao": "120 min",
        "sinopse": "..."
    }
}
```

## 🧪 Testes

O arquivo `test.py` valida:
- ✅ Lógica das regras especialistas
- ✅ Aplicação correta de gêneros
- ✅ Dados da base de filmes
- ✅ Métodos de consulta

Execute com:
```bash
python test.py
```

## 💡 Extensões Possíveis

### 1. Adicionar Novo Filme
```python
# Em movies.py
"Novo Filme": {
    "generos": ["genero1", "genero2"],
    "rating": 8.0,
    "duracao": "120 min",
    "sinopse": "Descrição..."
}
```

### 2. Adicionar Nova Regra
```python
# Em engine.py
def _regra_nova(self, estado, generos, tempo, experiencia):
    if condicao:
        return {"filme": "...", "motivo": "...", "regra": "..."}
    return None

# Depois adicionar em self.regras
```

### 3. Melhorar GUI
- Adicionar imagens dos filmes
- Mostrar trailer
- Salvar histórico de recomendações
- Temas personalizáveis
- API de recomendações

### 4. Integrar com APIs
- TheMovieDB API
- OMDB API
- Rotten Tomatoes

## 📚 Dependências

- **tkinter**: Interface gráfica (incluído no Python)
- **Pillow**: Processamento de imagens (opcional)

## 🎓 Aprendizados

Este projeto demonstra:
- ✅ Sistemas Especialistas com Regras
- ✅ Interface Gráfica com tkinter
- ✅ Arquitetura Modular
- ✅ Testes Unitários
- ✅ Configuração de IDEs
- ✅ Boas Práticas de Código

## 📖 Arquivos Importantes

| Arquivo | Descrição |
|---------|-----------|
| `main.py` | Entrada principal - GUI |
| `gui.py` | Interface gráfica completa |
| `engine.py` | Lógica do sistema especialista |
| `movies.py` | Base de dados de filmes |
| `test.py` | Testes e validação |
| `.vscode/launch.json` | Configuração de debug |
| `.vscode/tasks.json` | Tarefas automáticas |

## 🆘 Troubleshooting

### "ModuleNotFoundError: No module named 'tkinter'"
```bash
# Linux
sudo apt-get install python3-tk

# macOS
brew install python-tk

# Windows
Re-instalar Python marcando tkinter
```

### "No module named 'PIL'"
```bash
pip install Pillow
```

### A GUI não abre
Certifique-se de ter um display disponível ou use SSH com X11 forwarding.

---

**Parabéns! 🎉 Seu projeto Pobreflix agora é uma IDE completa e profissional!**
