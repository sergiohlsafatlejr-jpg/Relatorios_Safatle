import pandas as pd
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

base = Path('/home/ubuntu')
arquivo = base / 'upload' / 'GLOSASBIHEMOALBOR.xls.xlsx'
outdir = base / 'relatorio_glosas' / 'falhas_documentais_autorizacao'
grafdir = outdir / 'graficos'
outdir.mkdir(parents=True, exist_ok=True)
grafdir.mkdir(exist_ok=True)

sheet = 'GLOSAS BI HEMOLABOR'
df = pd.read_excel(arquivo, sheet_name=sheet)

for col in df.select_dtypes(include=['object']).columns:
    df[col] = df[col].astype(str).replace({'nan': ''}).str.strip()

num_cols = ['Qt cobrada','Vl cobrado','Qt paga','Vl pago unit','Vl total pago','Qt glosa','Vl glosa','Vl glosa aceita','Vl glosa recursada']
for col in num_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

for col in ['Dt recebimento','Comp origem','Dt entrada']:
    df[col] = pd.to_datetime(df[col], errors='coerce')

df['Mes competencia'] = df['Comp origem'].dt.to_period('M').astype(str)
df['Mes recebimento'] = df['Dt recebimento'].dt.to_period('M').astype(str)

def extrair_codigo(x):
    s = str(x)
    return s.split(' - ', 1)[0].strip() if ' - ' in s else ''

def extrair_desc(x):
    s = str(x)
    return s.split(' - ', 1)[1].strip() if ' - ' in s else s.strip()

df['Codigo motivo'] = df['Ds motivo glosa'].apply(extrair_codigo)
df['Descricao motivo'] = df['Ds motivo glosa'].apply(extrair_desc)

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

cat_alvo = ['Documentação / comprovação', 'Autorização / guia / senha']
dfa = df[df['Categoria gerencial'].isin(cat_alvo)].copy()

vl_total = df['Vl glosa'].sum()
vl_cob_total = df['Vl cobrado'].sum()
vl_alvo = dfa['Vl glosa'].sum()
linhas_alvo = len(dfa)

# Classificação de causa raiz operacional

def causa_raiz(motivo):
    s = str(motivo).lower()
    if 'validade da guia expirada' in s or ('guia' in s and 'expir' in s):
        return 'Controle de validade de guia'
    if 'documentação incompleta' in s or 'documentacao incompleta' in s or 'document' in s:
        return 'Documentação incompleta, incorreta ou ausente'
    if 'relatório de auditoria' in s or 'relatorio de auditoria' in s or 'relatório técnico' in s or 'relatorio tecnico' in s or 'relatório específico' in s or 'relatorio especifico' in s:
        return 'Relatório técnico/auditoria não anexado ou incompatível'
    if 'assinatura' in s or 'carimbo' in s:
        return 'Assinatura, carimbo ou aceite ausente'
    if 'procedimento não autorizado' in s or 'procedimento nao autorizado' in s or 'medicamento não autorizado' in s or 'medicamento nao autorizado' in s or 'não autorizado pela auditoria' in s or 'nao autorizado pela auditoria' in s:
        return 'Autorização assistencial insuficiente ou negada'
    if 'senha' in s:
        return 'Senha divergente ou ausente'
    if 'credenciado não habilitado' in s or 'credenciado nao habilitado' in s:
        return 'Habilitação/credenciamento incompatível'
    if 'guia já apresentada' in s or 'guia ja apresentada' in s:
        return 'Duplicidade ou reapresentação de guia'
    if 'incompatível com o relatório' in s or 'incompativel com o relatorio' in s:
        return 'Item incompatível com evidência clínica'
    return 'Outras falhas de documentação ou autorização'

dfa['Causa raiz operacional'] = dfa['Ds motivo glosa'].apply(causa_raiz)

# Funções de resumo

