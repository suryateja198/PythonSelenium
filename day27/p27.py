import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

s=Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
d=webdriver.Edge(service=s)
d.get("https://testautomationpractice.blogspot.com/")
d.maximize_window()


# a=ActionChains(d)
# min_s=d.find_element(By.XPATH,"//div[@id='HTML7']//span[1]")
# max_s=d.find_element(By.XPATH,"//div[@id='HTML7']//span[2]")
# print(min_s.location,max_s.location)
# a.drag_and_drop_by_offset(min_s,-44,0).perform()
# print(min_s.location)
# a.drag_and_drop_by_offset(max_s,115,0).perform()
# print(max_s.location)
# time.sleep(3)









































