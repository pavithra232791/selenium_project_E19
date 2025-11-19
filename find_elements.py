# import time
# from selenium import webdriver
# chrome_driver=webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# time.sleep(2)
# element=driver.find_elements('xpath','//div[@class="footer-menu-wrapper"]//a')
# print(element)
# for element in element:
#     print(element.text)
# time.sleep(2)
########################################################################
############### EXAMPLE 2###############
# import time
# from selenium import webdriver
# chrome_driver=webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# time.sleep(2)
# category=driver.find_elements('xpath','//div[@class="block block-category-navigation"]//a')
# print(category)
# for element in category:
#     print(element.text)
#####################################################################################
############  GET ATTRIBUTE ##########################
# import time
# from selenium import webdriver
# chrome_driver=webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# time.sleep(2)
# value=driver.find_element('xpath','//a[contains(text(),"Gift")]')
# print(value.get_attribute('href'))
# time.sleep(2)
###################################################################################

###################   TO PRINT ALL LINKS IN PAGE ##############################

# import time
# from selenium import webdriver
# chrome_driver=webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/")
# time.sleep(3)
# link=driver.find_elements('tag name','a')
# for link in link:
#     print(link.get_attribute('href'))

##################################################################################
######################


