def resumo_grupo(data, cols):
    g = data.groupby(cols, dropna=False).agg(
        linhas=('Vl glosa','size'),
        valor_cobrado=('Vl cobrado','sum'),
        valor_glosa=('Vl glosa','sum'),
        valor_glosa_aceita=('Vl glosa aceita','sum'),
        valor_glosa_recursada=('Vl glosa recursada','sum'),
        qt_glosa=('Qt glosa','sum'),
        atendimentos=('Nr atendimento','nunique'),
        contas=('Nr interno conta','nunique'),
        protocolos=('Nr seq protocolo','nunique'),
    ).reset_index()
    g['% sobre glosa do recorte'] = np.where(vl_alvo != 0, g['valor_glosa'] / vl_alvo, 0)
    g['% sobre glosa geral'] = np.where(vl_total != 0, g['valor_glosa'] / vl_total, 0)
    g['% recursada sobre glosa'] = np.where(g['valor_glosa'] != 0, g['valor_glosa_recursada'] / g['valor_glosa'], 0)
    g['% aceita sobre glosa'] = np.where(g['valor_glosa'] != 0, g['valor_glosa_aceita'] / g['valor_glosa'], 0)
    g['% glosa sobre cobrado'] = np.where(g['valor_cobrado'] != 0, g['valor_glosa'] / g['valor_cobrado'], 0)
    return g.sort_values('valor_glosa', ascending=False).reset_index(drop=True)

por_categoria = resumo_grupo(dfa, ['Categoria gerencial'])
por_causa = resumo_grupo(dfa, ['Causa raiz operacional'])
por_motivo = resumo_grupo(dfa, ['Ds motivo glosa','Codigo motivo','Descricao motivo','Categoria gerencial','Causa raiz operacional'])
por_convenio = resumo_grupo(dfa, ['Ds convenio'])
por_setor = resumo_grupo(dfa, ['Ds setor atendimento'])
por_item = resumo_grupo(dfa, ['Cd item convenio','Ds descricao'])
por_mes = resumo_grupo(dfa, ['Mes competencia'])
por_motivo_convenio = resumo_grupo(dfa, ['Ds motivo glosa','Ds convenio'])
por_causa_convenio = resumo_grupo(dfa, ['Causa raiz operacional','Ds convenio'])
por_causa_setor = resumo_grupo(dfa, ['Causa raiz operacional','Ds setor atendimento'])

# Exportar Excel específico
xlsx_out = outdir / 'relatorio_detalhado_tabelas_documentacao_autorizacao.xlsx'
with pd.ExcelWriter(xlsx_out, engine='openpyxl') as writer:
    por_categoria.to_excel(writer, sheet_name='Categorias', index=False)
    por_causa.to_excel(writer, sheet_name='Causas raiz', index=False)
    por_motivo.to_excel(writer, sheet_name='Motivos', index=False)
    por_convenio.to_excel(writer, sheet_name='Convenios', index=False)
    por_setor.to_excel(writer, sheet_name='Setores', index=False)
    por_item.head(100).to_excel(writer, sheet_name='Top itens', index=False)
    por_mes.to_excel(writer, sheet_name='Mensal', index=False)
    por_motivo_convenio.head(100).to_excel(writer, sheet_name='Motivo x convenio', index=False)
    por_causa_convenio.head(100).to_excel(writer, sheet_name='Causa x convenio', index=False)
    por_causa_setor.head(100).to_excel(writer, sheet_name='Causa x setor', index=False)

# Gráficos simples e precisos
sns.set_theme(style='whitegrid')
plt.rcParams['font.family'] = 'DejaVu Sans'

def save_bar(dfplot, xcol, ycol, title, path, top=10, color='#0E6BA8'):
    data = dfplot.head(top).copy().iloc[::-1]
    plt.figure(figsize=(11, 6))
    ax = sns.barplot(data=data, x=ycol, y=xcol, color=color)
    ax.set_title(title, fontsize=15, weight='bold')
    ax.set_xlabel('Valor glosado (R$)')
    ax.set_ylabel('')
    ax.xaxis.set_major_formatter(lambda x, p: f'R$ {x/1_000_000:.1f} mi' if x >= 1_000_000 else f'R$ {x/1000:.0f} mil')
    for i, v in enumerate(data[ycol]):
        ax.text(v, i, f' R$ {v/1000:.0f} mil', va='center', fontsize=9)
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches='tight')
    plt.close()

save_bar(por_causa, 'Causa raiz operacional', 'valor_glosa', 'Falhas documentais e de autorização por causa raiz', grafdir / '01_causas_raiz.png', top=10, color='#0E6BA8')
save_bar(por_convenio, 'Ds convenio', 'valor_glosa', 'Falhas documentais e de autorização por convênio', grafdir / '02_convenios.png', top=10, color='#F2A900')
save_bar(por_motivo, 'Ds motivo glosa', 'valor_glosa', 'Principais motivos documentais e de autorização', grafdir / '03_motivos.png', top=10, color='#0B1F3A')

# Formatadores para markdown

def br_money(v):
    return ('R$ {:,.2f}'.format(float(v))).replace(',', 'X').replace('.', ',').replace('X', '.')

