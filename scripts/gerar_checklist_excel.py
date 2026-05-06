from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl import load_workbook

output = '/home/ubuntu/checklist_preventivo_glosas.xlsx'

wb = Workbook()
ws = wb.active
ws.title = 'Checklist Geral'

header_fill = PatternFill('solid', fgColor='0B1F3A')
sub_fill = PatternFill('solid', fgColor='E9F2F8')
amber_fill = PatternFill('solid', fgColor='F2A900')
white_font = Font(color='FFFFFF', bold=True)
title_font = Font(size=16, bold=True, color='0B1F3A')
subtitle_font = Font(size=11, color='263238')
header_font = Font(color='FFFFFF', bold=True)
body_font = Font(size=10, color='263238')
bold_font = Font(size=10, bold=True, color='0B1F3A')

thin = Side(style='thin', color='D7E1EA')
border = Border(left=thin, right=thin, top=thin, bottom=thin)

ws.merge_cells('A1:G1')
ws['A1'] = 'Checklist preventivo para evitar glosas documentais e de autorização'
ws['A1'].font = title_font
ws['A1'].alignment = Alignment(horizontal='center')

ws.merge_cells('A2:G2')
ws['A2'] = 'Use antes do faturamento final. Se houver pendência de guia, senha, autorização, documento, assinatura, carimbo ou evidência clínica, bloquear a conta para correção.'
ws['A2'].font = subtitle_font
ws['A2'].alignment = Alignment(horizontal='center', wrap_text=True)

columns = ['Etapa', 'Item de conferência', 'Status', 'Responsável', 'Setor que corrige', 'Data de correção', 'Observação']
for col_idx, col_name in enumerate(columns, 1):
    cell = ws.cell(row=4, column=col_idx, value=col_name)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    cell.border = border

items = [
    ('Identificação do paciente', 'Nome completo, matrícula/carteirinha e dados cadastrais conferidos com o convênio.'),
    ('Identificação do atendimento', 'Número da guia, data do atendimento, setor e tipo de procedimento conferidos.'),
    ('Elegibilidade', 'Paciente elegível no convênio na data do atendimento.'),
    ('Convênio', 'Regra específica do convênio validada antes do fechamento da conta.'),
    ('Guia autorizada', 'Existe guia autorizada para o atendimento realizado.'),
    ('Validade da guia', 'A guia estava válida na data do atendimento/procedimento.'),
    ('Senha autorizada', 'A senha informada corresponde ao procedimento executado.'),
    ('Procedimento autorizado', 'Procedimento executado é o mesmo procedimento autorizado e cobrado.'),
    ('Quantidade autorizada', 'Quantidade cobrada está dentro do limite autorizado.'),
    ('Autorização complementar', 'Materiais, medicamentos ou procedimentos adicionais possuem autorização específica.'),
    ('Pedido médico', 'Pedido está legível, datado, assinado e compatível com o procedimento.'),
    ('Relatório técnico', 'Relatório técnico/auditoria está anexado quando exigido.'),
    ('Evolução clínica', 'Evolução comprova necessidade e realização do procedimento.'),
    ('Prescrição', 'Prescrição está assinada, datada e compatível com medicamentos/materiais cobrados.'),
    ('Checagem de enfermagem', 'Administração/execução está registrada e compatível com a cobrança.'),
    ('Laudos e exames', 'Laudos exigidos pelo convênio estão anexados.'),
    ('Termo ou aceite', 'Paciente/responsável assinou documentos exigidos.'),
    ('Assinatura e carimbo', 'Documentos possuem assinatura, carimbo e identificação exigidos.'),
    ('Compatibilidade de cobrança', 'Quantidade, unidade, pacote, material, medicamento e taxa foram conferidos.'),
    ('Pré-auditoria', 'Conta revisada por responsável antes do envio ao faturamento final.'),
]

status_options = 'Conforme,Não conforme,Não se aplica'
dv = DataValidation(type='list', formula1=f'"{status_options}"', allow_blank=True)
ws.add_data_validation(dv)

start_row = 5
for i, (etapa, item) in enumerate(items, start_row):
    ws.cell(row=i, column=1, value=etapa)
    ws.cell(row=i, column=2, value=item)
    for col in range(1, 8):
        cell = ws.cell(row=i, column=col)
        cell.border = border
        cell.font = body_font if col != 1 else bold_font
        cell.alignment = Alignment(vertical='top', wrap_text=True)
    dv.add(ws.cell(row=i, column=3))

ws.freeze_panes = 'A5'
ws.auto_filter.ref = f'A4:G{start_row + len(items) - 1}'

widths = [24, 64, 18, 22, 24, 18, 42]
for idx, width in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(idx)].width = width

for row in range(5, start_row + len(items)):
    ws.row_dimensions[row].height = 38

# Aba de travas obrigatórias
ws2 = wb.create_sheet('Travas obrigatórias')
ws2.merge_cells('A1:D1')
ws2['A1'] = 'Situações que bloqueiam o envio da conta ao faturamento final'
ws2['A1'].font = title_font
ws2['A1'].alignment = Alignment(horizontal='center')
headers2 = ['Motivo de bloqueio', 'Por que bloquear', 'Quem deve corrigir', 'Resolvido?']
for c, h in enumerate(headers2, 1):
    cell = ws2.cell(row=3, column=c, value=h)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal='center', wrap_text=True)
    cell.border = border

