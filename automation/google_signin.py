from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time

PATH = "C:\\Program Files (x86)\\chromedriver.exe"
driver = webdriver.Chrome(PATH)

def sign_in(email):
    driver.get("https://www.google.com/")
    sign_in = driver.find_element_by_id("gb_70")
    sign_in.click()
    email_id = driver.find_element_by_xpath(
        "/html/body/div[1]/div[1]/div[2]/div/div[2]/div/div/div[2]/div/div[1]/div/form/span/section/div/div/div[1]/div/div[1]/div/div[1]/div")
    email_id.send_keys(email)
    email_id.send_keys(Keys.RETURN)

if __name__ == "__main__":
    # Replace with your email
    email = input("Enter your email: ")
    sign_in(email)
    time.sleep(5)  # Wait to see the result
    driver.quit() 