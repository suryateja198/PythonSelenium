import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import  By
from selenium.webdriver.support.select import Select

s = Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
d=webdriver.Chrome(service=s)
d.get("https://testautomationpractice.blogspot.com/")
d.maximize_window()
act=ActionChains(d)
act.key_down(Keys.CONTROL).send_keys("n").key_down(Keys.RETURN).perform()
time.sleep(5)




# sel=d.find_element(By.XPATH,"//select[@id='colors']")
# s1=Select(sel)
# s1.select_by_visible_text("Green")
# time.sleep(5)


# sel=d.find_element(By.XPATH,"//select[@id='country']")
# s1=Select(sel)
# s1.select_by_visible_text("Japan")
# time.sleep(5)

