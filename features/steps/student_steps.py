from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@given("I’m in the feed page")
def step_given_feed_page(context):
    context.driver = webdriver.Chrome("C:/Users/hnswp/Downloads/chromedriver.exe")
    context.driver.get("http://127.0.0.1:5000/register/feed")


@when("I click on the title of the post")
def step_when_click_post_title(context):
    post_title = context.driver.find_element(By.CLASS_NAME, "tile is-ancestor has-text-centered")
    post_title.click()


@then("it should show me the full blog of the post")
def step_then_show_full_blog(context):
    full_blog = context.driver.find_element(By.CLASS_NAME, "tile is-child topicTiles is-outlined notification")
    assert full_blog.is_displayed()


@when("I click on the rating page")
def step_when_click_rating_page(context):
    rating_page = context.driver.find_element(By.__class__, 'User')
    rating_page.click()


@then("it should provide me the ability to rate it out of 5")
def step_then_provide_rating_ability(context):
    rating_stars = context.driver.find_elements(By.CLASS_NAME, 'User')
    assert len(rating_stars) == 5


@given("I’m in the profile page")
def step_given_profile_page(context):
    context.driver = webdriver.Chrome('C:/Users/hnswp/Downloads/chromedriver.exe')
    context.driver.get('http://127.0.0.1:5000/register/profile')


@when("I click on the title of the post")
def step_when_click_post_title(context):
    post_title = context.driver.find_element(By.CLASS_NAME, 'is-size-2 title')
    post_title.click()


@then("it should redirect me towards the page of the post")
def step_then_redirect_to_post_page(context):
    WebDriverWait(context.driver, 10).until(EC.url_contains("{{ url_for('userAccount.feed_by_topic', topic='Cooking') }}"))