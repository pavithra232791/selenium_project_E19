# import time
# from selenium import webdriver
#
# chrome_driver=webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# #driver.get("https://the-internet.herokuapp.com/basic_auth")
# time.sleep(3)
################## OK POP UP ########################
# driver.find_element('xpath','//button[@id="alertBtn"]').click()
# alert_pop=driver.switch_to.alert
# alert_pop.accept()
############### DISMISS()###############################
# driver.find_element('xpath','//button[@id="confirmBtn"]').click()
# time.sleep(3)
# alert_pop=driver.switch_to.alert
# alert_pop.accept()
################# PROMPT #################
# driver.find_element('xpath','//button[@id="promptBtn"]').click()
# time.sleep(3)
# a=driver.switch_to.alert
# a.send_keys('pavipradeep')
# a.accept()
#############################################################

############### AUTHENTICATION POP UP ######################
# import time
# from selenium import webdriver
# chrome_driver=webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.maximize_window()
# driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")
# time.sleep(3)
#######################################################################33

###############   FILE UPLOAD ################################
# import time
# from selenium import webdriver
# chrome_driver=webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# time.sleep(3)
# file=driver.find_element('xpath','//input[@type="file"]')
# upload=r"C:\Users\hP\OneDrive\Desktop\SELENIUM\selenium.syllabus"
# file.send_keys(upload)
