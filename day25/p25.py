import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains,Keys


s=Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")

d=webdriver.Chrome(service=s)
d.get("https://testautomationpractice.blogspot.com/")
d.implicitly_wait(10)
d.maximize_window()
a=ActionChains(d)
min=d.find_element(By.XPATH,"//div[@id='HTML7']//span[1]")
print(min.location)
max=d.find_element(By.XPATH,"//div[@id='HTML7']//span[2]")
print(max.location)

a.drag_and_drop_by_offset(min,-100,0).perform()
print(min.location)
time.sleep(4)

a.drag_and_drop_by_offset(min,40,0).perform()
print(min.location)
time.sleep(4)

a.drag_and_drop_by_offset(max,100,0).perform()
print(max.location)
time.sleep(4)

a.drag_and_drop_by_offset(max,-200,0).perform()
print(max.location)
time.sleep(4)












# d.find_element(By.XPATH,"//input[@id='field1']").send_keys("heoo")
# e=d.find_element(By.XPATH,"//button[normalize-space()='Copy Text']")
# a.double_click(e).perform()

# src=d.find_element(By.XPATH,"//div[@id='draggable']")
# trg=d.find_element(By.XPATH,"//div[@id='droppable']")
# a.drag_and_drop(src,trg).perform()
# time.sleep(10)


# d.find_element(By.XPATH,"//input[@id='txtDate']").click()
#
# #month
# m=Select(d.find_element(By.XPATH,"//select[@aria-label='Select month']"))
# m.select_by_visible_text("May")
#
# #year
# y=Select(d.find_element(By.XPATH,"//select[@aria-label='Select year']"))
# y.select_by_visible_text("2021")
#
# rows=d.find_elements(By.XPATH,"//body[1]/div[5]/table[1]/tbody[1]/tr")
# print(len(rows))
# cols=d.find_elements(By.XPATH,"//body[1]/div[5]/table[1]/tbody[1]/tr[1]//td")
# print(len(cols))
# da=d.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']//td")
# for k in da:
#     if k.text=="6":
#         k.click()
#         break



# time.sleep(5)








# d.find_element(By.ID,"alertBtn").click()
# d.find_element(By.ID,"confirmBtn").click()
# d.find_element(By.ID,"promptBtn").click()
# a=d.switch_to.alert
# try:
#     a.send_keys("welcome")
# except Exception as e:
#     print("Cannot send keys to this prompt:", e)
# time.sleep(3)
# a.accept()
# time.sleep(5)







# d.find_element(By.XPATH,"//*[starts-with(@name,'st')]" ).click()
# time.sleep(10)
# d.find_element(By.XPATH,"//*[starts-with(@name,'st')]").click()
# time.sleep(5)


# e=d.find_elements(By.XPATH,"//input[contains(@id,'day')]")
# for i in e:
#     if i.is_selected():
#         print("already selected")
#
#     else:
#         if i.get_attribute('id') == "sunday" or i.get_attribute('id') == "tuesday":
#         # if i.get_attribute('id')== "sunday" or "tuesday":
#             i.click()
# time.sleep(5)




# webel=d.find_element(By.XPATH,"//input[@id='Wikipedia1_wikipedia-search-input']")
# webel.send_keys("selenium")
# d.find_element(By.XPATH,"//input[@type='submit']").click()
#
# res=d.find_elements(By.XPATH,"//div[@id='Wikipedia1_wikipedia-search-results']//a")
#
# for i in res:
#     print(i.text)





# try:
#     wait = WebDriverWait(d, 10)
#     wait.until(EC.presence_of_element_located((By.XPATH,"//*[text()='selenium']")))
#     print("title: ",d.title)
# except:
#     webel=d.find_element(By.XPATH,"//input[@id='Wikipedia1_wikipedia-search-input']")
#     webel.send_keys("selenium")
#     d.find_element(By.XPATH,"//input[@type='submit']").click()
# # time.sleep(4)





