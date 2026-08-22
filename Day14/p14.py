# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.select import Select
# import time
# s=Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
# d=webdriver.Chrome(service=s)
# d.get("https://testautomationpractice.blogspot.com/")
# d.maximize_window()
# v=d.execute_script("return window.pageYOffset;")
# print("value",v)
# dropd=d.find_element(By.XPATH,"//select[@id='country']")
# d.execute_script("arguments[0].scrollIntoView();",dropd)
# v=d.execute_script("return window.pageYOffset;")
# print("value",v)
# drop=Select(dropd)
#
# drop.select_by_visible_text("India")
# time.sleep(5)
# # a=d.find_elements(By.XPATH,"//input[contains(@id,'day')]")
# # print(len(a))
# # time.sleep(10)


def leap(n):
    if n%400==0 or (n%4==0  and n%100!=0):
        return True
    else:
        return False
for i in range(100,2030):
    if leap(i) is True:
        print(i, end=" ")

