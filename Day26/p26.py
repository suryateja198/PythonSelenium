import time

from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver import ActionChains

s=Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")

d=webdriver.Edge(service=s)

d.get("https://testautomationpractice.blogspot.com/")
d.maximize_window()
time.sleep(5)
# d.find_element(By.ID,"name").send_keys("suryateja")
# d.find_element(By.NAME,"name").send_keys("suryateja")




link = d.find_element(By.LINK_TEXT, "Online Trainings")

# Ctrl + Click → Opens in new tab
ActionChains(d).key_down(Keys.CONTROL).click(link).key_up(Keys.CONTROL).perform()

# Switch to the new tab
d.switch_to.window(d.window_handles[-1])
# d.find_element(By.PARTIAL_LINK_TEXT,"Bl").click()
time.sleep(5)
