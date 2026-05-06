import pandas as pd
from pathlib import Path

outdir = Path('/home/ubuntu/relatorio_glosas')
xlsx = outdir / 'analise_glosas_tabelas.xlsx'
report = outdir / 'relatorio_analise_glosas.md'

metricas = pd.read_excel(xlsx, sheet_name='Resumo Geral')
por_motivo = pd.read_excel(xlsx, sheet_name='Por Motivo')
por_categoria = pd.read_excel(xlsx, sheet_name='Por Categoria')
por_convenio = pd.read_excel(xlsx, sheet_name='Por Convenio')
por_setor = pd.read_excel(xlsx, sheet_name='Por Setor')
por_item = pd.read_excel(xlsx, sheet_name='Por Item')
por_mes = pd.read_excel(xlsx, sheet_name='Por Mes Competencia')
mc = pd.read_excel(xlsx, sheet_name='Motivo x Convenio')

m = metricas.iloc[0]

def moeda(v):
    return ('R$ {:,.2f}'.format(float(v))).replace(',', 'X').replace('.', ',').replace('X', '.')

def pct(v):
    return ('{:.2%}'.format(float(v))).replace('.', ',')

def inteiro(v):
    return ('{:,.0f}'.format(float(v))).replace(',', '.')

def md_table(df, cols, headers, money_cols=None, pct_cols=None, int_cols=None, max_rows=None):
    money_cols = money_cols or []
    pct_cols = pct_cols or []
    int_cols = int_cols or []
    d = df.copy()
    if max_rows:
        d = d.head(max_rows)
    rows = []
    rows.append('| ' + ' | '.join(headers) + ' |')
    rows.append('| ' + ' | '.join(['---']*len(headers)) + ' |')
    for _, r in d.iterrows():
        vals = []
        for c in cols:
            val = r[c]
            if c in money_cols:
                vals.append(moeda(val))
            elif c in pct_cols:
                vals.append(pct(val))
            elif c in int_cols:
                vals.append(inteiro(val))
            else:
                vals.append(str(val).replace('|','/'))
        rows.append('| ' + ' | '.join(vals) + ' |')
    return '\n'.join(rows)

def impacto_reducao(valor_base, taxa):
    economia = valor_base * taxa
    novo_glosa = m['Valor glosado'] - economia
    novo_pct = novo_glosa / m['Valor cobrado']
    return economia, novo_pct

top5_valor = por_motivo.head(5)['valor_glosa'].sum()
top10_valor = por_motivo.head(10)['valor_glosa'].sum()
recorrente_preventivo = por_categoria[por_categoria['Categoria gerencial'].isin(['Faturamento / cadastro / cobrança','Documentação / comprovação','Autorização / guia / senha'])]['valor_glosa'].sum()

impact_rows = []
for nome, base in [('Top 5 motivos', top5_valor), ('Top 10 motivos', top10_valor), ('Faturamento + documentação + autorização', recorrente_preventivo)]:
    for taxa in [0.10, 0.20, 0.30]:
        econ, novo = impacto_reducao(base, taxa)
        impact_rows.append({'Frente de redução': nome, 'Redução aplicada': taxa, 'Economia potencial': econ, 'Novo % glosa/cobrado': novo})
impact_df = pd.DataFrame(impact_rows)

# Cruzamentos específicos destacados
cross = mc.head(12).copy()

