import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

s=Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
d=webdriver.Edge(service=s)
d.get("https://testautomationpractice.blogspot.com/")
d.maximize_window()
yy="2027"
mm="November"
dat="5"

# datepicker1
d.find_element(By.XPATH,"//input[@id='datepicker']").click()


while True:
    a = d.find_element(By.XPATH, "//span[@class='ui-datepicker-year']")
    b = d.find_element(By.XPATH,"//span[@class='ui-datepicker-month']")
    if a.text==yy :
        break
    elif int(a.text)<int(yy) :
        d.find_element(By.XPATH,"//a[@title='Next']").click()

    else:
        d.find_element(By.XPATH,"//span[@class='ui-icon ui-icon-circle-triangle-w']").click()

    time.sleep(0.2)

day=d.find_elements(By.XPATH,"//body[1]/div[5]/table[1]/tbody[1]/tr//a")
for i in day:
    if i.text=="15":
        i.click()
time.sleep(10)


# # date picker2
# d.find_element(By.XPATH,"//input[@id='txtDate']").click()
#
# yyyy=Select(d.find_element(By.XPATH,"//select[@aria-label='Select year']"))
# yyyy.select_by_visible_text("2015")
#
# mm=Select(d.find_element(By.XPATH,"//select[@aria-label='Select month']"))
# mm.select_by_visible_text("Feb")
#
# day=d.find_elements(By.XPATH,"//body[1]/div[5]/table[1]/tbody[1]/tr//a")
# for i in day:
#     if i.text=="15":
#         i.click()
# time.sleep(10)
