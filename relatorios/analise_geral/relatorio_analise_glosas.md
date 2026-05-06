# Relatório de análise de glosas e plano de redução de falhas

**Autor:** Manus AI  
**Base analisada:** `GLOSASBIHEMOALBOR.xls.xlsx`  
**Data da análise:** 05/05/2026

## 1. Sumário executivo

A base enviada contém **172.528 registros de glosas**, distribuídos em **18 convênios**, **13.747 atendimentos**, **16.206 contas** e **2.479 protocolos**. O período de competência identificado vai de **2025-07-01** a **2026-05-07**, enquanto o período de recebimento registrado vai de **2024-12-02** a **2026-07-01**.[1]

O valor total cobrado na base foi de **R$ 17.045.737,08**, com **R$ 8.957.183,37** pagos e **R$ 7.987.989,24** glosados. O percentual geral de glosa sobre o valor cobrado ficou em **46,86%**, patamar que indica oportunidade relevante de melhoria no ciclo de faturamento, autorização, conferência documental e recurso.[1]

| Indicador | Resultado |
| --- | --- |
| Valor cobrado | R$ 17.045.737,08 |
| Valor pago | R$ 8.957.183,37 |
| Valor glosado | R$ 7.987.989,24 |
| % glosa sobre cobrado | 46,86% |
| Valor de glosa aceita | R$ 2.270.352,27 |
| % aceita sobre glosa | 28,42% |
| Valor de glosa recursada | R$ 5.656.389,15 |
| % recursada sobre glosa | 70,81% |

> A leitura mais importante é que **70,81% do valor glosado foi recursado**, o que sugere que parte expressiva das glosas possui possibilidade de contestação. Entretanto, a redução sustentável do percentual depende principalmente de atacar causas antes do envio da conta, e não apenas de recorrer posteriormente.[1]

## 2. Principais motivos de glosa

A análise de Pareto mostra concentração importante. Os cinco maiores motivos representam **62,75%** do valor total glosado, enquanto os dez maiores chegam a **79,44%**. Isso permite atuar com foco, priorizando poucos motivos que explicam a maior parte da perda financeira.[1]

![Top 10 motivos de glosa](graficos/01_top_motivos_glosa.png)

| Motivo de glosa | Registros | Valor glosado | Participação | % glosa/cobrado | % recursada |
| --- | --- | --- | --- | --- | --- |
| 1705 - Valor apresentado a maior | 39.214 | R$ 2.096.569,73 | 26,25% | 45,10% | 55,98% |
| 10020 - Conta não analisada pela operadora | 9.661 | R$ 1.251.112,88 | 15,66% | 101,51% | 99,93% |
| 5007 - Glosa sem justificativa da operadora ou informações insuficientes | 57.250 | R$ 620.044,01 | 7,76% | 12,65% | 25,10% |
| 3052 - Documentação incompleta, incorreta ou ausente | 3.452 | R$ 552.295,36 | 6,91% | 105,50% | 89,99% |
| 1321 - Validade da guia expirada | 12.602 | R$ 492.061,53 | 6,16% | 115,28% | 96,67% |
| 1749 - Relatório de auditoria não enviado na conta | 710 | R$ 368.934,71 | 4,62% | 102,63% | 91,90% |
| 1811 - Procedimentos sem registro de execução | 666 | R$ 314.415,27 | 3,94% | 100,76% | 39,59% |
| 1010 - Assinatura do Titular/Responsável inexistente | 2.177 | R$ 251.571,43 | 3,15% | 144,08% | 96,03% |
| 1211 - Assinatura/Carimbo do Credenciado inexistente | 2.243 | R$ 209.995,39 | 2,63% | 104,52% | 98,38% |
| 1402 - Procedimento não autorizado | 1.244 | R$ 188.980,60 | 2,37% | 102,63% | 88,78% |

O motivo **1705 - Valor apresentado a maior** é o maior ponto de atenção, com **R$ 2.096.569,73**, equivalente a **26,25%** do valor glosado. Esse motivo indica provável divergência entre valor cobrado e valor reconhecido pelo convênio, geralmente associada a tabela contratual, regra de pacote, parametrização de preço, quantidade ou composição da cobrança.[1]

