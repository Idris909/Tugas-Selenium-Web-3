from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

data_test_login = [('idrismuhamad151093@gmail.co', 'idr!!!!!!s93', 'Invalid login credentials'),
                   ('idrismuhamad151093@gmail.com', 'passwordgagal', 'Invalid login credentials'), 
                   ('idrismuhamad151093@gmail.com', '', 'please fill out this field'), ('', 'idr!!!!!!s93', 'please fill out this field'),  
                   ('', '', 'please fill out this field')]
    
@pytest.mark.parametrize('email, password, errormsg', data_test_login)
def test_login_negatif_1(email, password, errormsg):
    # Scenario/testcase : Login with incorrect email
    # Steps:
    # Buka Browsers
    option = webdriver.ChromeOptions()
    option.add_experimental_option('detach', True)
    option.add_experimental_option('excludeSwitches', ['enable-logging'])

    driver = webdriver.Chrome(options=option)
    driver.implicitly_wait(10)
    driver.maximize_window()

    # Buka apps / URL
    driver.get('https://testapp.idejongkok.com')

    # Input Email
    driver.find_element(By.ID,'email').send_keys(email)

    # Input Password
    driver.find_element(By.ID,'password').send_keys(password)

    # Click Sign in Button
    driver.find_element(By.XPATH, '//button[@type="submit"]').click()

    # Error -> expected result
    error_message = driver.find_element(By.XPATH, '//p[@class="text-red-600 text-sm"]').text 
    assert error_message == errormsg
    
    driver.close()
    
    
def test_login_negatif_2():
    # Scenario/testcase : Login with incorrect email
    # Steps:
    # Buka Browsers
    option = webdriver.ChromeOptions()
    option.add_experimental_option('detach', True)
    option.add_experimental_option('excludeSwitches', ['enable-logging'])

    driver = webdriver.Chrome(options=option)
    driver.implicitly_wait(10)
    driver.maximize_window()

    # Buka apps / URL
    driver.get('https://testapp.idejongkok.com')

    # Input Email
    driver.find_element(By.ID,'email').send_keys('idrismuhamad151093')

    # Input Password
    driver.find_element(By.ID,'password').send_keys('idr!!!!!!s93')

    # Click Sign in Button
    driver.find_element(By.XPATH, '//button[@type="submit"]').click()

    # Error -> expected result
    email_input = driver.find_element(By.ID,'email')
    
    error_notif = driver.execute_script('return arguments[0].validationMessage;', email_input)
    
    assert error_notif == "Please include an '@' in the email address. 'idrismuhamad151093' is missing an '@'."
    
    driver.close()

def test_login_negatif_3(email, password, errormsg):
    # Scenario/testcase : Login with incorrect email
    # Steps:
    # Buka Browsers
    option = webdriver.ChromeOptions()
    option.add_experimental_option('detach', True)
    option.add_experimental_option('excludeSwitches', ['enable-logging'])

    driver = webdriver.Chrome(options=option)
    driver.implicitly_wait(10)
    driver.maximize_window()

    # Buka apps / URL
    driver.get('https://testapp.idejongkok.com')

    # Input Email
    driver.find_element(By.ID,'email').send_keys(email)

    # Input Password
    driver.find_element(By.ID,'password').send_keys(password)

    # Click Sign in Button
    driver.find_element(By.XPATH, '//button[@type="submit"]').click()

    # Error -> expected result
    error_message = driver.find_element(By.XPATH, '//p[@class="text-red-600 text-sm"]').text 
    assert error_message == errormsg
    
    driver.close()