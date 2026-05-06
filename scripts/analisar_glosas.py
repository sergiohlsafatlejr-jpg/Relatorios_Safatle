import pandas as pd
import numpy as np
from pathlib import Path

base = Path('/home/ubuntu')
arquivo = Path('/home/ubuntu/upload/GLOSASBIHEMOALBOR.xls.xlsx')
outdir = base / 'relatorio_glosas'
outdir.mkdir(exist_ok=True)

sheet = 'GLOSAS BI HEMOLABOR'
df = pd.read_excel(arquivo, sheet_name=sheet)

# Normalização básica
for col in df.select_dtypes(include=['object']).columns:
    df[col] = df[col].astype(str).replace({'nan': ''}).str.strip()

num_cols = ['Qt cobrada','Vl cobrado','Qt paga','Vl pago unit','Vl total pago','Qt glosa','Vl glosa','Vl glosa aceita','Vl glosa recursada']
for col in num_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

# Datas
for col in ['Dt recebimento','Comp origem','Dt entrada']:
    df[col] = pd.to_datetime(df[col], errors='coerce')

df['Mes recebimento'] = df['Dt recebimento'].dt.to_period('M').astype(str)
df['Mes competencia'] = df['Comp origem'].dt.to_period('M').astype(str)

def extrair_codigo(x):
    s = str(x)
    if ' - ' in s:
        return s.split(' - ', 1)[0].strip()
    return ''

def extrair_desc(x):
    s = str(x)
    if ' - ' in s:
        return s.split(' - ', 1)[1].strip()
    return s.strip()

df['Codigo motivo'] = df['Ds motivo glosa'].apply(extrair_codigo)
df['Descricao motivo'] = df['Ds motivo glosa'].apply(extrair_desc)

# Categorias gerenciais, com base na descrição disponível na planilha.
def categorizar_motivo(motivo):
    s = str(motivo).lower()
    if any(t in s for t in ['faturamento inválido', 'faturamento invalido', 'código inválido', 'codigo invalido', 'procedimento inválido', 'procedimento invalido', 'item inválido', 'item invalido', 'duplicidade', 'cobrança indevida', 'cobranca indevida', 'valor apresentado', 'quantidade']):
        return 'Faturamento / cadastro / cobrança'
    if any(t in s for t in ['autoriz', 'senha', 'guia', 'solicitação', 'solicitacao']):
        return 'Autorização / guia / senha'
    if any(t in s for t in ['elegibilidade', 'beneficiário', 'beneficiario', 'carência', 'carencia', 'cobertura', 'plano', 'contrato', 'matrícula', 'matricula']):
        return 'Elegibilidade / cobertura'
    if any(t in s for t in ['document', 'laudo', 'relatório', 'relatorio', 'pedido médico', 'pedido medico', 'assinatura', 'anexo', 'prontuário', 'prontuario']):
        return 'Documentação / comprovação'
    if any(t in s for t in ['tabela', 'valor', 'preço', 'preco', 'taxa', 'pacote', 'negociado', 'contratual']):
        return 'Valorização / tabela contratual'
    if any(t in s for t in ['prazo', 'fora do prazo', 'intempestivo']):
        return 'Prazo / processamento'
    if any(t in s for t in ['auditoria', 'médica', 'medica', 'pertinência', 'pertinencia', 'incompatível', 'incompativel']):
        return 'Auditoria técnica / pertinência'
    return 'Outros / não classificado'

df['Categoria gerencial'] = df['Ds motivo glosa'].apply(categorizar_motivo)

def pct(a, b):
    return np.where(b != 0, a / b, 0)

# Métricas gerais
vl_cobrado = df['Vl cobrado'].sum()
vl_pago = df['Vl total pago'].sum()
vl_glosa = df['Vl glosa'].sum()
vl_aceita = df['Vl glosa aceita'].sum()
vl_recursada = df['Vl glosa recursada'].sum()
metricas = pd.DataFrame([{
    'Linhas analisadas': len(df),
    'Convênios distintos': df['Ds convenio'].nunique(),
    'Atendimentos distintos': df['Nr atendimento'].nunique(),
    'Contas distintas': df['Nr interno conta'].nunique(),
    'Protocolos distintos': df['Nr seq protocolo'].nunique(),
    'Período competência inicial': str(df['Comp origem'].min().date()) if pd.notna(df['Comp origem'].min()) else '',
    'Período competência final': str(df['Comp origem'].max().date()) if pd.notna(df['Comp origem'].max()) else '',
    'Período recebimento inicial': str(df['Dt recebimento'].min().date()) if pd.notna(df['Dt recebimento'].min()) else '',
    'Período recebimento final': str(df['Dt recebimento'].max().date()) if pd.notna(df['Dt recebimento'].max()) else '',
    'Valor cobrado': vl_cobrado,
    'Valor pago': vl_pago,
    'Valor glosado': vl_glosa,
    '% glosa sobre cobrado': vl_glosa / vl_cobrado if vl_cobrado else 0,
    'Valor glosa aceita': vl_aceita,
    '% aceita sobre glosa': vl_aceita / vl_glosa if vl_glosa else 0,
    'Valor glosa recursada': vl_recursada,
    '% recursada sobre glosa': vl_recursada / vl_glosa if vl_glosa else 0,
}])

