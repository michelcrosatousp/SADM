#!/usr/bin/env python3
"""
Inicia o SADM a partir de qualquer diretório.
Uso:  python run.py
"""
import os
import sys
import subprocess

# Diretório onde este script está
HERE = os.path.dirname(os.path.abspath(__file__))
APP  = os.path.join(HERE, "sadm", "app.py")

if not os.path.exists(APP):
    print(f"Erro: app.py não encontrado em {APP}")
    sys.exit(1)

subprocess.run([sys.executable, "-m", "streamlit", "run", APP])
