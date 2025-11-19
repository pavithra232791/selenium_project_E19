# import time
# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver=webdriver.Chrome(opts)
# obj=webdriver.ActionChains(driver)
#
# driver.get("https://www.myntra.com/")
# time.sleep(3)
#
# ele=driver.find_element('xpath','(//a[text()="Women"])[1]')
# obj.move_to_element(ele).perform()
# time.sleep(3)
# ele1=driver.find_element('xpath','(//a[text()="Genz"])[1]')
# obj.move_to_element(ele1).perform()
# time.sleep(3)
# ele3=driver.find_element('xpath','(//a[text()="Home"])[1]')
# obj.move_to_element(ele3).perform()
# time.sleep(3)

##################################################################################

###########################    DOUBLE CLICK #############################
# import time
# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver=webdriver.Chrome(opts)
# obj=webdriver.ActionChains(driver)
# driver.get("https://testautomationpractice.blogspot.com/")
# time.sleep(3)
# driver.maximize_window()
# cl=driver.find_element('xpath','//button[text()="Copy Text"]')
# obj.double_click(cl).perform()
# time.sleep(3)
############################################################################
###################   RIGHT CLICK()########################################
# import time
# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver=webdriver.Chrome(opts)
# obj=webdriver.ActionChains(driver)
# driver.get("https://testautomationpractice.blogspot.com/")
# time.sleep(3)
# driver.maximize_window()
#obj.context_click().perform()

##########################################################################

##########################   SCROLL OPERATION  ###########################
import time
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver=webdriver.Chrome(opts)
obj=webdriver.ActionChains(driver)
driver.get("https://testautomationpractice.blogspot.com/")
time.sleep(3)
driver.maximize_window()
obj.send_keys(Keys.PAGE_DOWN).perform()
time.sleep(3)
obj.send_keys(Keys.PAGE_DOWN).perform()
time.sleep(3)
obj.send_keys(Keys.PAGE_DOWN).perform()
time.sleep(3)
obj.send_keys(Keys.PAGE_UP).perform()
time.sleep(3)
obj.send_keys(Keys.PAGE_UP).perform()
time.sleep(3)
obj.send_keys(Keys.PAGE_DOWN).perform()
time.sleep(3)
obj.send_keys(Keys.END).perform()
time.sleep(3)
obj.send_keys(Keys.HOME).perform()
time.sleep(3)
ele=driver.find_element('xpath','//h2[text()="Dynamic Web Table"]')
obj.scroll_to_element(ele).perform()