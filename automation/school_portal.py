from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time

PATH = "C:\\Program Files (x86)\\chromedriver.exe"
driver = webdriver.Chrome(PATH)

def login(username, password, student_id):
    driver.get("https://parents.ewrsd.k12.nj.us/genesis/sis/view?gohome=true")
    print(driver.title)
    
    # Enter username
    username_field = driver.find_element_by_name("j_username")
    username_field.send_keys(username)
    
    # Enter password
    password_field = driver.find_element_by_name("j_password")
    password_field.send_keys(password)
    password_field.send_keys(Keys.RETURN)
    
    # Select student
    student_field = driver.find_element_by_name("fldStudent")
    student_field.click()
    student_field.send_keys(student_id)
    student_field.send_keys(Keys.RETURN)

if __name__ == "__main__":
    # Get credentials from user
    username = input("Enter username: ")
    password = input("Enter password: ")
    student_id = input("Enter student ID: ")
    
    login(username, password, student_id)
    time.sleep(5)  # Wait to see the result
    driver.quit() 