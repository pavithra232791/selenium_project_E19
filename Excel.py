from selenium import webdriver
from openpyxl import Workbook
chrome_driver=webdriver.Chrome()
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
excel_workbook=Workbook()
work_sheet=excel_workbook.active
work_sheet.title='PERSONAL_DATA'
work_sheet['A1']='NAME'
work_sheet['B1']='PLACE'
work_sheet['C1']='EMAIL'
work_sheet['D1']='PHONE_NUMBER'
data_list=[['LAKSHMI','VELLORE','LAK@GMAIL.COM','9809890989'],['PAVITHTA','CHENNAI','PAVI@GMAIL.COM','8789098789'],
           ['PRADEEP','SAUDHI','PRADEEP@GMAIL.COM','8789098782'],['SURYA','MALAYSIA','SURYARAM@GMAIL.COM','7890987890']]
for i in data_list:
    work_sheet.append(i)
    excel_workbook.save(r'C:\Users\hP\PycharmProjects\selenium_training\training\PERSONAL_DATA.xlsx')


