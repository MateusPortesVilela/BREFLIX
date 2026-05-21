#!/bin/bash
# Script para instalar e executar o Pobreflix

echo "🎬 Pobreflix - Instalação e Execução"
echo "======================================"
echo ""

# Verificar Python
echo "✓ Verificando Python..."
python3 --version

# Instalar dependências
echo ""
echo "✓ Instalando dependências..."
pip install -r PythonProject/requirements.txt

# Executar testes
echo ""
echo "✓ Executando testes..."
python3 PythonProject/test.py

# Iniciar aplicação
echo ""
echo "✓ Iniciando Pobreflix GUI..."
python3 PythonProject/main.py