def br_pct(v):
    return ('{:.2%}'.format(float(v))).replace('.', ',')

def br_int(v):
    return ('{:,.0f}'.format(float(v))).replace(',', '.')

def md_table(df_in, cols, rename=None, max_rows=10):
    dfm = df_in.loc[:, cols].head(max_rows).copy()
    for c in dfm.columns:
        if 'valor' in c.lower() or c in ['valor_glosa','valor_cobrado']:
            dfm[c] = dfm[c].apply(br_money)
        elif '%' in c:
            dfm[c] = dfm[c].apply(br_pct)
        elif c in ['linhas','atendimentos','contas','protocolos']:
            dfm[c] = dfm[c].apply(br_int)
    if rename:
        dfm = dfm.rename(columns=rename)
    return dfm.to_markdown(index=False)

# Simulações de redução
economia_20 = vl_alvo * 0.20
percentual_geral_atual = vl_total / vl_cob_total
percentual_geral_projetado = (vl_total - economia_20) / vl_cob_total

treinamento = pd.DataFrame([
    ['Módulo 1 — Guia, senha e autorização', 'Faturamento, autorização e recepção/atendimento', 'Validade de guia, senha correta, procedimento autorizado, quantidade liberada e período de cobertura.', 'Checklist por convênio e simulação de 10 casos reais glosados por guia/senha/autorização.', 'Taxa de contas bloqueadas corretamente antes do envio e queda do motivo 1321/1402/1406.'],
    ['Módulo 2 — Documentos obrigatórios por convênio', 'Faturamento, auditoria de contas e enfermagem assistencial', 'Documentação incompleta, anexos exigidos, prescrição, evolução, comprovantes e regras de anexação.', 'Oficina de montagem de conta com documentos obrigatórios de Ipasgo, Unimed Goiânia e Geap.', 'Redução do motivo 3052 e aumento de contas enviadas com checklist completo.'],
    ['Módulo 3 — Relatório técnico e evidência clínica', 'Auditoria, enfermagem, farmácia e faturamento', 'Relatório técnico, compatibilidade entre item cobrado, prescrição, administração e evidência clínica.', 'Discussão de casos de medicamento/material incompatível com relatório técnico.', 'Redução dos motivos 1749, 2112, 2012 e 1812.'],
    ['Módulo 4 — Assinatura, carimbo e habilitação', 'Recepção, atendimento, faturamento e credenciamento', 'Assinatura do titular/responsável, assinatura/carimbo do credenciado e habilitação para procedimento.', 'Treino com checklist visual de assinatura, carimbo e prestador habilitado.', 'Redução dos motivos 1010, 1211 e 1214.'],
    ['Módulo 5 — Rotina de pré-auditoria e devolutiva', 'Lideranças, auditoria e faturamento', 'Uso de indicadores, reincidência por convênio/setor, devolutiva para responsáveis e plano semanal de correção.', 'Reunião quinzenal com ranking de glosas evitáveis e plano de ação por responsável.', 'Queda mensal do valor glosado no recorte e redução de reincidências.'],
], columns=['Módulo', 'Público-alvo', 'Conteúdo', 'Método prático', 'Indicador de aprendizagem'])

# Relatório Markdown
md = []
md.append('# Relatório detalhado — falhas documentais e de autorização em glosas\n')
md.append('**Base analisada:** `GLOSASBIHEMOALBOR.xls.xlsx`. **Data da análise:** 05/05/2026. O relatório aprofunda as glosas classificadas como **Documentação / comprovação** e **Autorização / guia / senha**, pois essas causas representam uma frente operacional relevante e, em grande parte, prevenível antes do envio da conta.\n')
md.append('> **Definição operacional:** neste relatório, falhas documentais e de autorização são glosas associadas a ausência, inconsistência ou validade de documentos, guia, senha, assinatura, relatório técnico, comprovação de execução, autorização assistencial ou habilitação do credenciado.\n')

