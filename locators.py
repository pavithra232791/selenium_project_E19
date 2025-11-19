## ID LOCATORS
# from selenium import webdriver
# chrome_driver = webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# # driver.get("https://testautomationpractice.blogspot.com/ ")
# # driver.maximize_window()
# # driver.find_element('id','name').send_keys('pavithra')
# # driver.find_element('id','email').send_keys('pavi@gmail.com')
# # driver.find_element('id','phone').send_keys('9090909890')
# driver.get("https://www.instagram.com/?hl=en")
# driver.maximize_window()
# driver.refresh()

################################################################
######################    NAME LOCATORS    ####################
# from selenium import webdriver
# chrome_driver = webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.get("https://www.facebook.com/r.php?entry_point=login")
# driver.find_element('name','firstname').send_keys('pavithra')
# driver.find_element('name','lastname').send_keys('pradeep')
# driver.find_element('name','reg_email__').send_keys('pavi@gmail.com')
# driver.find_element('name','reg_passwd__').send_keys('pavi@123')
###########################################################################

##########      CLASS NAME LOCATORS       #################
#import time
#from selenium import wedriver
# chrome_driver = webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# driver.find_element('class name','ico-register').click()
# time.sleep(3)
# driver.find_element('class name','ico-login').click()
# time.sleep(3)
# driver.find_element('class name','cart-label').click()
# time.sleep(3)
#########################################################################

###########         LINK TEXT         ##############
# import time
# from selenium import webdriver
# chrome_driver = webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.maximize_window()
# driver.get("https://www.myntra.com/shop/home-living")
# time.sleep(3)
# driver.find_element('link text','Men').click()
# time.sleep(3)
# driver.find_element('link text','Women').click()
# time.sleep(3)
# driver.find_element('link text','Kids').click()
# time.sleep(3)
# driver.find_element('link text','Home').click()
# time.sleep(3)

######################################################################
############   PARTIAL LINK TEXT    ###############
# import time
# from selenium import webdriver
# chrome_driver = webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.maximize_window()
# driver.get("https://demowebshop.tricentis.com/")
# time.sleep(3)
# driver.find_element('partial link text','Books').click()
# time.sleep(3)
# driver.find_element('partial link text','Computers').click()
# time.sleep(3)
# driver.find_element('partial link text','Electronics').click()
# time.sleep(3)
# driver.find_element('partial link text','Apparel').click()
# time.sleep(3)

#################################################################################
###################   CSS SELECTOR    ################
# import time
# from selenium import webdriver
# chrome_driver = webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.maximize_window()
# driver.get("https://www.saucedemo.com/ ")
# driver.find_element('css selector','input[placeholder="Username"]').send_keys("standard_user")
# time.sleep(3)
# driver.find_element('css selector','input[type="password"]').send_keys("secret_sauce")
# time.sleep(3)
# driver.find_element('css selector','input[data-test="login-button"]').click()
# time.sleep(3)

# import time
# from selenium import webdriver
# chrome_driver = webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.maximize_window()
# driver.get("https://www.facebook.com/r.php?entry_point=login")
# time.sleep(3)
# driver.find_element('css selector','input[type="text"]').send_keys('pavithra')
# time.sleep(3)
# driver.find_element('css selector','input[name="lastname"]').send_keys('pradeep')
# time.sleep(3)
# driver.find_element('css selector','input[name="reg_email__"]').send_keys('paviaathera@gmail.com')
# time.sleep(3)
# driver.find_element('css selector','input[name="reg_passwd__"]').send_keys('Pavi@232791')
# time.sleep(3)
# import sqlite3
# a=sqlite3.connect(r"C:\Users\hP\OneDrive\Desktop\comp.db")
# b=a.cursor()
# b.execute('create table company(comp_id num,comp_name char,comp_loc char)')
# b.execute("insert into company values(12305,'SRI INDUSTRIES','chennai')")
# b.execute("insert into company values(24578,'PRADEEP ENTERPRICES','banglore')")
# res=b.execute('select * from company')
# print(list(res))
# a.commit()
# a.close()

######################################################################
#######     XPATH   ########################
# import time
# from selenium import webdriver
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.get("https://www.flipkart.com/")
# time.sleep(3)
# driver.maximize_window()
# #driver.find_element('xpath','//span[text()="Home & Furniture"]').click()
# #time.sleep(3)
# driver.find_element('xpath','//span[text()="Mobiles & Tablets"]').click()
# time.sleep(3)
# #driver.find_element('xpath','//span[text()="TVs & Appliances"]').click()
# #time.sleep(3)
# driver.find_element('xpath','//a[text()="Flights"]').click()
# time.sleep(3)

######################################################################################
##################  GROUPING  USING XPATH ----GROUPING  ########################
# import time
# from selenium import webdriver
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.get("file:///C:/Users/hP/OneDrive/Desktop/SELENIUM/css_selector.html")
# driver.maximize_window()
# time.sleep(2)
# driver.find_element('xpath','(//input[@name="fname"])[1]').send_keys("PAVITHRA")
# time.sleep(3)
# driver.find_element('xpath','(//input[@name="fname"])[2]').send_keys("AATHERA")
# time.sleep(3)
# driver.find_element('xpath','(//input[@name="fname"])[3]').send_keys("TAAK")
# time.sleep(3)
# driver.find_element('xpath','(//input[@name="mname"])[1]').send_keys("PRADEEP")
#
# time.sleep(3)
# driver.find_element('xpath','(//input[@name="mname"])[2]').send_keys("VENKATESAN")
# time.sleep(3)
# driver.find_element('xpath','(//input[@name="mname"])[3]').send_keys("JOHN")
# time.sleep(3)
# driver.find_element('xpath','(//input[@name="lname"])[1]').send_keys("ALLEN")
# time.sleep(3)
# driver.find_element('xpath','(//input[@name="lname"])[2]').send_keys("DHONI")
# time.sleep(3)
# driver.find_element('xpath','(//input[@name="lname"])[3]').send_keys("AKA")
# time.sleep(3)
#
# driver.find_element('xpath','//input[@type="text"]').send_keys("PRAPA")
# time.sleep(3)
# driver.find_element('xpath','//input[@type="password"]').send_keys("Pravi@123")
# time.sleep(3)


