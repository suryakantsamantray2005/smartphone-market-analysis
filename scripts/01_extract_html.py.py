from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

path = r"C:\Users\Suryakant\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe"

s = Service(path)
driver = webdriver.Chrome(service=s)
# opening the website smartprix

driver.get("https://www.smartprix.com/")
wait=WebDriverWait(driver,60)

# clicking the mobiles section
mobile = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH,'//*[@id="app"]/nav[2]/ul/li[4]/a')
    )
)
mobile.click()

# filtering the availability
availability = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH,'//*[@id="app"]/main/aside/div/div[5]/div[2]/label[1]/input')
    )
)
availability.click()

availability2 = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH,'//*[@id="app"]/main/aside/div/div[5]/div[2]/label[2]/input')
    )
)
availability2.click()


# clicking the load more option

old_height = driver.execute_script("return document.body.scrollHeight")

while True:
    load_more_xpath = '//*[@id="app"]/main/div[1]/div[2]/div/div[3]'

    wait.until(
        EC.element_to_be_clickable((By.XPATH, load_more_xpath))
    ).click()
    time.sleep(2)
    new_height = driver.execute_script("return document.body.scrollHeight")
    print(old_height)
    print(new_height)
    if new_height == old_height:
        break
    old_height = new_height

html = driver.page_source
with open('smartprix.html','w',encoding='utf-8') as f:
    f.write(html)

input("Press Enter when you want to close Chrome...")

driver.quit()