md.append('## 1. Sumário executivo\n')
md.append(f'As falhas documentais e de autorização somaram **{br_money(vl_alvo)}**, equivalentes a **{br_pct(vl_alvo/vl_total)}** do total glosado de **{br_money(vl_total)}**. O recorte contém **{br_int(linhas_alvo)} registros**, mostrando que o problema é simultaneamente financeiro e operacional. A categoria **Documentação / comprovação** concentra **{br_money(por_categoria.loc[por_categoria["Categoria gerencial"]=="Documentação / comprovação", "valor_glosa"].iloc[0])}**, enquanto **Autorização / guia / senha** concentra **{br_money(por_categoria.loc[por_categoria["Categoria gerencial"]=="Autorização / guia / senha", "valor_glosa"].iloc[0])}**.\n')
md.append(f'Se a instituição reduzir **20%** desse recorte, a economia potencial estimada é de **{br_money(economia_20)}**. Mantido o valor cobrado da base, o percentual geral de glosa cairia de **{br_pct(percentual_geral_atual)}** para aproximadamente **{br_pct(percentual_geral_projetado)}**.\n')

md.append('| Indicador | Resultado | Leitura gerencial |\n|---|---:|---|\n')
md.append(f'| Valor glosado total da base | {br_money(vl_total)} | Referência geral da análise |\n')
md.append(f'| Valor glosado em documentação/autorização | {br_money(vl_alvo)} | Frente específica deste relatório |\n')
md.append(f'| Participação no total glosado | {br_pct(vl_alvo/vl_total)} | Peso suficiente para plano dedicado |\n')
md.append(f'| Registros no recorte | {br_int(linhas_alvo)} | Alto volume operacional a ser padronizado |\n')
md.append(f'| Valor recursado no recorte | {br_money(dfa["Vl glosa recursada"].sum())} | Indica que parte relevante depende de contestação ou complementação documental |\n')
md.append(f'| % recursada sobre glosa do recorte | {br_pct(dfa["Vl glosa recursada"].sum()/vl_alvo)} | Reforça necessidade de prevenção, não apenas recurso |\n\n')

md.append('## 2. Distribuição por categoria gerencial\n')
md.append('A leitura por categoria mostra que o problema se divide entre **comprovação documental** e **autorização operacional**. A primeira tende a estar ligada à montagem incompleta da conta, anexos e evidências clínicas. A segunda está mais relacionada a validação de guia, senha, autorização prévia, prazo e compatibilidade entre autorização e cobrança.\n')
md.append(md_table(por_categoria, ['Categoria gerencial','valor_glosa','% sobre glosa do recorte','linhas','% recursada sobre glosa'], {'valor_glosa':'Valor glosado','linhas':'Registros'}, 10) + '\n')
md.append('![Causas raiz](/home/ubuntu/relatorio_glosas/falhas_documentais_autorizacao/graficos/01_causas_raiz.png)\n')

md.append('## 3. Principais motivos e causas raiz\n')
md.append('Os maiores motivos apontam para falhas antes do faturamento final: guia vencida, documentação incompleta, relatório de auditoria não anexado, assinatura ausente e procedimento não autorizado. Esses motivos devem ser tratados como **falhas de processo**, não como eventos isolados, porque dependem de checagens padronizadas entre atendimento, autorização, auditoria assistencial e faturamento.\n')
md.append(md_table(por_motivo, ['Ds motivo glosa','Causa raiz operacional','valor_glosa','% sobre glosa do recorte','linhas','% recursada sobre glosa'], {'Ds motivo glosa':'Motivo de glosa','valor_glosa':'Valor glosado','linhas':'Registros'}, 12) + '\n')
md.append('![Principais motivos](/home/ubuntu/relatorio_glosas/falhas_documentais_autorizacao/graficos/03_motivos.png)\n')

md.append('### 3.1 Interpretação das causas raiz\n')
md.append(md_table(por_causa, ['Causa raiz operacional','valor_glosa','% sobre glosa do recorte','linhas','% recursada sobre glosa'], {'valor_glosa':'Valor glosado','linhas':'Registros'}, 12) + '\n')
md.append('A concentração em **controle de validade de guia**, **documentação incompleta** e **relatórios não enviados** sugere que o principal ganho virá de uma barreira de pré-faturamento. Essa barreira deve bloquear contas críticas antes do envio ao convênio, em vez de depender da etapa posterior de recurso.\n')

