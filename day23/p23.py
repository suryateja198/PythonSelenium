import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import  By
from selenium.webdriver.support.select import Select

s = Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
d=webdriver.Chrome(service=s)
d.get("https://testautomationpractice.blogspot.com/")
d.maximize_window()

# a=Keys.CONTROL+Keys.RETURN
# d.find_element(By.LINK_TEXT,"Udemy Courses").send_keys(a)
# d.switch_to.new_window('Tab')
# d.get("https://testautomationpractice.blogspot.com/")

cookies=d.get_cookies()
print(len(cookies))
d.add_cookie({"name":"var", "value":"1234"})
cookies=d.get_cookies()
print(len(cookies))
# print(cookies)

for c in cookies:
    print(c.get('name'))
d.delete_cookie('var')
cookies=d.get_cookies()
print(len(cookies))
d.delete_all_cookies()



# time.sleep(5)