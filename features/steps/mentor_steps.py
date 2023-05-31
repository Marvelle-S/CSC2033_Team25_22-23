from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@given("I’m logged in as mentor")
def step_given_logged_in_as_mentor(context):
    context.login_page.login_as_mentor()


@when("I clicked on the profile button in navigation bar")
def step_when_click_profile_button(context):
    context.navigation_bar.click_profile_button()


@then("it will redirect me towards the profile page")
def step_then_redirected_to_profile_page(context):
    assert context.current_page == "profile"


@then("it will display my full name, role, and all my posted posts")
def step_then_display_full_name_role_posts(context):
    assert context.profile_page.is_full_name_displayed()
    assert context.profile_page.is_role_displayed()
    assert context.profile_page.are_posts_displayed()
