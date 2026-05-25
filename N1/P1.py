import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
o=Options()
o.add_argument("--log-level=3")
s=Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
d=webdriver.Chrome(service=s,options=o)
d.implicitly_wait(10)
d.get("https://testautomationpractice.blogspot.com/")
d.maximize_window()
time.sleep(2)
butt=d.find_element(By.ID,"male")
d.execute_script("arguments[0].scroll.pageYOffset;",butt)
time.sleep(5)
if butt.is_selected()==False:
    butt.click()
else:
    print("it is already selected")
time.sleep(5)












# T=d.find_element(By.XPATH,"//h2[normalize-space()='Drag and Drop']")
# d.execute_script("arguments[0].scrollIntoView();",T)
# time.sleep(2)
# src=d.find_element(By.XPATH, "//div[@id='draggable']")
# des=d.find_element(By.XPATH, "//div[@id='droppable']")
# act=ActionChains(d)
# act.drag_and_drop(src,des).perform()
# time.sleep(2)
# min=d.find_element(By.XPATH,"//div[@id='HTML7']//span[1]")
# max=d.find_element(By.XPATH,"//div[@id='HTML7']//span[2]")
#
# # d.execute_script("arguments[0].scrollIntoView();",min)
# d.execute_script("window.scrollBy(0,1900)","")
# # value=d.execute_script("return window.pageYOffset;")
# # print(value)
# time.sleep(3)
# print("before cursor moving")
# print(min.location)
# print(max.location)
#
#
# act.drag_and_drop_by_offset(min,-40,0).perform()
# act.drag_and_drop_by_offset(max,120,0).perform()
# print("after cursor moving")
# print(min.location)
# print(max.location)

# but=d.find_element(By.XPATH,"//a[normalize-space()='Hidden Elements & AJAX']")
# d.execute_script("arguments[0].scrollIntoView();",but)
# time.sleep(2)
# # but.send_keys(Keys.CONTROL + Keys.ENTER)
# act=ActionChains(d)
# act.key_down(Keys.CONTROL).click(but).key_up(Keys.CONTROL).perform()
# windowid=d.window_handles
# parent=windowid[0]
# child=windowid[1]
# d.switch_to.window(child)
# time.sleep(5)
# d.switch_to.window(parent)
# time.sleep(5)
# print("title :",d.title)
# print("current_url :",d.current_url)
# print("page_source: ", d.page_source)
# a=d.find_element(By.NAME,"SelectedDate")
# d.execute_script("arguments[0].scrollIntoView();",a)
# time.sleep(5)
# a.click()
# a.send_keys("25/03/2026")
# b=d.find_element(By.ID,"datepicker")
# b.click()
# b.send_keys("03/18/2026")
# male_ra=d.find_element(By.CSS_SELECTOR,"#male")
# d.execute_script("window.scrollBy(0,650)","")
# # d.execute_script("arguments[0].scrollIntoView();",male_ra)
# value=d.execute_script("return window.pageYOffset;")
# print(value)
# time.sleep(2)
# male_ra.click()
# d.find_element(By.LINK_TEXT,"Udemy Courses").click()
# d.back()
# time.sleep(2)
# d.forward()
# time.sleep(2)
# d.back()
# d.refresh()
# d.quit()

