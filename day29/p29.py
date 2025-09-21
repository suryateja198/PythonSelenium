import time

from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

s=Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
d=webdriver.Edge(service=s)

d.get("https://testautomationpractice.blogspot.com/")

# b=d.find_element(By.XPATH,"//button[starts-with(@name,'st')]")
# print(b.text)
# c=d.find_element(By.XPATH,"//button[starts-with(@name,'st')]")
# c.click()
# print(c.text)
d.maximize_window()
# d.find_element(By.XPATH,"//button[@id='alertBtn']").click()
# time.sleep(4)
# a=d.switch_to.alert
# print(a.text)
# a.accept()
# time.sleep(5)

d.find_element(By.XPATH,"//button[normalize-space()='New Tab']").click()
time.sleep(4)
quit()