O segundo ponto crítico é **10020 - Conta não analisada pela operadora**, com **R$ 1.251.112,88**. Como esse motivo aparece com pagamento zerado e alta taxa de recurso, ele deve ser tratado como falha de processamento, protocolo, layout, elegibilidade operacional ou regra específica do convênio, e não apenas como divergência assistencial.[1]

## 3. Agrupamento gerencial das causas

Para facilitar a tomada de decisão, os motivos foram agrupados em categorias gerenciais. As quatro categorias mais relevantes são **Outros / não classificado**, **Faturamento / cadastro / cobrança**, **Documentação / comprovação** e **Autorização / guia / senha**, que juntas representam a maior parte do valor glosado. A categoria “Outros / não classificado” ficou alta porque alguns motivos relevantes, como “Conta não analisada pela operadora” e “Glosa sem justificativa”, exigem uma investigação operacional própria para serem reclassificados com precisão.[1]

![Glosas por categoria gerencial](graficos/02_categorias_gerenciais.png)

| Categoria | Registros | Valor glosado | Participação | % recursada |
| --- | --- | --- | --- | --- |
| Outros / não classificado | 87.477 | R$ 2.451.404,70 | 30,69% | 64,05% |
| Faturamento / cadastro / cobrança | 49.262 | R$ 2.361.313,28 | 29,56% | 55,91% |
| Documentação / comprovação | 12.723 | R$ 1.494.502,33 | 18,71% | 88,28% |
| Autorização / guia / senha | 16.389 | R$ 1.127.789,66 | 14,12% | 87,35% |
| Elegibilidade / cobertura | 1.962 | R$ 226.436,47 | 2,83% | 90,89% |
| Valorização / tabela contratual | 3.901 | R$ 155.292,07 | 1,94% | 77,01% |
| Prazo / processamento | 702 | R$ 126.341,48 | 1,58% | 85,12% |
| Auditoria técnica / pertinência | 112 | R$ 44.909,25 | 0,56% | 63,61% |

A categoria **Faturamento / cadastro / cobrança** soma **R$ 2.361.313,28**, ou **29,56%** do valor total glosado. Essa é a frente com maior potencial preventivo, pois depende de conferências antes do envio da conta, como validação de tabela, quantidade, código, pacote, duplicidade e regra contratual.[1]

## 4. Convênios mais críticos

A concentração por convênio é muito forte. **Unimed Goiânia** representa **50,65%** do valor glosado, seguida por **Ipasgo**, com **26,28%**. Juntas, as duas operadoras concentram **76,93%** de todo o valor glosado da base.[1]

![Top convênios por glosa](graficos/03_top_convenios_glosa.png)

| Convênio | Registros | Valor glosado | Participação | % glosa/cobrado | % recursada |
| --- | --- | --- | --- | --- | --- |
| Unimed Goiania | 101.666 | R$ 4.045.956,28 | 50,65% | 40,13% | 56,81% |
| Ipasgo | 54.817 | R$ 2.098.982,03 | 26,28% | 70,38% | 91,24% |
| Geap | 3.815 | R$ 379.608,14 | 4,75% | 76,84% | 80,63% |
| Caesan | 774 | R$ 377.739,32 | 4,73% | 62,61% | 66,38% |
| Cassi | 1.108 | R$ 216.730,89 | 2,71% | 22,85% | 87,36% |
| Amil Assistencia Internacional De Saude S/a | 504 | R$ 161.635,09 | 2,02% | 74,37% | 97,79% |
| Correios | 1.489 | R$ 150.365,02 | 1,88% | 76,59% | 90,24% |
| Saude Caixa ( Funcef ) | 984 | R$ 142.597,02 | 1,79% | 19,73% | 90,48% |
| Fusex | 55 | R$ 134.332,97 | 1,68% | 49,02% | 85,92% |
| Bradesco Saude S/a | 642 | R$ 104.920,80 | 1,31% | 81,56% | 79,55% |

