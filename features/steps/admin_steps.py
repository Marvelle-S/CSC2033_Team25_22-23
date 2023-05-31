from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.by import By


@given("I have logged in as an Admin")
def step_given_logged_in_as_admin(context):

    admin_username_input = context.driver.find_element(By.ID, '{first_name}')
    admin_password_input = context.driver.find_element(By.ID, '{password}')
    admin_username_input.send_keys('Admin')
    admin_password_input.send_keys('Admin!2345')
    login_button = context.driver.find_element(By.ID, 'button is-rounded is-primary mt-6')
    login_button.click()
    raise NotImplementedError("STEP: Given I have logged in as an Admin")


@when("I clicked on the admin button in navigation bar")
def step_when_click_admin_button(context):
    admin_button = context.driver.find_element(By.__class__, 'navbar-item')
    admin_button.click()


@then("it should redirect me towards the navigation bar")
def step_then_redirect_to_navigation_bar(context):
    navigation_bar = context.driver.find_element(By.__class__, 'navbar-end')
    assert navigation_bar.is_displayed()


@when("I’m in admin page")
def step_when_in_admin_page(context):
    admin_page_link = context.driver.find_element(By.__class__, "{{ url_for('admin.admin') }}")
    admin_page_link.click()


@then("I’m able to view the current user log")
def step_then_view_current_user_log(context):
    current_user_log = context.driver.find_element(By.__class__, 'button is-primary is-centered')
    assert current_user_log.is_displayed()


@then("I’m able to delete any user that have registered")
def step_then_delete_registered_user(context):
    user_list = context.driver.find_element(By.__class__, "button is-primary is-centered")
    user_to_delete = user_list.find_element(By.CLASS_NAME, 'user_id')
    delete_button = user_to_delete.find_element(By.CLASS_NAME, 'button is-danger')
    delete_button.click()
    raise NotImplementedError("STEP: Then I’m able to delete any user that have registered")


@then("I can access the security log to see all user attempt")
def step_then_access_security_log(context):
    security_log = context.driver.find_element(By.ID, "test")
    assert security_log.is_displayed()