md.append('## 4. Convênios e setores prioritários\n')
md.append('A priorização por convênio é essencial porque cada operadora possui exigências próprias de guia, senha, documentação e autorização. O destaque do Ipasgo no recorte indica necessidade de checklist específico por convênio, com regras de validade, anexos obrigatórios e fluxo de autorização documentado.\n')
md.append(md_table(por_convenio, ['Ds convenio','valor_glosa','% sobre glosa do recorte','linhas','% recursada sobre glosa'], {'Ds convenio':'Convênio','valor_glosa':'Valor glosado','linhas':'Registros'}, 10) + '\n')
md.append('![Convênios](/home/ubuntu/relatorio_glosas/falhas_documentais_autorizacao/graficos/02_convenios.png)\n')
md.append('A análise por setor deve orientar a devolutiva operacional. Setores com maior valor glosado precisam receber treinamento direcionado, revisão de fluxo e acompanhamento mensal de reincidências.\n')
md.append(md_table(por_setor, ['Ds setor atendimento','valor_glosa','% sobre glosa do recorte','linhas','% recursada sobre glosa'], {'Ds setor atendimento':'Setor','valor_glosa':'Valor glosado','linhas':'Registros'}, 10) + '\n')

md.append('## 5. Diagnóstico das causas raiz\n')
md.append('| Causa raiz | Evidência encontrada | Falha provável no processo | Controle preventivo recomendado |\n|---|---|---|---|\n')
md.append('| Controle de validade de guia | Motivo 1321 soma R$ 492,06 mil, quase todo concentrado no Ipasgo | Guia utilizada fora do prazo ou sem alerta antes do fechamento da conta | Alerta de vencimento e bloqueio de envio quando a validade estiver expirada |\n')
md.append('| Documentação incompleta, incorreta ou ausente | Motivo 3052 soma R$ 552,30 mil | Falta de checklist por convênio e anexos não obrigatórios no fluxo sistêmico | Checklist obrigatório por convênio, procedimento e setor antes do faturamento |\n')
md.append('| Relatório técnico/auditoria não anexado | Motivo 1749 soma R$ 368,93 mil | Relatório exigido não é solicitado ou anexado de forma padronizada | Regra de anexo obrigatório para itens/setores que exigem auditoria ou relatório técnico |\n')
md.append('| Assinatura, carimbo ou aceite ausente | Motivos 1010 e 1211 somam R$ 461,57 mil | Conta chega ao faturamento sem validação formal de assinatura e carimbo | Conferência documental na recepção/atendimento e segunda checagem na pré-conta |\n')
md.append('| Autorização insuficiente ou negada | Motivos 1402 e 1426 somam R$ 298,35 mil | Procedimento realizado ou cobrado sem autorização compatível | Validação de autorização por procedimento, quantidade, período e auditoria médica |\n')
md.append('| Senha divergente ou ausente | Motivos 1406 e 1403 somam R$ 66,20 mil | Número de senha divergente do liberado ou não informado | Integração/conferência entre autorização liberada e senha informada na conta |\n\n')

md.append('## 6. Sugestões de treinamento para a equipe\n')
md.append('O treinamento deve ser conduzido como programa de capacitação prática, com casos reais da própria base e avaliação por indicadores. A recomendação é que cada módulo utilize exemplos de contas glosadas, simule a montagem correta da conta e finalize com uma lista objetiva de conferência por função.\n')
md.append(treinamento.to_markdown(index=False) + '\n')

md.append('### 6.1 Rotina de capacitação recomendada\n')
md.append('| Etapa | Frequência | Responsável sugerido | Produto esperado |\n|---|---|---|---|\n')
md.append('| Treinamento inicial dos cinco módulos | Primeiros 30 dias | Coordenação de faturamento, auditoria e autorização | Equipe treinada e checklist padrão validado |\n')
md.append('| Rodada de casos reais por convênio | Quinzenal | Auditoria de contas e faturamento | Lista de reincidências e correções por convênio |\n')
md.append('| Devolutiva por setor | Mensal | Liderança do setor + faturamento | Ranking de falhas por setor e plano de correção |\n')
md.append('| Reciclagem rápida de regras críticas | Mensal ou quando houver atualização contratual | Faturamento e contratos | Comunicado de regra e ajuste no checklist |\n')
md.append('| Auditoria amostral pré-envio | Semanal | Auditoria/faturamento | Amostra de contas bloqueadas e liberadas com justificativa |\n\n')

