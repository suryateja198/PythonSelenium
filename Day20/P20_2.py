
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
loc= os.getcwd()

def chrom():
    s = Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
    d = webdriver.Chrome(service=s)
    d.implicitly_wait(10)
    preference={"dir":loc}
    op=webdriver.ChromeOptions()
    op.add_experimental_option("pref",preference)
    return d
d=chrom()
d.get("https://sample-files.com/documents/docx/")
d.maximize_window()
wait = WebDriverWait(d, 10)
element = wait.until(EC.presence_of_element_located((By.XPATH, "//a[normalize-space()='Download Basic Text Document']")))
element.click()

# Step 1: Wait and detect iframe
try:
    # Wait for iframe (adjust ID or use partial match if needed)
    ad_iframe = WebDriverWait(d, 10).until(
        EC.presence_of_element_located((By.XPATH, "//iframe[contains(@id, 'aswift')]"))
    )

    # Step 2: Switch to the iframe
    d.switch_to.frame(ad_iframe)
    print("Switched to ad iframe.")

    # Step 3: Locate and click close button (you may need to adjust this selector)
    close_button = WebDriverWait(d, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//div[contains(@id, 'dismiss-button') or contains(@class,'close')]"))
    )
    close_button.click()
    print("Ad closed.")

    # Step 4: Switch back to main content
    d.switch_to.default_content()

except Exception as e:
    print("No ad to close or error occurred:", e)

# import time
#
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import os
# loc= os.getcwd()
#
# def chrom():
#     s = Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
#     d = webdriver.Chrome(service=s)
#     d.implicitly_wait(10)
#     preference={"dir":loc}
#     op=webdriver.ChromeOptions()
#     op.add_experimental_option("pref",preference)
#     return d
#
# d=chrom()
# d.get("https://sample-files.com/documents/docx/")
# d.maximize_window()
# wait = WebDriverWait(d, 10)
# element = wait.until(EC.presence_of_element_located((By.XPATH, "//a[normalize-space()='Download Basic Text Document']")))
# element.click()
# try:
#     d.switch_to.frame("aswift_9")
#     d.find_element(By.XPATH,"//iframe[@id='aswift_9']")
# except:
#     pass  # No alert appeared
#
# time.sleep(5)









# import time
# import os
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# loc = os.getcwd()
#
# def chrom():
#     s = Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
#     op = webdriver.ChromeOptions()
#     op.add_experimental_option("prefs", {"download.default_directory": loc})
#     d = webdriver.Chrome(service=s, options=op)
#     d.implicitly_wait(10)
#     return d
#
# d = chrom()
# d.get("https://sample-files.com/documents/docx/")
# d.maximize_window()
#
# wait = WebDriverWait(d, 15)
#
# # Step 1: Wait for page to load (and optionally wait for any popup to disappear)
# time.sleep(5)  # let ad/popups load and potentially be removed
#
# # Step 2: Locate the element right before clicking it to avoid stale reference
# try:
#     element = wait.until(EC.presence_of_element_located((By.XPATH, "//a[normalize-space()='Download Basic Text Document']")))
#     element.click()
#     # print("Download link clicked.")
#     time.sleep(5)
#
# except Exception as e:
#     print(f"Error while clicking download: {e}")
#
# time.sleep(5)
# d.quit()
