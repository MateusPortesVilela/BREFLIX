#!/usr/bin/env python3
"""
Pobreflix - Sistema Especialista de Recomendação de Filmes
Ponto de entrada principal
"""

import sys
import tkinter as tk
from gui import PobreflixGUI

def main():
    """Inicia a aplicação GUI"""
    root = tk.Tk()
    app = PobreflixGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
