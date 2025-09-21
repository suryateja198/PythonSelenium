import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

s=Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
d=webdriver.Edge(service=s)
d.implicitly_wait(10)
d.get("https://testautomationpractice.blogspot.com/")
d.maximize_window()
act=ActionChains(d)
Home=d.find_element(By.XPATH,"//div[@id='PageList2']//a[normalize-space()='Home']")
udemy_course=d.find_element(By.XPATH,"//a[normalize-space()='Udemy Courses']")
online_training=d.find_element(By.XPATH,"//a[normalize-space()='Online Trainings']")

act.move_to_element(Home).perform()
time.sleep(3)
act.move_to_element(udemy_course).perform()
time.sleep(3)
act.move_to_element(online_training).perform()
time.sleep(3)

# d.find_element(By.XPATH,"//input[@id='field1']").clear()
# d.find_element(By.XPATH,"//input[@id='field1']").send_keys("hello suryateja")
# m=d.find_element(By.XPATH,"//button[normalize-space()='Copy Text']")
# act.double_click(m).perform()
# time.sleep(4)

# pri_rang=d.find_element(By.XPATH,"//label[normalize-space()='Price range:']")
# d.execute_script("arguments[0].scrollIntoView();",pri_rang)
# time.sleep(4)



# d.execute_script("window.scrollBy(0,1000)","")
# v=d.execute_script("return window.pageYOffset;")
# print("no of pixels moved",v)


# d.execute_script("window.scrollBy(0,document.body.scrollHeight)")
# v=d.execute_script("return window.pageYOffset;")
# print("no of pixels moved",v)
# time.sleep(2)
# d.execute_script("window.scrollBy(0,-document.body.scrollHeight)")
# v=d.execute_script("return window.pageYOffset;")
# print("no of pixels moved",v)
# time.sleep(3)