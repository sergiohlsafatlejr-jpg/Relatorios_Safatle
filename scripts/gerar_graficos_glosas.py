import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from textwrap import shorten

outdir = Path('/home/ubuntu/relatorio_glosas')
xlsx = outdir / 'analise_glosas_tabelas.xlsx'
charts = outdir / 'graficos'
charts.mkdir(exist_ok=True)

plt.style.use('seaborn-v0_8-whitegrid')
sns.set_theme(style='whitegrid')
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['xtick.labelsize'] = 9
plt.rcParams['ytick.labelsize'] = 9

def br_money_mi(v):
    return f'R$ {v/1_000_000:.2f} mi'.replace('.', ',')

def br_money_mil(v):
    return f'R$ {v/1_000:.0f} mil'.replace('.', ',')

por_motivo = pd.read_excel(xlsx, sheet_name='Por Motivo')
por_categoria = pd.read_excel(xlsx, sheet_name='Por Categoria')
por_convenio = pd.read_excel(xlsx, sheet_name='Por Convenio')
por_setor = pd.read_excel(xlsx, sheet_name='Por Setor')
por_mes = pd.read_excel(xlsx, sheet_name='Por Mes Competencia')
por_motivo_convenio = pd.read_excel(xlsx, sheet_name='Motivo x Convenio')

# 1 Pareto motivos
mot = por_motivo.head(10).copy()
mot['motivo_curto'] = mot['Ds motivo glosa'].apply(lambda x: shorten(str(x), width=55, placeholder='...'))
fig, ax1 = plt.subplots(figsize=(13, 7))
ax1.barh(mot['motivo_curto'][::-1], mot['valor_glosa'][::-1], color='#1f77b4')
ax1.set_xlabel('Valor glosado')
ax1.set_title('Top 10 motivos de glosa por valor glosado')
ax1.xaxis.set_major_formatter(lambda x, pos: br_money_mi(x))
for i, v in enumerate(mot['valor_glosa'][::-1]):
    ax1.text(v, i, ' ' + br_money_mil(v), va='center', fontsize=9)
plt.tight_layout()
fig.savefig(charts / '01_top_motivos_glosa.png', dpi=180, bbox_inches='tight')
plt.close(fig)

# 2 Categorias gerenciais
cat = por_categoria.sort_values('valor_glosa', ascending=True).copy()
fig, ax = plt.subplots(figsize=(12, 6))
colors = sns.color_palette('Blues', len(cat))
ax.barh(cat['Categoria gerencial'], cat['valor_glosa'], color=colors)
ax.set_title('Glosas por categoria gerencial')
ax.set_xlabel('Valor glosado')
ax.xaxis.set_major_formatter(lambda x, pos: br_money_mi(x))
for i, v in enumerate(cat['valor_glosa']):
    ax.text(v, i, f" {v/cat['valor_glosa'].sum():.1%}".replace('.', ','), va='center', fontsize=9)
plt.tight_layout()
fig.savefig(charts / '02_categorias_gerenciais.png', dpi=180, bbox_inches='tight')
plt.close(fig)

# 3 Convênios: valor e taxa
conv = por_convenio.head(10).copy().sort_values('valor_glosa')
fig, ax = plt.subplots(figsize=(12, 7))
ax.barh(conv['Ds convenio'], conv['valor_glosa'], color='#2ca02c')
ax.set_title('Top 10 convênios por valor glosado')
ax.set_xlabel('Valor glosado')
ax.xaxis.set_major_formatter(lambda x, pos: br_money_mi(x))
for i, row in enumerate(conv.itertuples()):
    ax.text(row.valor_glosa, i, f" {br_money_mil(row.valor_glosa)} | taxa {row.pct_glosa_sobre_cobrado:.1%}".replace('.', ','), va='center', fontsize=9)
plt.tight_layout()
fig.savefig(charts / '03_top_convenios_glosa.png', dpi=180, bbox_inches='tight')
plt.close(fig)

# 4 Tendência mensal competência
mes = por_mes.sort_values('Mes competencia')
fig, ax1 = plt.subplots(figsize=(13, 6))
ax1.plot(mes['Mes competencia'], mes['valor_glosa'], marker='o', linewidth=2.5, color='#d62728', label='Valor glosado')
ax1.set_ylabel('Valor glosado')
ax1.yaxis.set_major_formatter(lambda x, pos: br_money_mi(x))
ax1.tick_params(axis='x', rotation=45)
ax2 = ax1.twinx()
ax2.plot(mes['Mes competencia'], mes['pct_glosa_sobre_cobrado'], marker='s', linewidth=2, color='#ff7f0e', label='% glosa/cobrado')
ax2.set_ylabel('% glosa sobre cobrado')
ax2.yaxis.set_major_formatter(lambda x, pos: f'{x:.0%}'.replace('.', ','))
ax1.set_title('Evolução mensal: valor glosado e % de glosa sobre cobrado')
lines, labels = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines + lines2, labels + labels2, loc='upper right')
plt.tight_layout()
fig.savefig(charts / '04_tendencia_mensal.png', dpi=180, bbox_inches='tight')
plt.close(fig)

# 5 Setores
setor = por_setor.head(10).copy().sort_values('valor_glosa')
fig, ax = plt.subplots(figsize=(13, 7))
ax.barh(setor['Ds setor atendimento'], setor['valor_glosa'], color='#9467bd')
ax.set_title('Top 10 setores de atendimento por valor glosado')
ax.set_xlabel('Valor glosado')
ax.xaxis.set_major_formatter(lambda x, pos: br_money_mi(x))
for i, row in enumerate(setor.itertuples()):
    ax.text(row.valor_glosa, i, f" {br_money_mil(row.valor_glosa)}", va='center', fontsize=9)
plt.tight_layout()
fig.savefig(charts / '05_top_setores_glosa.png', dpi=180, bbox_inches='tight')
plt.close(fig)

# 6 Heatmap motivo x convênio com top motivos e top convênios
motivos_top = por_motivo.head(8)['Ds motivo glosa'].tolist()
convenios_top = por_convenio.head(8)['Ds convenio'].tolist()
mc = por_motivo_convenio[por_motivo_convenio['Ds motivo glosa'].isin(motivos_top) & por_motivo_convenio['Ds convenio'].isin(convenios_top)].copy()
heat = mc.pivot_table(index='Ds motivo glosa', columns='Ds convenio', values='valor_glosa', aggfunc='sum', fill_value=0)
heat.index = [shorten(str(x), width=45, placeholder='...') for x in heat.index]
fig, ax = plt.subplots(figsize=(13, 7))
sns.heatmap(heat/1000, cmap='YlOrRd', linewidths=.5, annot=True, fmt='.0f', cbar_kws={'label':'R$ mil'}, ax=ax)
ax.set_title('Mapa de calor: motivos prioritários x convênios prioritários (R$ mil)')
ax.set_xlabel('Convênio')
ax.set_ylabel('Motivo')
plt.xticks(rotation=35, ha='right')
plt.tight_layout()
fig.savefig(charts / '06_heatmap_motivo_convenio.png', dpi=180, bbox_inches='tight')
plt.close(fig)

print('\n'.join(str(p) for p in sorted(charts.glob('*.png'))))
