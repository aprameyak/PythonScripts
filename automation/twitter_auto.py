from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time

PATH = "C:\\Program Files (x86)\\chromedriver.exe"
driver = webdriver.Chrome(PATH)

def tweet_message(message):
    driver.get("https://twitter.com/?lang=en")
    user_Xpath = "///div/div/div/main/div/div/div/div[1]/div[1]/div/form/div/div[1]/div/label/div/div[2]/div/input"
    user_Xpath.send_keys(message)

if __name__ == "__main__":
    message = input("Enter your tweet: ")
    tweet_message(message)
    time.sleep(5)  # Wait to see the result
    driver.quit() 