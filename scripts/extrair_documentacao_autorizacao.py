import pandas as pd
from pathlib import Path

base_dir = Path('/home/ubuntu/relatorio_glosas')
xlsx = base_dir / 'analise_glosas_tabelas.xlsx'
out = base_dir / 'falhas_documentais_autorizacao'
out.mkdir(exist_ok=True)

sheets = pd.ExcelFile(xlsx).sheet_names
print('SHEETS:', sheets)

# Carregar planilhas consolidadas geradas anteriormente
resumo = pd.read_excel(xlsx, sheet_name='Resumo Geral')
por_motivo = pd.read_excel(xlsx, sheet_name='Por Motivo')
por_categoria = pd.read_excel(xlsx, sheet_name='Por Categoria')
por_convenio = pd.read_excel(xlsx, sheet_name='Por Convenio')
por_setor = pd.read_excel(xlsx, sheet_name='Por Setor')
por_item = pd.read_excel(xlsx, sheet_name='Por Item')
por_mes = pd.read_excel(xlsx, sheet_name='Por Mes Competencia')
mxconv = pd.read_excel(xlsx, sheet_name='Motivo x Convenio')

m = resumo.iloc[0]

cat_alvo = ['Documentação / comprovação', 'Autorização / guia / senha']
categorias_alvo = por_categoria[por_categoria['Categoria gerencial'].isin(cat_alvo)].copy()
valor_alvo = categorias_alvo['valor_glosa'].sum()
linhas_alvo = categorias_alvo['linhas'].sum()
participacao_alvo = valor_alvo / m['Valor glosado']

motivos_keywords = [
    'Documentação', 'Validade da guia', 'Relatório de auditoria', 'Assinatura',
    'Procedimento não autorizado', 'autorizado', 'guia', 'senha', 'document',
    'relatório', 'carimbo', 'Titular', 'Credenciado'
]
regex = '|'.join(motivos_keywords)
motivos_alvo = por_motivo[por_motivo['Ds motivo glosa'].astype(str).str.contains(regex, case=False, na=False)].copy()
# Deduplicar e ordenar por valor
motivos_alvo = motivos_alvo.sort_values('valor_glosa', ascending=False)

mxconv_alvo = mxconv[mxconv['Ds motivo glosa'].astype(str).isin(motivos_alvo['Ds motivo glosa'])].copy().sort_values('valor_glosa', ascending=False)

# Criar um arquivo Excel específico com as tabelas do recorte
excel_out = out / 'recorte_falhas_documentais_autorizacao.xlsx'
with pd.ExcelWriter(excel_out, engine='openpyxl') as writer:
    categorias_alvo.to_excel(writer, sheet_name='Categorias alvo', index=False)
    motivos_alvo.to_excel(writer, sheet_name='Motivos alvo', index=False)
    mxconv_alvo.head(50).to_excel(writer, sheet_name='Motivo x Convenio alvo', index=False)
    por_convenio.to_excel(writer, sheet_name='Ranking convenios geral', index=False)
    por_setor.to_excel(writer, sheet_name='Ranking setores geral', index=False)

# Gerar resumo textual para usar no relatório

def moeda(v):
    return ('R$ {:,.2f}'.format(float(v))).replace(',', 'X').replace('.', ',').replace('X', '.')

def pct(v):
    return ('{:.2%}'.format(float(v))).replace('.', ',')

def inteiro(v):
    return ('{:,.0f}'.format(float(v))).replace(',', '.')

linhas = []
linhas.append('RESUMO DO RECORTE DOCUMENTAÇÃO E AUTORIZAÇÃO')
linhas.append(f"Valor total glosado geral: {moeda(m['Valor glosado'])}")
linhas.append(f"Valor alvo documentação/autorização: {moeda(valor_alvo)}")
linhas.append(f"Participação alvo no total glosado: {pct(participacao_alvo)}")
linhas.append(f"Registros alvo: {inteiro(linhas_alvo)}")
linhas.append('')
linhas.append('Categorias alvo:')
for _, r in categorias_alvo.iterrows():
    linhas.append(f"- {r['Categoria gerencial']}: {moeda(r['valor_glosa'])}; participação {pct(r['participacao_glosa_total'])}; registros {inteiro(r['linhas'])}; recursada {pct(r['pct_recursada_sobre_glosa'])}")
linhas.append('')
linhas.append('Top motivos alvo:')
for _, r in motivos_alvo.head(15).iterrows():
    linhas.append(f"- {r['Ds motivo glosa']}: {moeda(r['valor_glosa'])}; participação {pct(r['participacao_glosa_total'])}; registros {inteiro(r['linhas'])}; recursada {pct(r['pct_recursada_sobre_glosa'])}")
linhas.append('')
linhas.append('Top cruzamentos motivo x convênio alvo:')
for _, r in mxconv_alvo.head(20).iterrows():
    linhas.append(f"- {r['Ds motivo glosa']} | {r['Ds convenio']}: {moeda(r['valor_glosa'])}; participação {pct(r['participacao_glosa_total'])}; recursada {pct(r['pct_recursada_sobre_glosa'])}")

summary_out = out / 'resumo_recorte.txt'
summary_out.write_text('\n'.join(linhas), encoding='utf-8')
print(summary_out)
print(excel_out)
