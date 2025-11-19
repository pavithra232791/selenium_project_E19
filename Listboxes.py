# import time
#
# from selenium import webdriver
# from selenium.webdriver.support.select import Select
# chrome_driver = webdriver.Chrome()
# driver = webdriver.Chrome()
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.get(r'file:///C:/Users/hP/OneDrive/Desktop/SELENIUM/demo.html')
# driver.maximize_window()
# ele=driver.find_element('xpath','//select[@id="standard_cars"]')
# obj=Select(ele)
# obj.select_by_value("hda")
# time.sleep(3)
# obj.select_by_visible_text('Audi')
# time.sleep(3)
# obj.select_by_index(6)
# time.sleep(3)

##------------------------------------------------------------------------------
##-----------------MULTI SELECT------------------------------------------
import time

from selenium import webdriver
from selenium.webdriver.support.select import Select
chrome_driver = webdriver.Chrome()
driver = webdriver.Chrome()
opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)

# driver.get(r'file:///C:/Users/hP/OneDrive/Desktop/SELENIUM/demo.html')
# driver.maximize_window()
# ele=driver.find_element('xpath','//select[@id="standard_cars"]')
# obj=Select(ele)
# # obj.select_by_value("hda")
# # time.sleep(3)
# # obj.select_by_value('sel')
# # time.sleep(3)
# # obj.select_by_value('jgr')
# # time.sleep(3)
# obj.select_by_index(1)
# time.sleep(2)
# obj.select_by_index(5)
# time.sleep(2)
# obj.select_by_index(2)
# time.sleep(2)
#----------------------------------------------------
driver.get('https://www.irctc.co.in/nget/train-search')
driver.maximize_window()
driver.find_element('xpath','//button[text()="OK"]').click()
time.sleep(3)
driver.find_element('xpath','//div[@role="button"]').click()
time.sleep(3)
driver.find_element('xpath','//li[@role="option"]').click()
time.sleep(3)