def resumo_grupo(grupo_cols):
    g = df.groupby(grupo_cols, dropna=False).agg(
        linhas=('Vl glosa','size'),
        valor_cobrado=('Vl cobrado','sum'),
        valor_pago=('Vl total pago','sum'),
        valor_glosa=('Vl glosa','sum'),
        valor_glosa_aceita=('Vl glosa aceita','sum'),
        valor_glosa_recursada=('Vl glosa recursada','sum'),
        qt_glosa=('Qt glosa','sum'),
        atendimentos=('Nr atendimento','nunique'),
        contas=('Nr interno conta','nunique'),
        protocolos=('Nr seq protocolo','nunique'),
    ).reset_index()
    g['pct_glosa_sobre_cobrado'] = np.where(g['valor_cobrado'] != 0, g['valor_glosa']/g['valor_cobrado'], 0)
    g['participacao_glosa_total'] = g['valor_glosa'] / vl_glosa if vl_glosa else 0
    g['pct_aceita_sobre_glosa'] = np.where(g['valor_glosa'] != 0, g['valor_glosa_aceita']/g['valor_glosa'], 0)
    g['pct_recursada_sobre_glosa'] = np.where(g['valor_glosa'] != 0, g['valor_glosa_recursada']/g['valor_glosa'], 0)
    g = g.sort_values('valor_glosa', ascending=False).reset_index(drop=True)
    g['pareto_acumulado'] = g['participacao_glosa_total'].cumsum()
    return g

por_motivo = resumo_grupo(['Ds motivo glosa','Codigo motivo','Descricao motivo','Categoria gerencial'])
por_categoria = resumo_grupo(['Categoria gerencial'])
por_convenio = resumo_grupo(['Ds convenio'])
por_setor = resumo_grupo(['Ds setor atendimento'])
por_item = resumo_grupo(['Cd item convenio','Ds descricao'])
por_mes_comp = resumo_grupo(['Mes competencia'])
por_mes_receb = resumo_grupo(['Mes recebimento'])
por_motivo_convenio = resumo_grupo(['Ds motivo glosa','Ds convenio'])
por_convenio_setor = resumo_grupo(['Ds convenio','Ds setor atendimento'])
por_motivo_setor = resumo_grupo(['Ds motivo glosa','Ds setor atendimento'])

# Top oportunidades: combina alto valor e alta taxa de glosa, restringindo a grupos com relevância mínima.
oportunidades = por_motivo_convenio.copy()
oportunidades = oportunidades[oportunidades['valor_glosa'] >= max(1000, vl_glosa*0.002)].copy()
oportunidades['indice_prioridade'] = oportunidades['participacao_glosa_total'] * 0.65 + oportunidades['pct_glosa_sobre_cobrado'] * 0.35
oportunidades = oportunidades.sort_values(['valor_glosa','pct_glosa_sobre_cobrado'], ascending=False).head(30)

# Exportação Excel
xlsx_out = outdir / 'analise_glosas_tabelas.xlsx'
with pd.ExcelWriter(xlsx_out, engine='openpyxl') as writer:
    metricas.to_excel(writer, sheet_name='Resumo Geral', index=False)
    por_motivo.to_excel(writer, sheet_name='Por Motivo', index=False)
    por_categoria.to_excel(writer, sheet_name='Por Categoria', index=False)
    por_convenio.to_excel(writer, sheet_name='Por Convenio', index=False)
    por_setor.to_excel(writer, sheet_name='Por Setor', index=False)
    por_item.to_excel(writer, sheet_name='Por Item', index=False)
    por_mes_comp.to_excel(writer, sheet_name='Por Mes Competencia', index=False)
    por_mes_receb.to_excel(writer, sheet_name='Por Mes Recebimento', index=False)
    por_motivo_convenio.to_excel(writer, sheet_name='Motivo x Convenio', index=False)
    por_convenio_setor.to_excel(writer, sheet_name='Convenio x Setor', index=False)
    por_motivo_setor.to_excel(writer, sheet_name='Motivo x Setor', index=False)
    oportunidades.to_excel(writer, sheet_name='Oportunidades', index=False)

# Sumário textual para orientar relatório
resumo = []
resumo.append('MÉTRICAS GERAIS\n')
resumo.append(metricas.to_string(index=False))
for nome, tabela in [
    ('TOP 20 MOTIVOS', por_motivo.head(20)),
    ('CATEGORIAS GERENCIAIS', por_categoria),
    ('TOP 20 CONVÊNIOS', por_convenio.head(20)),
    ('TOP 20 SETORES', por_setor.head(20)),
    ('TOP 20 ITENS', por_item.head(20)),
    ('MÊS COMPETÊNCIA', por_mes_comp),
    ('TOP 30 MOTIVO x CONVÊNIO', por_motivo_convenio.head(30)),
    ('TOP 30 OPORTUNIDADES', oportunidades.head(30)),
]:
    resumo.append('\n\n' + '='*120 + '\n' + nome + '\n')
    resumo.append(tabela.to_string(index=False))

(outdir / 'resumo_analitico.txt').write_text('\n'.join(resumo), encoding='utf-8')
print(outdir / 'resumo_analitico.txt')
print(xlsx_out)