O cruzamento entre motivo e convênio evidencia que a atuação deve ser segmentada. Para **Unimed Goiânia**, os maiores focos são “Valor apresentado a maior”, “Conta não analisada pela operadora”, “Glosa sem justificativa” e “Procedimentos sem registro de execução”. Para **Ipasgo**, os principais focos são “Validade da guia expirada”, “Documentação incompleta”, “Relatório de auditoria não enviado” e “Assinatura do titular/responsável inexistente”.[1]

![Mapa de calor motivo x convênio](graficos/06_heatmap_motivo_convenio.png)

| Motivo | Convênio | Valor glosado | Participação total | % recursada |
| --- | --- | --- | --- | --- |
| 1705 - Valor apresentado a maior | Unimed Goiania | R$ 1.436.643,89 | 17,99% | 44,54% |
| 10020 - Conta não analisada pela operadora | Unimed Goiania | R$ 1.251.112,88 | 15,66% | 99,93% |
| 5007 - Glosa sem justificativa da operadora ou informações insuficientes | Unimed Goiania | R$ 497.628,63 | 6,23% | 18,56% |
| 1321 - Validade da guia expirada | Ipasgo | R$ 489.959,92 | 6,13% | 97,09% |
| 3052 - Documentação incompleta, incorreta ou ausente | Ipasgo | R$ 455.182,39 | 5,70% | 98,94% |
| 1749 - Relatório de auditoria não enviado na conta | Ipasgo | R$ 368.934,71 | 4,62% | 91,90% |
| 1705 - Valor apresentado a maior | Caesan | R$ 330.389,29 | 4,14% | 75,89% |
| 1811 - Procedimentos sem registro de execução | Unimed Goiania | R$ 314.194,37 | 3,93% | 39,62% |
| 1010 - Assinatura do Titular/Responsável inexistente | Ipasgo | R$ 232.486,51 | 2,91% | 95,79% |
| 1211 - Assinatura/Carimbo do Credenciado inexistente | Ipasgo | R$ 209.812,91 | 2,63% | 98,47% |
| 1402 - Procedimento não autorizado | Geap | R$ 146.145,85 | 1,83% | 94,08% |
| 1705 - Valor apresentado a maior | Fusex | R$ 134.146,56 | 1,68% | 86,04% |

## 5. Setores e itens de maior impacto

Os setores de maior valor glosado são **Box Quimioterapia**, **Salão Quimioterapia Feminino** e **Internação Hospital Hemolabor**. Esses três setores somam **60,23%** do valor glosado total, indicando que a rotina de conferência deve ser priorizada nessas áreas antes de ser expandida para todos os setores.[1]

![Top setores por glosa](graficos/05_top_setores_glosa.png)

| Setor | Registros | Valor glosado | Participação | % glosa/cobrado | % recursada |
| --- | --- | --- | --- | --- | --- |
| Box Quimioterapia | 16.217 | R$ 2.437.278,19 | 30,51% | 36,90% | 71,27% |
| Salão Quimioterapia Feminino | 9.516 | R$ 1.198.538,32 | 15,00% | 36,07% | 55,45% |
| Internação Hospital Hemolabor | 25.166 | R$ 1.174.990,41 | 14,71% | 61,15% | 75,82% |
| Hospital do Coração de Goiás | 506 | R$ 414.577,90 | 5,19% | 99,32% | 92,00% |
| Ambulatório - Unid. Oncológica | 2.360 | R$ 395.584,35 | 4,95% | 54,29% | 78,72% |
| Hospital Neurologico de Goiânia Ltda | 593 | R$ 305.815,49 | 3,83% | 75,78% | 91,55% |
| Salão Quimioterapia Masculino | 3.323 | R$ 268.051,09 | 3,36% | 36,90% | 73,71% |
| Hospital Sao Francisco de Assis Ltda | 368 | R$ 244.527,52 | 3,06% | 91,09% | 95,13% |
| Hospital Santa Helena | 1.403 | R$ 224.680,43 | 2,81% | 93,81% | 88,22% |
| Hospital do Coração Anis Rassi | 453 | R$ 173.202,00 | 2,17% | 66,29% | 79,94% |