blocks = [
    ('Guia vencida', 'Alta probabilidade de glosa por validade.', 'Autorização/recepção'),
    ('Senha divergente', 'Procedimento cobrado pode não estar autorizado.', 'Autorização/faturamento'),
    ('Procedimento não autorizado', 'Glosa tende a ser mantida se não houver autorização formal.', 'Autorização/setor solicitante'),
    ('Ausência de pedido médico', 'Falta comprovação formal da indicação do procedimento.', 'Setor assistencial/recepção'),
    ('Falta de relatório técnico', 'Conta pode ser recusada por ausência de evidência.', 'Auditoria/setor assistencial'),
    ('Falta de assinatura ou carimbo', 'Documento pode ser considerado inválido pelo convênio.', 'Setor responsável pelo documento'),
    ('Divergência entre realizado e cobrado', 'Pode gerar glosa por inconsistência de cobrança.', 'Faturamento/auditoria'),
    ('Quantidade maior que autorizada', 'Excedente pode ser glosado integral ou parcialmente.', 'Autorização/faturamento'),
]

dv2 = DataValidation(type='list', formula1='"Sim,Não"', allow_blank=True)
ws2.add_data_validation(dv2)
for r, row in enumerate(blocks, 4):
    for c, v in enumerate(row, 1):
        ws2.cell(row=r, column=c, value=v)
    for c in range(1, 5):
        cell = ws2.cell(row=r, column=c)
        cell.border = border
        cell.font = body_font if c != 1 else bold_font
        cell.alignment = Alignment(vertical='top', wrap_text=True)
    dv2.add(ws2.cell(row=r, column=4))

for idx, width in enumerate([34, 55, 32, 14], 1):
    ws2.column_dimensions[get_column_letter(idx)].width = width
for row in range(4, 4 + len(blocks)):
    ws2.row_dimensions[row].height = 38

# Aba de indicadores
ws3 = wb.create_sheet('Indicadores mensais')
ws3.merge_cells('A1:D1')
ws3['A1'] = 'Indicadores para acompanhar a redução das glosas'
ws3['A1'].font = title_font
ws3['A1'].alignment = Alignment(horizontal='center')
headers3 = ['Indicador', 'Como medir', 'Meta sugerida', 'Resultado do mês']
for c, h in enumerate(headers3, 1):
    cell = ws3.cell(row=3, column=c, value=h)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal='center', wrap_text=True)
    cell.border = border
indicators = [
    ('Contas bloqueadas antes do faturamento', 'Número de contas retidas por pendência documental ou autorização.', 'Aumentar no início e reduzir após treinamento.'),
    ('Glosa por documentação', 'Valor glosado por ausência ou inconsistência documental.', 'Redução progressiva mensal.'),
    ('Glosa por autorização', 'Valor glosado por guia, senha, validade ou procedimento não autorizado.', 'Redução progressiva mensal.'),
    ('Reincidência por motivo', 'Motivos repetidos por convênio, setor e profissional.', 'Reduzir reincidência dos principais motivos.'),
    ('Tempo de correção de pendência', 'Dias entre bloqueio e regularização da conta.', 'Reduzir tempo médio de correção.'),
    ('Conformidade do checklist', 'Percentual de contas com checklist completo antes do envio.', 'Manter acima de 95%.'),
]
for r, row in enumerate(indicators, 4):
    for c, v in enumerate(row, 1):
        ws3.cell(row=r, column=c, value=v)
    for c in range(1, 5):
        cell = ws3.cell(row=r, column=c)
        cell.border = border
        cell.font = body_font if c != 1 else bold_font
        cell.alignment = Alignment(vertical='top', wrap_text=True)
for idx, width in enumerate([38, 58, 36, 24], 1):
    ws3.column_dimensions[get_column_letter(idx)].width = width
for row in range(4, 4 + len(indicators)):
    ws3.row_dimensions[row].height = 42

# Aba para fixar no setor
ws4 = wb.create_sheet('Versão resumida')
ws4.merge_cells('A1:B1')
ws4['A1'] = 'Versão resumida para fixar no setor'
ws4['A1'].font = title_font
ws4['A1'].alignment = Alignment(horizontal='center')
headers4 = ['Conferência rápida', 'OK']
for c, h in enumerate(headers4, 1):
    cell = ws4.cell(row=3, column=c, value=h)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal='center', wrap_text=True)
    cell.border = border
quick = [
    'Paciente elegível e cadastro correto.',
    'Guia autorizada e dentro da validade.',
    'Senha correta e compatível com o procedimento.',
    'Procedimento realizado igual ao autorizado.',
    'Quantidade cobrada dentro do autorizado.',
    'Pedido médico anexado, legível, datado e assinado.',
    'Relatório técnico/evidência clínica anexado quando exigido.',
    'Prescrição, evolução e checagem compatíveis com a cobrança.',
    'Assinatura, carimbo e aceite conferidos.',
    'Conta revisada pela pré-auditoria antes do envio.',
]
for r, item in enumerate(quick, 4):
    ws4.cell(row=r, column=1, value=item)
    ws4.cell(row=r, column=2, value='☐')
    for c in range(1, 3):
        cell = ws4.cell(row=r, column=c)
        cell.border = border
        cell.font = body_font if c == 1 else Font(size=16, bold=True, color='0B1F3A')
        cell.alignment = Alignment(vertical='center', horizontal='center' if c == 2 else 'left', wrap_text=True)
ws4.column_dimensions['A'].width = 78
ws4.column_dimensions['B'].width = 12
for row in range(4, 4 + len(quick)):
    ws4.row_dimensions[row].height = 34

# Estilo das abas
for sheet in wb.worksheets:
    sheet.sheet_view.showGridLines = False

wb.save(output)
print(output)
