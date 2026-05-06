import pandas as pd
from pathlib import Path

arquivo = Path('/home/ubuntu/upload/GLOSASBIHEMOALBOR.xls.xlsx')
saida = Path('/home/ubuntu/estrutura_glosas.txt')

xl = pd.ExcelFile(arquivo)
linhas = []
linhas.append(f"Arquivo: {arquivo}\n")
linhas.append(f"Abas encontradas: {xl.sheet_names}\n")
for sheet in xl.sheet_names:
    df = pd.read_excel(arquivo, sheet_name=sheet)
    linhas.append("\n" + "="*80 + "\n")
    linhas.append(f"Aba: {sheet}\n")
    linhas.append(f"Dimensões: {df.shape[0]} linhas x {df.shape[1]} colunas\n")
    linhas.append(f"Colunas: {list(df.columns)}\n")
    linhas.append("Tipos de dados:\n")
    linhas.append(str(df.dtypes) + "\n")
    linhas.append("Primeiras 10 linhas:\n")
    linhas.append(df.head(10).to_string(index=False) + "\n")

saida.write_text(''.join(linhas), encoding='utf-8')
print(saida)