md.append('## 7. Controles preventivos recomendados\n')
md.append('A seguir estão os controles que devem ser incorporados à rotina antes do envio da conta. O objetivo é deslocar a correção da fase de recurso para a fase de prevenção.\n')
md.append('| Controle | Como executar | Responsável primário | Evidência esperada |\n|---|---|---|---|\n')
md.append('| Checklist documental por convênio | Parametrizar documentos obrigatórios por convênio, procedimento e setor | Faturamento e auditoria | Conta só segue se checklist estiver completo |\n')
md.append('| Alerta de guia vencida | Sinalizar guias próximas do vencimento e bloquear guia expirada | Autorização e faturamento | Registro da validade da guia e data de conferência |\n')
md.append('| Validação de senha/autorização | Comparar senha informada, procedimento, quantidade e período autorizados | Autorização | Protocolo/senha compatível com item cobrado |\n')
md.append('| Conferência de assinatura e carimbo | Validar assinatura do titular/responsável e carimbo do credenciado | Atendimento/recepção e faturamento | Documento assinado e identificado |\n')
md.append('| Regra de relatório técnico obrigatório | Exigir relatório para auditoria, medicamentos, materiais e procedimentos específicos | Auditoria assistencial | Relatório anexado e compatível com cobrança |\n')
md.append('| Trava para item sem evidência clínica | Cruzar prescrição, administração/execução e cobrança | Enfermagem, farmácia e auditoria | Evidência de execução compatível com item cobrado |\n\n')

md.append('## 8. Plano de ação em 60 dias\n')
md.append('| Prazo | Ação | Resultado esperado | Indicador |\n|---|---|---|---|\n')
md.append('| 0–15 dias | Criar checklist específico para Ipasgo, Unimed Goiânia, Geap e Cassi | Padronização das exigências por convênio | % de contas com checklist completo |\n')
md.append('| 0–30 dias | Treinar equipe nos módulos 1 e 2 | Redução de guia vencida e documentação incompleta | Valor glosado por 1321 e 3052 |\n')
md.append('| 31–45 dias | Implantar bloqueio de envio para guia vencida, senha ausente e documento obrigatório ausente | Menos glosa evitável por autorização/documentação | Número de contas bloqueadas antes do envio |\n')
md.append('| 31–60 dias | Treinar módulos 3, 4 e 5 e iniciar reunião quinzenal de reincidência | Melhoria em relatório técnico, assinatura e carimbo | Valor glosado por 1749, 1010 e 1211 |\n')
md.append('| 60 dias | Revisar os 20 maiores cruzamentos motivo x convênio | Ajustes finos por regra de operadora | Queda mensal do valor glosado no recorte |\n\n')

md.append('## 9. Indicadores de acompanhamento\n')
md.append('Para garantir que o treinamento gere resultado mensurável, recomenda-se acompanhar mensalmente os seguintes indicadores: **valor glosado por documentação/autorização**, **percentual de glosa do recorte sobre valor cobrado**, **motivos 3052, 1321, 1749, 1010, 1211 e 1402**, **contas bloqueadas antes do envio**, **tempo médio de regularização documental** e **reincidência por setor e convênio**.\n')
md.append('| Indicador | Fórmula | Meta inicial |\n|---|---|---|\n')
md.append('| % glosa documental/autorização | Valor glosado do recorte / valor cobrado | Reduzir 20% em 90 dias |\n')
md.append('| Guia vencida | Valor glosado motivo 1321 / valor glosado total | Reduzir 30% em 90 dias |\n')
md.append('| Documentação incompleta | Valor glosado motivo 3052 / valor glosado total | Reduzir 25% em 90 dias |\n')
md.append('| Relatório não enviado | Valor glosado motivo 1749 / valor glosado total | Reduzir 30% em 120 dias |\n')
md.append('| Assinatura/carimbo ausente | Valor glosado motivos 1010 e 1211 / valor glosado total | Reduzir 30% em 120 dias |\n')
md.append('| Efetividade do treinamento | Glosa evitável antes e depois do treinamento | Queda contínua por três meses |\n\n')

md.append('## 10. Conclusão\n')
md.append(f'As falhas documentais e de autorização representam **{br_pct(vl_alvo/vl_total)}** da glosa total e devem ser tratadas como uma prioridade operacional. Os dados indicam que a principal oportunidade está em criar barreiras antes do faturamento, especialmente para guia vencida, documentação incompleta, relatório de auditoria não enviado, assinatura/carimbo ausente e procedimento não autorizado. O plano recomendado combina **checklist obrigatório**, **bloqueios preventivos**, **treinamento por casos reais** e **indicadores mensais por convênio, setor e motivo**. Com uma redução de 20% nesse recorte, a economia estimada é de **{br_money(economia_20)}**, além de reduzir retrabalho e dependência de recurso de glosa.\n')

relatorio = outdir / 'relatorio_detalhado_falhas_documentais_autorizacao.md'
relatorio.write_text('\n'.join(md), encoding='utf-8')

print(relatorio)
print(xlsx_out)
print(grafdir)
