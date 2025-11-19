import time
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
chrome_driver=webdriver.Chrome()

opts=webdriver.ChromeOptions()
driver=webdriver.Chrome(opts)

opts.add_experimental_option("detach", True)
obj=webdriver.ActionChains(driver)

driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()
handles1=driver.window_handles
print(handles1)
time.sleep(2)
obj.send_keys(Keys.END).perform()
time.sleep(2)
driver.find_element('xpath','//a[text()="Google+"]').click()
handles2=driver.window_handles
print(handles2)
time.sleep(2)
driver.switch_to.window(handles2[1])
time.sleep(3)

driver.find_element('class name','header__search').send_keys('iphone')
time.sleep(2)

