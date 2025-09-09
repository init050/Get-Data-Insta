from openpyxl import Workbook

wb = Workbook()
ws = wb.active

ws['A1'] = 'x' 
wb.save('a.xlsx')

