# Created by hnswp at 30/5/2023
Feature: admin management
  all functions of admin

  Scenario: admin navigation bar is working
    Given I have logged in as an Admin
    When I clicked on the admin button in navigation bar
    Then it redirect me towards the navigation bar

  Scenario: presence of current user log
    Given I’m logged in as admin
    When I’m in admin page
    Then I’m able to view the current user log

  Scenario: admin able to delete user in the page
    Given I’m logged in as admin
    When I’m in the admin page
    Then I’m able to delete any user that have registered

  Scenario: Security access visibility
    Given I’m logged in as admin
    When I’m in the admin page
    Then I can access the security log to see all user attempt


