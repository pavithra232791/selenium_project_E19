# # # from selemiu, import webdriver
# # opts
# from selenium import webdriver
# opts=webdriver.EdgeOptions()
# opts.add_experimental_option("detach",True)
# driver=webdriver.Edge(opts)
import time
from selenium import webdriver
chrome_driver=webdriver.Chrome()
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
driver.get("https://www.myntra.com")
driver.maximize_window()
# time.sleep(5)
#driver.back()
#.sleep(5)
#driver.forward()
# print(driver.current_url)
# print(driver.title)
# print(driver.name)
# driver.minimize_window()
driver.save_screenshot(r'C:\Users\hP\PycharmProjects\selenium_training\screenshot\myn_ss1.png')



#driver.quit()



