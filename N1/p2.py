import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

s=Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
d=webdriver.Chrome(service=s)
d.get("https://testautomationpractice.blogspot.com/")
d.maximize_window()
d.find_element(By.XPATH,"//input[@id='datepicker']").click()

while True:
    a = d.find_element(By.XPATH, "//span[@class='ui-datepicker-year']").text
    b = d.find_element(By.XPATH,"//span[@class='ui-datepicker-month']").text
    if a=="2027" and b=="April":
        break
    else:
        d.find_element(By.XPATH,"//span[@class='ui-icon ui-icon-circle-triangle-e']").click()

h=d.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']//tr/td/a")
for i in h:
    if i.text==15:
        i.click()




