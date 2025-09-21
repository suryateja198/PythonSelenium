import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import  By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
loc=os.getcwd()
from selenium.webdriver.chrome.service import Service
s = Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
d=webdriver.Chrome(service=s)
d.get("https://testautomationpractice.blogspot.com/")
d.maximize_window()
a=d.find_element(By.XPATH,"//input[@id='singleFileInput']")
# a.click()
a.send_keys(r"D:\pythonselenium_Recap.txt")
time.sleep(3)


# def chrome():
#     from selenium.webdriver.chrome.service import Service
#     s = Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
#     prefernce={"download.default_directory":loc}
#     ops=webdriver.ChromeOptions()
#     ops.add_experimental_option("prefs",prefernce)
#     driver=webdriver.Chrome(service=s,options=ops)
#     return driver
# def edge():
#     from selenium.webdriver.chrome.service import Service
#     s = Service(r"C:\pythondrivers\msedgedriver.exe")
#     preference={"download.default_directory":loc}
#     ops=webdriver.EdgeOptions()
#     ops.add_experimental_option("prefs",preference)
#     driver=webdriver.Edge(service=s,options=ops)
#     return driver
#
# # d=chrome()
# d=edge()
# d.get("https://toolsfairy.com/document-test/sample-docx-files")
# d.maximize_window()
# try:
#     wait = WebDriverWait(d, 10)
#     pdf_link = wait.until(EC.element_to_be_clickable(
#         (By.XPATH, "//a[normalize-space()='Download sample-docx-files-sample-5.docx']")
#     ))
#     pdf_link.click()
#     time.sleep(3)
# except Exception as e:
#     print("❌ Failed to click the PDF link:", e)
#
#
#
#
#
#
#
#
