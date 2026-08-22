import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.keys import Keys


options = webdriver.ChromeOptions()
options.add_argument("--disable-notifications")
ser=Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=ser,options=options)

driver.get("https://testautomationpractice.blogspot.com/")
driver.implicitly_wait(10)
driver.maximize_window()
act=ActionChains(driver)
v=driver.find_element(By.XPATH,"//div[@id='PageList2']//a[normalize-space()='Home']")
act.key_down(Keys.CONTROL).click(v).key_up(Keys.CONTROL).perform()
window_id=driver.window_handles
for i in window_id:
    driver.switch_to.window(i)
    time.sleep(5)




# f=driver.find_element(By.XPATH,"//button[normalize-space()='Copy Text']")
# # driver.execute_script("arguments[0].scrollIntoView();",f)
# # driver.execute_script("window.scrollBy(0,1400)",'')
# v=driver.execute_script("return window.pageYOffset;",'')
# print("pixels values",v)
# time.sleep(2)
# act=ActionChains(driver)
# min=driver.find_element(By.XPATH,"//div[@id='HTML7']//span[1]")
# des=driver.find_element(By.XPATH,"//div[@id='droppable']")
# driver.execute_script("arguments[0].scrollIntoView();",des)
# print(min.location)
# act.drag_and_drop_by_offset(min,100,0).perform()
# print(min.location)

# src=driver.find_element(By.XPATH,"//div[@id='draggable']")
# des=driver.find_element(By.XPATH,"//div[@id='droppable']")
# act.drag_and_drop(src,des).perform()
# time.sleep(5)

# parent = driver.current_window_handle
#
# driver.find_element(By.ID, "PopUp").click()
#
# # Switch to the new window
# for window in driver.window_handles:
#     if window != parent:
#         driver.switch_to.window(window)
#         print(driver.title)
#         driver.close()
# time.sleep(5)
# # Back to parent window
# driver.switch_to.window(parent)
#
# print(driver.title)



# rows=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr"))
# col=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr[1]/th"))
# for i in range(2,rows+1):
#         author=driver.find_element(By.XPATH,f"//table[@name='BookTable']//tr[{i}]/td[2]")
#         if author.text=="Mukesh":
#             e=driver.find_element(By.XPATH,f"//table[@name='BookTable']//tr[{i}]/td[3]")
#             print(author.text,"        ",e.text)
#


# optionss=Select(driver.find_element(By.ID,"colors"))
# # optionss.select_by_visible_text('Yellow')
#
# o=optionss.options
# for i in o:
#     print(i.text)

# days=driver.find_elements(By.XPATH,"//input[contains(@id,'day')]")
# for i in days:
#     if i.get_attribute("id")=="saturday":
#         driver.execute_script("arguments[0].scrollIntoView();",i)
#         i.click()



# links=driver.find_elements(By.TAG_NAME,"a")
# count=0
# for i in links:
#     url=i.get_attribute('href')
#
#     try:
#         res = requests.head(url)
#     except:
#         None
#     if res.status_code>=400:
#         print("broken links",url)
#         driver.execute_script("arguments[0].scrollIntoView();",i)
#         count+=1
#
# time.sleep(2)
# print(count)

