from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.by import By


@given("I launch internet browser")
def step_given_launch_browser(context):
    context.driver = webdriver.Chrome("C:/Users/hnswp/Downloads/chromedriver.exe")


@when("I open the LifeED homepage")
def step_when_open_homepage(context):
    context.driver.get("http://127.0.0.1:5000/login")


@then("I verify the button is visible")
def step_then_verify_button_visibility(context):
    button = context.driver.find_element(By.__class__, "button is-rounded is-primary mt-6")
    assert button.is_displayed()


@when("I click on Log In button")
def step_when_click_login_button(context):
    login_button = context.driver.find_element(By.__class__, "button is-rounded is-primary mt-6")
    login_button.click()


@then("I redirected towards the register page")
def step_then_redirected_to_register_page(context):
    register_page_url = context.driver.current_url
    assert "register" in register_page_url


@given("I’m in registration page")
def step_given_in_registration_page(context):
    context.driver.get("http://127.0.0.1:5000/register")


@when("I’m entering input for new password")
def step_when_enter_new_password(context):
    password_input = context.driver.find_element(By.__class__, "LoginForm")
    password_input.send_keys("Testing!23")


@then("It needs to pass the validation checks")
def step_then_pass_validation_checks(context):
    validation_message = context.driver.find_element(By.__class__, "RegisterForm")
    assert validation_message.text == "Password meets the requirements"


# Cleanup
def after_scenario(context, scenario):
    if context.driver:
        context.driver.quit()