A análise por item mostra impacto relevante de medicamentos oncológicos e componentes transfusionais. O item **Paclitaxel 100mg Inj.** aparece como maior valor glosado, seguido por **Unidade de Concentrado de Hemácias**, **PEMBROLIzumabe 100mg/4ml FA Inj.** e pacotes ou itens relacionados à hemoterapia. Esse padrão recomenda auditoria específica de tabela, autorização, quantidade, comprovação de administração e compatibilidade entre prescrição, execução, faturamento e relatório técnico.[1]

| Código | Descrição | Registros | Valor glosado | Participação | % glosa/cobrado | % recursada |
| --- | --- | --- | --- | --- | --- | --- |
| 90294025 | Paclitaxel 100mg Inj. | 121 | R$ 266.423,39 | 3,34% | 71,32% | 71,03% |
| 64000141 | Unidade De Concentrado De Hemácias | 219 | R$ 215.029,09 | 2,69% | 89,51% | 94,76% |
| 90537041 | PEMBROLIzumabe 100mg/4ml FA Inj. | 13 | R$ 213.686,04 | 2,68% | 45,67% | 99,35% |
| 98404001 | Pacote - Unidade De Concentrado De Hemácias Nat - Internação | 239 | R$ 194.643,55 | 2,44% | 100,85% | 95,24% |
| 64000257 | Unidade De Concentrado De Plaquetas Por Aférese | 67 | R$ 187.611,00 | 2,35% | 100,00% | 100,00% |
| 40402045 | Unidade De Concentrado De Hemácias | 126 | R$ 152.706,15 | 1,91% | 103,21% | 82,01% |
| 64000176 | Unidade de  Concentrado de Plaquetas | 51 | R$ 148.285,36 | 1,86% | 90,47% | 99,66% |
| 90528948 | Amivantamabe 350mg Inj. | 6 | R$ 137.020,06 | 1,72% | 57,55% | 37,44% |
| 90184440 | TRASTUzumabe  440mg Inj. | 20 | R$ 123.820,78 | 1,55% | 70,83% | 97,11% |
| 61894 | Tarlatamabe 10 mg FR | 2 | R$ 115.424,84 | 1,44% | 50,00% | 100,00% |

## 6. Evolução mensal

A competência com maior valor glosado foi **2025-10**, com **R$ 1.507.339,47**, seguida por **2025-07** e **2025-08**. Em termos gerenciais, recomenda-se acompanhar sempre dois indicadores em conjunto: **valor absoluto glosado** e **% de glosa sobre valor cobrado**. O percentual isolado pode ser distorcido em meses com baixo volume, enquanto o valor isolado pode esconder deterioração proporcional.[1]

![Evolução mensal de glosas](graficos/04_tendencia_mensal.png)

| Competência | Valor cobrado | Valor glosado | % glosa/cobrado | % recursada |
| --- | --- | --- | --- | --- |
| 2025-07 | R$ 3.509.138,98 | R$ 1.403.308,32 | 39,99% | 59,40% |
| 2025-08 | R$ 1.929.768,02 | R$ 1.002.927,38 | 51,97% | 61,45% |
| 2025-09 | R$ 1.142.902,44 | R$ 698.555,25 | 61,12% | 77,33% |
| 2025-10 | R$ 2.770.828,73 | R$ 1.507.339,47 | 54,40% | 81,66% |
| 2025-11 | R$ 1.370.514,98 | R$ 530.030,61 | 38,67% | 83,85% |
| 2025-12 | R$ 1.544.573,15 | R$ 923.746,54 | 59,81% | 70,35% |
| 2026-01 | R$ 1.230.841,94 | R$ 589.803,60 | 47,92% | 73,74% |
| 2026-02 | R$ 1.784.017,54 | R$ 664.282,81 | 37,24% | 48,30% |
| 2026-03 | R$ 1.763.081,30 | R$ 667.925,26 | 37,88% | 87,61% |
| 2026-05 | R$ 70,00 | R$ 70,00 | 100,00% | 0,00% |

## 7. Onde diminuir as falhas para reduzir o percentual de glosa

A redução do percentual deve começar por uma rotina de **pré-auditoria do faturamento** focada nos maiores motivos e convênios. O primeiro controle recomendado é a validação automática de **valor cobrado versus tabela contratual vigente**, especialmente para Unimed Goiânia e Caesan, pois o motivo “Valor apresentado a maior” sozinho representa **R$ 2.096.569,73**. Essa validação deve bloquear ou sinalizar contas com valor unitário fora da tabela, quantidade superior à permitida, código divergente, pacote incompatível ou regra contratual não parametrizada.[1]

