import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import  By
from selenium.webdriver import Keys


s = Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
d=webdriver.Chrome(service=s)
d.get("https://testautomationpractice.blogspot.com/")
d.maximize_window()
li=Keys.CONTROL+Keys.RETURN
d.find_element(By.XPATH,"//a[normalize-space()='Udemy Courses']").send_keys(li)
time.sleep(5)

w=d.window_handles
# d.switch_to.new_window("tab")
d.switch_to.window(w[1])
time.sleep(2)
d.switch_to.window(w[0])
time.sleep(5)