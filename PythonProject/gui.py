import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
from engine import RecommendationEngine
from movies import get_all_genres, get_movie_by_name

class PobreflixGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🎬 Pobreflix - Sistema Especialista de Filmes")
        self.root.geometry("900x800")
        self.root.resizable(False, False)
        
        # Cores do tema
        self.cor_principal = "#1a1a2e"
        self.cor_secundaria = "#16213e"
        self.cor_acento = "#e94560"
        self.cor_texto = "#eaeaea"
        self.cor_sucesso = "#00d4ff"
        
        # Configurar tema
        self.root.configure(bg=self.cor_principal)
        self.engine = RecommendationEngine()
        
        # Variáveis
        self.var_estado = tk.StringVar()
        self.var_tempo = tk.StringVar()
        self.var_experiencia = tk.StringVar()
        self.selected_genres = []
        
        self.setup_styles()
        self.create_interface()
    
    def setup_styles(self):
        """Configura estilos TTK"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar cores
        style.configure('Title.TLabel', background=self.cor_principal, 
                       foreground=self.cor_acento, font=('Arial', 24, 'bold'))
        style.configure('Normal.TLabel', background=self.cor_principal, 
                       foreground=self.cor_texto, font=('Arial', 10))
        style.configure('SubTitle.TLabel', background=self.cor_principal, 
                       foreground=self.cor_sucesso, font=('Arial', 12, 'bold'))
        style.configure('TButton', font=('Arial', 10, 'bold'), padding=10)
        style.map('TButton', foreground=[('active', self.cor_principal)])
        style.configure('Accent.TButton', background=self.cor_acento)
    
    def create_interface(self):
        """Cria a interface principal"""
        # Header
        header = tk.Frame(self.root, bg=self.cor_secundaria, height=80)
        header.pack(fill=tk.X, padx=0, pady=0)
        
        title = ttk.Label(header, text="🎬 POBREFLIX", style='Title.TLabel')
        title.pack(pady=15)
        
        subtitle = ttk.Label(header, text="Seu Assistente de Recomendação de Filmes", 
                            style='Normal.TLabel')
        subtitle.pack()
        
        # Main Content
        content = tk.Frame(self.root, bg=self.cor_principal)
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Scrollable frame
        canvas = tk.Canvas(content, bg=self.cor_principal, highlightthickness=0)
        scrollbar = ttk.Scrollbar(content, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.cor_principal)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Estado emocional
        self.add_section(scrollable_frame, "😊 Como você está se sentindo?", 
                        ["feliz", "triste", "entediado", "estressado", "neutro"],
                        self.var_estado, is_radio=True)
        
        # Gêneros
        self.add_genres_section(scrollable_frame)
        
        # Tempo disponível
        self.add_section(scrollable_frame, "⏱️ Quanto tempo você tem?",
                        ["curto (até 2h)", "medio (2-3h)", "longo (3h+)"],
                        self.var_tempo, is_radio=True,
                        values=["curto", "medio", "longo"])
        
        # Experiência desejada
        self.add_section(scrollable_frame, "🎯 Tipo de Experiência Desejada",
                        ["Relaxar", "Profundo", "Adrenalina", "Engraçado", "Misterioso"],
                        self.var_experiencia, is_radio=True,
                        values=["relaxar", "profundo", "adrenalina", "engraçado", "misterioso"])
        
        # Botão Recomendar
        btn_frame = tk.Frame(scrollable_frame, bg=self.cor_principal)
        btn_frame.pack(fill=tk.X, pady=20)
        
        btn_recomendar = tk.Button(btn_frame, text="🎥 OBTER RECOMENDAÇÃO",
                                  command=self.recomendar, 
                                  bg=self.cor_acento, fg=self.cor_principal,
                                  font=('Arial', 12, 'bold'), pady=12,
                                  cursor="hand2", relief=tk.FLAT)
        btn_recomendar.pack(fill=tk.X)
        
        # Pack do canvas e scrollbar
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Resultado
        result_frame = tk.Frame(self.root, bg=self.cor_secundaria, height=200)
        result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.result_label = tk.Label(result_frame, bg=self.cor_secundaria,
                                    fg=self.cor_texto, font=('Arial', 10),
                                    wraplength=800, justify=tk.LEFT, padx=15, pady=15)
        self.result_label.pack(fill=tk.BOTH, expand=True)
    
    def add_section(self, parent, title, options, variable, is_radio=False, values=None):
        """Adiciona uma seção com opções"""
        section = tk.Frame(parent, bg=self.cor_principal)
        section.pack(fill=tk.X, pady=15)
        
        label = ttk.Label(section, text=title, style='SubTitle.TLabel')
        label.pack(anchor=tk.W)
        
        options_frame = tk.Frame(section, bg=self.cor_principal)
        options_frame.pack(fill=tk.X, pady=10)
        
        if values is None:
            values = options
        
        for option, value in zip(options, values):
            if is_radio:
                rb = tk.Radiobutton(options_frame, text=option, variable=variable,
                                   value=value, bg=self.cor_principal, fg=self.cor_texto,
                                   selectcolor=self.cor_acento, font=('Arial', 10),
                                   activebackground=self.cor_principal,
                                   activeforeground=self.cor_sucesso)
                rb.pack(anchor=tk.W, pady=5)
    
    def add_genres_section(self, parent):
        """Adiciona seção de gêneros com checkboxes"""
        section = tk.Frame(parent, bg=self.cor_principal)
        section.pack(fill=tk.X, pady=15)
        
        label = ttk.Label(section, text="🎭 Seus Gêneros Favoritos", 
                         style='SubTitle.TLabel')
        label.pack(anchor=tk.W)
        
        genres_frame = tk.Frame(section, bg=self.cor_principal)
        genres_frame.pack(fill=tk.X, pady=10)
        
        genres = get_all_genres()
        self.genre_vars = {}
        
        # Grid 2 colunas
        for idx, genre in enumerate(genres):
            row = idx // 2
            col = idx % 2
            
            var = tk.BooleanVar()
            self.genre_vars[genre] = var
            
            cb = tk.Checkbutton(genres_frame, text=genre.capitalize(), 
                               variable=var, bg=self.cor_principal, 
                               fg=self.cor_texto, selectcolor=self.cor_acento,
                               font=('Arial', 10), activebackground=self.cor_principal,
                               activeforeground=self.cor_sucesso)
            cb.grid(row=row, column=col, sticky=tk.W, pady=5, padx=10)
    
    def recomendar(self):
        """Executa a recomendação"""
        # Validar seleções
        if not self.var_estado.get():
            messagebox.showwarning("⚠️ Aviso", "Por favor, selecione seu estado emocional!")
            return
        
        if not self.var_tempo.get():
            messagebox.showwarning("⚠️ Aviso", "Por favor, selecione quanto tempo você tem!")
            return
        
        if not self.var_experiencia.get():
            messagebox.showwarning("⚠️ Aviso", "Por favor, selecione o tipo de experiência!")
            return
        
        # Coletar gêneros selecionados
        generos = [g for g, var in self.genre_vars.items() if var.get()]
        
        if not generos:
            messagebox.showwarning("⚠️ Aviso", "Por favor, selecione pelo menos um gênero!")
            return
        
        # Obter recomendação
        resultado = self.engine.recomendar(
            self.var_estado.get(),
            generos,
            self.var_tempo.get(),
            self.var_experiencia.get()
        )
        
        # Obter detalhes do filme
        detalhes = self.engine.get_movie_details(resultado["filme"])
        
        # Montar texto de resultado
        texto = f"""
🎥 FILME RECOMENDADO: {resultado['filme']}

📋 Sinopse:
{detalhes['sinopse']}

⭐ Avaliação: {detalhes['rating']}/10
⏱️ Duração: {detalhes['duracao']}
🎭 Gêneros: {', '.join(detalhes['generos']).title()}

💡 Motivo da Recomendação:
{resultado['motivo']}

🤖 Regra Aplicada:
{resultado['regra']}
"""
        
        self.result_label.config(text=texto, fg=self.cor_sucesso)
        self.result_label.pack(fill=tk.BOTH, expand=True)

def main():
    root = tk.Tk()
    app = PobreflixGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
