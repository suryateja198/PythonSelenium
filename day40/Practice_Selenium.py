import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

s=Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
d=webdriver.Chrome(service=s)

d.get("https://testautomationpractice.blogspot.com/")
d.maximize_window()
f=d.find_element(By.XPATH,"//button[@id='confirmBtn']")
d.execute_script("arguments[0].scrollIntoView();",f)
f.click()
a=d.switch_to.alert
time.sleep(2)
a.accept()


time.sleep(5)
d.close()

