# Created by hnswp at 30/5/2023
Feature: anonymous user
  function for anonymous

  Scenario: Presence of register and login button in the navigation bar
    Given I launch internet browser
    When I open the LifeED homepage
    Then I verify the button is visible

  Scenario: Log In button is working
    Given I launch Chrome browser
    When I open the LifeED homepage
    And I click on Log In button
    Then I redirected towards the register page

  Scenario: Checking password validation
    Given I’m in registration page
    When I’m entering input for new password
    Then It need to pass the validation checks
