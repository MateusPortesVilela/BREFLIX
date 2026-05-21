# 🎬 Pobreflix - IDE Gráfica

## Sobre o Projeto

Pobreflix é um **sistema especialista inteligente** que recomenda filmes baseado em:
- 😊 Seu estado emocional
- 🎭 Seus gêneros favoritos
- ⏱️ Tempo disponível
- 🎯 Tipo de experiência desejada

## 🚀 Como Usar

### Requisitos
- Python 3.7+
- tkinter (incluído no Python padrão)
- Pillow (para processamento de imagens)

### Instalação de Dependências

```bash
pip install -r requirements.txt
```

Ou instale manualmente:
```bash
pip install tkinter Pillow
```

### Executar a Aplicação

```bash
python main.py
```

Ou:
```bash
python gui.py
```

## 📁 Estrutura do Projeto

```
PythonProject/
├── main.py              # Ponto de entrada principal
├── gui.py               # Interface gráfica (GUI com tkinter)
├── engine.py            # Motor de recomendação (sistema especialista)
├── movies.py            # Base de dados de filmes
├── entrada.py           # Versão CLI original
├── requirements.txt     # Dependências do projeto
└── README_GUI.md        # Este arquivo
```

## 🎨 Características da GUI

✨ **Interface Moderna e Intuitiva**
- Design dark theme profissional
- Cores temáticas agradáveis
- Layout responsivo

🎯 **Funcionalidades**
- Seleção fácil de preferências
- Checkboxes para múltiplos gêneros
- Radio buttons para opções únicas
- Scroll automático para conteúdo grande
- Validação de entradas
- Exibição detalhada do resultado

📊 **Informações do Filme**
- Nome da recomendação
- Sinopse completa
- Avaliação (rating)
- Duração
- Gêneros
- Motivo da recomendação
- Regra especialista aplicada

## 🧠 Como Funciona o Sistema Especialista

O sistema aplicaa **7 regras de produção** para recomendar filmes:

1. **Triste + Comédia** → Filme leve para animar
2. **Feliz + Ação** → Filme energético
3. **Entediado + Misterioso** → Suspense com reviravoltas
4. **Estressado + Relaxar** → Inspirador e tranquilo
5. **Animação + Tempo Curto** → Filme curto e envolvente
6. **Profundo + Drama** → Obra-prima que toca o coração
7. **Adrenalina + Ficção Científica** → Ação intensa

Se nenhuma regra se aplicar, retorna uma **recomendação padrão** (Forrest Gump).

## 🎥 Base de Dados de Filmes

Atualmente incluindo:
- Divertida Mente
- Velozes e Furiosos
- Ilha do Medo
- A Vida Secreta de Walter Mitty
- Os Incríveis
- Forrest Gump
- Coringa
- Inception
- Titanic
- O Rei Leão

## 🔧 Desenvolvimento

### Adicionar Novo Filme

Edite `movies.py`:

```python
"Nome do Filme": {
    "generos": ["genero1", "genero2"],
    "rating": 8.5,
    "duracao": "120 min",
    "sinopse": "Descrição do filme..."
}
```

### Adicionar Nova Regra

Edite `engine.py` e adicione um método:

```python
def _regra_sua_regra(self, estado, generos, tempo, experiencia):
    if condicao_aqui:
        return {
            "filme": "Nome do Filme",
            "motivo": "Motivo da recomendação",
            "regra": "Nome da Regra"
        }
    return None
```

Depois adicione à lista `self.regras` no `__init__`.

## 📝 Versão CLI

A versão terminal original está em `entrada.py`:

```bash
python entrada.py
```

## 🎓 Aprendizados

Este projeto demonstra:
- ✅ Sistemas Especialistas com Regras
- ✅ Interface Gráfica com tkinter
- ✅ Arquitetura modular em Python
- ✅ Base de dados estruturada
- ✅ Validação de entradas
- ✅ Lógica condicional avançada

## 📄 Licença

Projeto acadêmico - Livre para usar e modificar.

---

**Desenvolvido com ❤️ para Pobreflix**
