# import time
# from selenium import webdriver
# chrome_driver = webdriver.Chrome()
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.get("https://www.linkedin.com/")
# driver.maximize_window()
# time.sleep(5)
# ele=driver.find_element('xpath','//iframe[@title="Sign in with Google Button"]')
# time.sleep(5)
# driver.switch_to.frame(ele)
# time.sleep(5)
# driver.find_element('xpath','//span[text()="Continue with Google"]').click()
# time.sleep(5)
# driver.switch_to.parent_frame()
##--------------------------------------------------------------------------------------------
###################    EXAMPLE --2 ######################
import time
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains

opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver=webdriver.Chrome(opts)
obj=ActionChains(driver)

driver.get("https://www.linkedin.com/")
driver.maximize_window()
ele=driver.find_element('xpath','//h2[contains(text(),"In it to chase")]')
time.sleep(2)
obj.scroll_to_element(ele).perform()
frame1=driver.find_element('xpath','//iframe[@title="Gayatri Iyer: In it to chase my dream | #InItTogether"]')
time.sleep(2)
driver.switch_to.frame(frame1)
time.sleep(2)
driver.find_element('xpath','//button[@title="Play"]').click()
time.sleep(2)
driver.switch_to.parent_frame()


