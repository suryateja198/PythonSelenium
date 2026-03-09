
# import time
# from selenium import webdriver
# from selenium.webdriver import ActionChains, Keys
# from selenium.webdriver.edge.service import Service
# from selenium.webdriver.common.by import By
#
# s = Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
# d = webdriver.Edge(service=s)
# d.implicitly_wait(10)
# d.get("https://testautomationpractice.blogspot.com/")
# d.maximize_window()
#
# home = d.find_element(By.XPATH, "//div[@id='PageList2']//a[normalize-space()='Home']")
# udemy_cour = d.find_element(By.XPATH, "//a[normalize-space()='Udemy Courses']")
# onlin_train = d.find_element(By.XPATH, "//a[normalize-space()='Online Trainings']")
#
# # Open all links in new tabs with CTRL + Click
# act = ActionChains(d)
# act.key_down(Keys.CONTROL).click(home).click(udemy_cour).click(onlin_train).key_up(Keys.CONTROL).perform()
#
# # Iterate over all tabs
# for handle in d.window_handles:
#     d.switch_to.window(handle)
#     time.sleep(2)
#     print("title:", d.title)
#
# time.sleep(3)
# d.quit()
#
#
# # import time
# #
# # from selenium import webdriver
# # from selenium.webdriver import ActionChains, Keys
# # from selenium.webdriver.edge.service import Service
# # from selenium.webdriver.common.by import By
# #
# #
# # s=Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
# # d=webdriver.Edge(service=s)
# # d.implicitly_wait(10)
# # d.get("https://testautomationpractice.blogspot.com/")
# # d.maximize_window()
# # home=d.find_element(By.XPATH,"//div[@id='PageList2']//a[normalize-space()='Home']")
# # udemy_cour=d.find_element(By.XPATH,"//a[normalize-space()='Udemy Courses']")
# # onlin_train=d.find_element(By.XPATH,"//a[normalize-space()='Online Trainings']")
# # act=ActionChains(d)
# # act.move_to_element(home).perform()
# # # time.sleep(3)
# # act.key_down(Keys.CONTROL).click(home).key_up(Keys.CONTROL).perform()
# # act.key_down(Keys.CONTROL).click(udemy_cour).key_up(Keys.CONTROL).perform()
# # act.key_down(Keys.CONTROL).click(onlin_train).key_up(Keys.CONTROL).perform()
# #
# # # time.sleep(3)
# # w=d.window_handles
# # le=len(w)
# # for i in range(le):
# #     d.switch_to.window(w[i])
# #     print("title:-----------")
# #     print(d.title)
# #     # print(d.current_window_handle)
# #
# # time.sleep(3)