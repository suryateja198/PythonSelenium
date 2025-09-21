import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

s=Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
d=webdriver.Edge(service=s)
d.implicitly_wait(10)
d.get("https://www.tutorialspoint.com/selenium/practice/frames.php")
d.maximize_window()
fr1=d.find_element(By.XPATH,"//body//main//iframe[1]")
fr2=d.find_element(By.XPATH,"//body//main//iframe[2]")
d.switch_to.frame(fr1)
d.execute_script("window.scrollBy(0,document.body.scrollHeight)")
time.sleep(3)
d.switch_to.default_content()
f2h=d.find_element(By.XPATH,"//h2[normalize-space()='Iframe 2']")
d.execute_script("arguments[0].scrollIntoView();",f2h)
d.switch_to.frame(fr2)
d.execute_script("window.scrollBy(0,document.body.scrollHeight)")
time.sleep(3)