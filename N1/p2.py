from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


s=Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
d=webdriver.Chrome(service=s)
# d.implicitly_wait(10)
d.get("https://testautomationpractice.blogspot.com/")
wait=WebDriverWait(d,10)
wait.until(EC.presence_of_element_located((By.XPATH,"//h2[text()='Mousee Hover']")))
d.find_element(By.XPATH,"//button[normalize-space()='START']")