import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver import Keys
s=Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
d=webdriver.Chrome(service=s)
# d.get("https://testautomationpractice.blogspot.com/")
d.get("https://onlinetext.compare/")
d.maximize_window()

act=ActionChains(d)




# f1=d.find_element(By.XPATH,"//textarea[@id='text1']")
# f1.clear()
# f1.send_keys("hello suryateja")
#
# f2=d.find_element(By.XPATH,"//textarea[@id='text2']")
#
# act.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
# act.key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()
# for i in range(5):
#     act.key_down(Keys.TAB).perform()
# # d.find_element(By.XPATH,"//textarea[@id='text2']").click()
# act.key_down(Keys.CONTROL).send_keys("v").key_up(Keys.CONTROL).perform()
# time.sleep(5)




#slider practice
# minl=d.find_element(By.XPATH,"//div[@id='HTML7']//span[1]")
# print(minl.location)
# act.drag_and_drop_by_offset(minl,10,0).perform()
# print(minl.location)
# time.sleep(4)
# maxl=d.find_element(By.XPATH,"//div[@id='HTML7']//span[2]")
# print(maxl.location)
# act.drag_and_drop_by_offset(maxl,-70,0).perform()
# print(maxl.location)
# time.sleep(4)













#drag and drop
# src=d.find_element(By.XPATH,"//div[@id='draggable']")
# dest=d.find_element(By.XPATH,"//div[@id='droppable']")
# act.drag_and_drop(src,dest).perform()
# time.sleep(5)







# a=d.find_element(By.XPATH,"//button[normalize-space()='Point Me']")
# mob=d.find_element(By.XPATH,"//a[normalize-space()='Mobiles']")
# lap=d.find_element(By.XPATH,"//a[normalize-space()='Laptops']")


# act.move_to_element(a).move_to_element(mob)
# time.sleep(5)
# act.move_to_element(lap).perform()
# time.sleep(5)
# f1=d.find_element(By.XPATH,"//input[@id='field1']")
# f1.clear()
# f1.send_keys("welcome")
# time.sleep(5)
# doub_clk=d.find_element(By.XPATH,"//button[normalize-space()='Copy Text']")
# act.double_click(doub_clk).perform()
# time.sleep(5)






























#find no of rows and columsn

# N_row=len(d.find_elements(By.XPATH,"//table[@name='BookTable']//tbody/tr"))
# N_col=len(d.find_elements(By.XPATH,"//table[@name='BookTable']//tbody/tr/th"))
# print(N_row,N_col,end='\n')
#
# #print all the table data
# for i in range(2,N_row+1):
#     for j in range(1,N_col+1):
#         data=d.find_element(By.XPATH,f"//table[@name='BookTable']//tbody/tr[{i}]//td[{j}]").text
#         print(data,end=",")
#     print()
#print the specific table data
# p=d.find_element(By.XPATH,"//table[@name='BookTable']//tbody/tr[2]//td[3]").text
# print(p)



# day=d.find_elements(By.XPATH,"//input[contains(@id,'day')]")
# for i in day:
#     print(i.get_attribute('id'))
#     if i.get_attribute('id')=="sunday":
#         if i.is_selected():
#             print("day is already clicked")
#         else:
#             i.click()
# time.sleep(2)
# for i in day:
#     print(i.get_attribute('id'))
#     if i.get_attribute('id')=="sunday":
#         if i.is_selected():
#             print("day is already clicked")
#         else:
#             i.click()
#
#
#
#

# # d.find_element(By.XPATH,"//button[@id='alertBtn']").click()
# d.find_element(By.XPATH,"//button[@id='promptBtn']").click()
#
# a=d.switch_to.alert
# time.sleep(2)
# print(a.text)
# # a.accept()
# a.send_keys("sudryateja")
# time.sleep(2)
# print(a.text)
# a.accept()
# time.sleep(2)