conteudo = f"""# Relatório de análise de glosas e plano de redução de falhas

**Autor:** Manus AI  
**Base analisada:** `GLOSASBIHEMOALBOR.xls.xlsx`  
**Data da análise:** 05/05/2026

## 1. Sumário executivo

A base enviada contém **{inteiro(m['Linhas analisadas'])} registros de glosas**, distribuídos em **{inteiro(m['Convênios distintos'])} convênios**, **{inteiro(m['Atendimentos distintos'])} atendimentos**, **{inteiro(m['Contas distintas'])} contas** e **{inteiro(m['Protocolos distintos'])} protocolos**. O período de competência identificado vai de **{m['Período competência inicial']}** a **{m['Período competência final']}**, enquanto o período de recebimento registrado vai de **{m['Período recebimento inicial']}** a **{m['Período recebimento final']}**.[1]

O valor total cobrado na base foi de **{moeda(m['Valor cobrado'])}**, com **{moeda(m['Valor pago'])}** pagos e **{moeda(m['Valor glosado'])}** glosados. O percentual geral de glosa sobre o valor cobrado ficou em **{pct(m['% glosa sobre cobrado'])}**, patamar que indica oportunidade relevante de melhoria no ciclo de faturamento, autorização, conferência documental e recurso.[1]

| Indicador | Resultado |
| --- | --- |
| Valor cobrado | {moeda(m['Valor cobrado'])} |
| Valor pago | {moeda(m['Valor pago'])} |
| Valor glosado | {moeda(m['Valor glosado'])} |
| % glosa sobre cobrado | {pct(m['% glosa sobre cobrado'])} |
| Valor de glosa aceita | {moeda(m['Valor glosa aceita'])} |
| % aceita sobre glosa | {pct(m['% aceita sobre glosa'])} |
| Valor de glosa recursada | {moeda(m['Valor glosa recursada'])} |
| % recursada sobre glosa | {pct(m['% recursada sobre glosa'])} |

> A leitura mais importante é que **{pct(m['% recursada sobre glosa'])} do valor glosado foi recursado**, o que sugere que parte expressiva das glosas possui possibilidade de contestação. Entretanto, a redução sustentável do percentual depende principalmente de atacar causas antes do envio da conta, e não apenas de recorrer posteriormente.[1]

## 2. Principais motivos de glosa

A análise de Pareto mostra concentração importante. Os cinco maiores motivos representam **{pct(por_motivo.head(5)['valor_glosa'].sum()/m['Valor glosado'])}** do valor total glosado, enquanto os dez maiores chegam a **{pct(por_motivo.head(10)['valor_glosa'].sum()/m['Valor glosado'])}**. Isso permite atuar com foco, priorizando poucos motivos que explicam a maior parte da perda financeira.[1]

![Top 10 motivos de glosa](graficos/01_top_motivos_glosa.png)

{md_table(por_motivo, ['Ds motivo glosa','linhas','valor_glosa','participacao_glosa_total','pct_glosa_sobre_cobrado','pct_recursada_sobre_glosa'], ['Motivo de glosa','Registros','Valor glosado','Participação','% glosa/cobrado','% recursada'], money_cols=['valor_glosa'], pct_cols=['participacao_glosa_total','pct_glosa_sobre_cobrado','pct_recursada_sobre_glosa'], int_cols=['linhas'], max_rows=10)}

O motivo **1705 - Valor apresentado a maior** é o maior ponto de atenção, com **{moeda(por_motivo.iloc[0]['valor_glosa'])}**, equivalente a **{pct(por_motivo.iloc[0]['participacao_glosa_total'])}** do valor glosado. Esse motivo indica provável divergência entre valor cobrado e valor reconhecido pelo convênio, geralmente associada a tabela contratual, regra de pacote, parametrização de preço, quantidade ou composição da cobrança.[1]

O segundo ponto crítico é **10020 - Conta não analisada pela operadora**, com **{moeda(por_motivo.iloc[1]['valor_glosa'])}**. Como esse motivo aparece com pagamento zerado e alta taxa de recurso, ele deve ser tratado como falha de processamento, protocolo, layout, elegibilidade operacional ou regra específica do convênio, e não apenas como divergência assistencial.[1]

## 3. Agrupamento gerencial das causas

Para facilitar a tomada de decisão, os motivos foram agrupados em categorias gerenciais. As quatro categorias mais relevantes são **Outros / não classificado**, **Faturamento / cadastro / cobrança**, **Documentação / comprovação** e **Autorização / guia / senha**, que juntas representam a maior parte do valor glosado. A categoria “Outros / não classificado” ficou alta porque alguns motivos relevantes, como “Conta não analisada pela operadora” e “Glosa sem justificativa”, exigem uma investigação operacional própria para serem reclassificados com precisão.[1]

![Glosas por categoria gerencial](graficos/02_categorias_gerenciais.png)

{md_table(por_categoria, ['Categoria gerencial','linhas','valor_glosa','participacao_glosa_total','pct_recursada_sobre_glosa'], ['Categoria','Registros','Valor glosado','Participação','% recursada'], money_cols=['valor_glosa'], pct_cols=['participacao_glosa_total','pct_recursada_sobre_glosa'], int_cols=['linhas'])}

A categoria **Faturamento / cadastro / cobrança** soma **{moeda(por_categoria.loc[por_categoria['Categoria gerencial'].eq('Faturamento / cadastro / cobrança'),'valor_glosa'].iloc[0])}**, ou **{pct(por_categoria.loc[por_categoria['Categoria gerencial'].eq('Faturamento / cadastro / cobrança'),'participacao_glosa_total'].iloc[0])}** do valor total glosado. Essa é a frente com maior potencial preventivo, pois depende de conferências antes do envio da conta, como validação de tabela, quantidade, código, pacote, duplicidade e regra contratual.[1]

## 4. Convênios mais críticos

A concentração por convênio é muito forte. **Unimed Goiânia** representa **{pct(por_convenio.iloc[0]['participacao_glosa_total'])}** do valor glosado, seguida por **Ipasgo**, com **{pct(por_convenio.iloc[1]['participacao_glosa_total'])}**. Juntas, as duas operadoras concentram **{pct((por_convenio.iloc[0]['valor_glosa']+por_convenio.iloc[1]['valor_glosa'])/m['Valor glosado'])}** de todo o valor glosado da base.[1]

![Top convênios por glosa](graficos/03_top_convenios_glosa.png)

{md_table(por_convenio, ['Ds convenio','linhas','valor_glosa','participacao_glosa_total','pct_glosa_sobre_cobrado','pct_recursada_sobre_glosa'], ['Convênio','Registros','Valor glosado','Participação','% glosa/cobrado','% recursada'], money_cols=['valor_glosa'], pct_cols=['participacao_glosa_total','pct_glosa_sobre_cobrado','pct_recursada_sobre_glosa'], int_cols=['linhas'], max_rows=10)}

O cruzamento entre motivo e convênio evidencia que a atuação deve ser segmentada. Para **Unimed Goiânia**, os maiores focos são “Valor apresentado a maior”, “Conta não analisada pela operadora”, “Glosa sem justificativa” e “Procedimentos sem registro de execução”. Para **Ipasgo**, os principais focos são “Validade da guia expirada”, “Documentação incompleta”, “Relatório de auditoria não enviado” e “Assinatura do titular/responsável inexistente”.[1]

![Mapa de calor motivo x convênio](graficos/06_heatmap_motivo_convenio.png)

{md_table(cross, ['Ds motivo glosa','Ds convenio','valor_glosa','participacao_glosa_total','pct_recursada_sobre_glosa'], ['Motivo','Convênio','Valor glosado','Participação total','% recursada'], money_cols=['valor_glosa'], pct_cols=['participacao_glosa_total','pct_recursada_sobre_glosa'], max_rows=12)}

## 5. Setores e itens de maior impacto

Os setores de maior valor glosado são **Box Quimioterapia**, **Salão Quimioterapia Feminino** e **Internação Hospital Hemolabor**. Esses três setores somam **{pct(por_setor.head(3)['valor_glosa'].sum()/m['Valor glosado'])}** do valor glosado total, indicando que a rotina de conferência deve ser priorizada nessas áreas antes de ser expandida para todos os setores.[1]

![Top setores por glosa](graficos/05_top_setores_glosa.png)

{md_table(por_setor, ['Ds setor atendimento','linhas','valor_glosa','participacao_glosa_total','pct_glosa_sobre_cobrado','pct_recursada_sobre_glosa'], ['Setor','Registros','Valor glosado','Participação','% glosa/cobrado','% recursada'], money_cols=['valor_glosa'], pct_cols=['participacao_glosa_total','pct_glosa_sobre_cobrado','pct_recursada_sobre_glosa'], int_cols=['linhas'], max_rows=10)}

A análise por item mostra impacto relevante de medicamentos oncológicos e componentes transfusionais. O item **Paclitaxel 100mg Inj.** aparece como maior valor glosado, seguido por **Unidade de Concentrado de Hemácias**, **PEMBROLIzumabe 100mg/4ml FA Inj.** e pacotes ou itens relacionados à hemoterapia. Esse padrão recomenda auditoria específica de tabela, autorização, quantidade, comprovação de administração e compatibilidade entre prescrição, execução, faturamento e relatório técnico.[1]

{md_table(por_item, ['Cd item convenio','Ds descricao','linhas','valor_glosa','participacao_glosa_total','pct_glosa_sobre_cobrado','pct_recursada_sobre_glosa'], ['Código','Descrição','Registros','Valor glosado','Participação','% glosa/cobrado','% recursada'], money_cols=['valor_glosa'], pct_cols=['participacao_glosa_total','pct_glosa_sobre_cobrado','pct_recursada_sobre_glosa'], int_cols=['linhas'], max_rows=10)}

## 6. Evolução mensal

A competência com maior valor glosado foi **2025-10**, com **{moeda(por_mes.sort_values('valor_glosa', ascending=False).iloc[0]['valor_glosa'])}**, seguida por **2025-07** e **2025-08**. Em termos gerenciais, recomenda-se acompanhar sempre dois indicadores em conjunto: **valor absoluto glosado** e **% de glosa sobre valor cobrado**. O percentual isolado pode ser distorcido em meses com baixo volume, enquanto o valor isolado pode esconder deterioração proporcional.[1]

![Evolução mensal de glosas](graficos/04_tendencia_mensal.png)

{md_table(por_mes.sort_values('Mes competencia'), ['Mes competencia','valor_cobrado','valor_glosa','pct_glosa_sobre_cobrado','pct_recursada_sobre_glosa'], ['Competência','Valor cobrado','Valor glosado','% glosa/cobrado','% recursada'], money_cols=['valor_cobrado','valor_glosa'], pct_cols=['pct_glosa_sobre_cobrado','pct_recursada_sobre_glosa'])}

## 7. Onde diminuir as falhas para reduzir o percentual de glosa

A redução do percentual deve começar por uma rotina de **pré-auditoria do faturamento** focada nos maiores motivos e convênios. O primeiro controle recomendado é a validação automática de **valor cobrado versus tabela contratual vigente**, especialmente para Unimed Goiânia e Caesan, pois o motivo “Valor apresentado a maior” sozinho representa **{moeda(por_motivo.iloc[0]['valor_glosa'])}**. Essa validação deve bloquear ou sinalizar contas com valor unitário fora da tabela, quantidade superior à permitida, código divergente, pacote incompatível ou regra contratual não parametrizada.[1]

A segunda frente é criar uma célula específica para **contas não analisadas pela operadora**, iniciando pela Unimed Goiânia. O valor de **{moeda(por_motivo.iloc[1]['valor_glosa'])}** nesse motivo sugere falha de processamento que deve ser tratada com conciliação de protocolo, confirmação de recebimento, acompanhamento de status por lote e verificação de rejeições técnicas. A meta operacional deve ser impedir que uma conta fique sem análise por falta de retorno, erro de envio, duplicidade de protocolo ou pendência documental.[1]

A terceira frente é padronizar um **checklist documental por convênio e setor**. Para o Ipasgo, os motivos de documentação, guia vencida, relatório de auditoria não enviado e assinaturas inexistentes somam valores expressivos. O controle precisa ocorrer antes do faturamento, exigindo guia válida, senha ativa, relatório anexado quando aplicável, assinatura/carimbo necessários, comprovação de execução e consistência entre pedido, autorização e item faturado.[1]

A quarta frente é atuar em **quimioterapia, hemoterapia e medicamentos de alto custo**. Nesses grupos, pequenos erros em autorização, quantidade, unidade, fracionamento, lote documental ou comprovação de uso geram perdas financeiras altas. Recomenda-se uma trilha de conferência para medicamentos oncológicos e hemocomponentes, com validação cruzada entre prescrição, evolução, administração, nota/dispensação, autorização e cobrança final.[1]

## 8. Simulação de impacto financeiro

A tabela abaixo estima o efeito de reduções parciais sobre frentes prioritárias. A simulação não assume recuperação integral; ela mostra quanto o percentual geral de glosa poderia cair se o valor glosado dessas frentes fosse reduzido em 10%, 20% ou 30%, mantendo o valor cobrado constante.[1]

{md_table(impact_df, ['Frente de redução','Redução aplicada','Economia potencial','Novo % glosa/cobrado'], ['Frente de redução','Redução aplicada','Economia potencial','Novo % glosa/cobrado'], money_cols=['Economia potencial'], pct_cols=['Redução aplicada','Novo % glosa/cobrado'])}

> A meta inicial recomendada é reduzir **20% dos dez maiores motivos**, o que representaria economia potencial de **{moeda(top10_valor*0.20)}** e reduziria o percentual geral estimado de glosa de **{pct(m['% glosa sobre cobrado'])}** para **{pct((m['Valor glosado']-top10_valor*0.20)/m['Valor cobrado'])}**. Essa meta é agressiva, mas factível porque os dez maiores motivos são concentrados e operacionalmente rastreáveis.[1]

## 9. Plano de ação recomendado

| Prioridade | Frente | Ação recomendada | Indicador de controle | Meta sugerida |
| --- | --- | --- | --- | --- |
| 1 | Valor apresentado a maior | Implantar conferência automática de tabela, pacote, quantidade e valor unitário antes do envio. | Valor glosado por motivo 1705 / valor cobrado. | Reduzir 20% em 90 dias. |
| 2 | Conta não analisada pela operadora | Criar rotina diária de conciliação de protocolo, status do lote e retorno da operadora. | Contas sem análise por convênio e idade do protocolo. | Zerar contas sem status em até 7 dias. |
| 3 | Documentação incompleta | Checklist obrigatório por convênio, anexos exigidos e trava de envio sem documento crítico. | Valor glosado por motivos 3052, 1749, 1010 e 1211. | Reduzir 30% em 120 dias. |
| 4 | Guia vencida e autorização | Validação de validade de guia/senha antes do faturamento e alerta de vencimento. | Motivo 1321 e 1402 por convênio. | Reduzir 25% em 90 dias. |
| 5 | Itens de alto custo | Pré-auditoria de medicamentos oncológicos e hemocomponentes com evidência de administração. | Glosa por item de alto custo e setor. | Auditar 100% dos itens top 20 antes do envio. |
| 6 | Gestão de recurso | Padronizar argumentos por motivo e convênio, com histórico do que foi aceito/recusado. | % recursada, % aceita e tempo de retorno. | Aumentar recuperação e reduzir reincidência. |

## 10. Recomendações para o BI e rotina de acompanhamento

O painel de acompanhamento deve trazer filtros por **mês/ano de competência**, **convênio**, **setor**, **motivo de glosa**, **categoria gerencial**, **código do item** e **status do recurso**. Também é recomendável exibir o código original do motivo junto da descrição, pois a identificação por código reduz ambiguidade e facilita a comparação histórica.[1]

Para priorização diária, sugere-se criar um indicador de **risco de glosa** por conta, combinando valor cobrado, histórico do convênio, motivo recorrente, item de alto custo, validade de guia, ausência de documento e divergência de tabela. Contas com maior risco devem ser conferidas antes do envio, principalmente quando envolverem Unimed Goiânia, Ipasgo, quimioterapia, internação, hemoterapia ou medicamentos de alto custo.[1]

## 11. Conclusão

O percentual geral de glosa de **{pct(m['% glosa sobre cobrado'])}** é explicado principalmente por concentração em poucos motivos, poucos convênios e alguns setores de alto valor. A principal oportunidade está em transformar o processo de glosa de uma atuação reativa, baseada em recurso, para uma atuação preventiva, baseada em validação antes do envio da conta. O foco inicial deve ser **valor apresentado a maior**, **conta não analisada**, **documentação incompleta**, **guia vencida/autorização** e **itens de alto custo**.[1]

Com uma meta de redução de **20% nos dez maiores motivos**, o impacto potencial estimado é de **{moeda(top10_valor*0.20)}**, levando o percentual geral projetado de glosa para **{pct((m['Valor glosado']-top10_valor*0.20)/m['Valor cobrado'])}**. Essa deve ser a primeira régua de acompanhamento mensal, com revisão dos resultados por convênio, setor e motivo.[1]

## Referências

[1]: GLOSASBIHEMOALBOR.xls.xlsx — arquivo de glosas enviado pelo usuário e analisado em 05/05/2026.
"""

report.write_text(conteudo, encoding='utf-8')
print(report)