A segunda frente é criar uma célula específica para **contas não analisadas pela operadora**, iniciando pela Unimed Goiânia. O valor de **R$ 1.251.112,88** nesse motivo sugere falha de processamento que deve ser tratada com conciliação de protocolo, confirmação de recebimento, acompanhamento de status por lote e verificação de rejeições técnicas. A meta operacional deve ser impedir que uma conta fique sem análise por falta de retorno, erro de envio, duplicidade de protocolo ou pendência documental.[1]

A terceira frente é padronizar um **checklist documental por convênio e setor**. Para o Ipasgo, os motivos de documentação, guia vencida, relatório de auditoria não enviado e assinaturas inexistentes somam valores expressivos. O controle precisa ocorrer antes do faturamento, exigindo guia válida, senha ativa, relatório anexado quando aplicável, assinatura/carimbo necessários, comprovação de execução e consistência entre pedido, autorização e item faturado.[1]

A quarta frente é atuar em **quimioterapia, hemoterapia e medicamentos de alto custo**. Nesses grupos, pequenos erros em autorização, quantidade, unidade, fracionamento, lote documental ou comprovação de uso geram perdas financeiras altas. Recomenda-se uma trilha de conferência para medicamentos oncológicos e hemocomponentes, com validação cruzada entre prescrição, evolução, administração, nota/dispensação, autorização e cobrança final.[1]

## 8. Simulação de impacto financeiro

A tabela abaixo estima o efeito de reduções parciais sobre frentes prioritárias. A simulação não assume recuperação integral; ela mostra quanto o percentual geral de glosa poderia cair se o valor glosado dessas frentes fosse reduzido em 10%, 20% ou 30%, mantendo o valor cobrado constante.[1]

| Frente de redução | Redução aplicada | Economia potencial | Novo % glosa/cobrado |
| --- | --- | --- | --- |
| Top 5 motivos | 10,00% | R$ 501.208,35 | 43,92% |
| Top 5 motivos | 20,00% | R$ 1.002.416,70 | 40,98% |
| Top 5 motivos | 30,00% | R$ 1.503.625,05 | 38,04% |
| Top 10 motivos | 10,00% | R$ 634.598,09 | 43,14% |
| Top 10 motivos | 20,00% | R$ 1.269.196,18 | 39,42% |
| Top 10 motivos | 30,00% | R$ 1.903.794,27 | 35,69% |
| Faturamento + documentação + autorização | 10,00% | R$ 498.360,53 | 43,94% |
| Faturamento + documentação + autorização | 20,00% | R$ 996.721,05 | 41,01% |
| Faturamento + documentação + autorização | 30,00% | R$ 1.495.081,58 | 38,09% |

> A meta inicial recomendada é reduzir **20% dos dez maiores motivos**, o que representaria economia potencial de **R$ 1.269.196,18** e reduziria o percentual geral estimado de glosa de **46,86%** para **39,42%**. Essa meta é agressiva, mas factível porque os dez maiores motivos são concentrados e operacionalmente rastreáveis.[1]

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

O percentual geral de glosa de **46,86%** é explicado principalmente por concentração em poucos motivos, poucos convênios e alguns setores de alto valor. A principal oportunidade está em transformar o processo de glosa de uma atuação reativa, baseada em recurso, para uma atuação preventiva, baseada em validação antes do envio da conta. O foco inicial deve ser **valor apresentado a maior**, **conta não analisada**, **documentação incompleta**, **guia vencida/autorização** e **itens de alto custo**.[1]

Com uma meta de redução de **20% nos dez maiores motivos**, o impacto potencial estimado é de **R$ 1.269.196,18**, levando o percentual geral projetado de glosa para **39,42%**. Essa deve ser a primeira régua de acompanhamento mensal, com revisão dos resultados por convênio, setor e motivo.[1]

## Referências

[1]: GLOSASBIHEMOALBOR.xls.xlsx — arquivo de glosas enviado pelo usuário e analisado em 05/05/2026.
