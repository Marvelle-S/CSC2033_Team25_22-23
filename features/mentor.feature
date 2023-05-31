# Created by hnswp at 30/5/2023
Feature: mentor function
  mentor functionality

  Scenario: Profile page displaying full name, role and all the posted posts
    Given I’m logged in as mentor
    When I clicked on the profile button in navigation bar
    Then it will redirect me towards the profile page and displayin full name, role and all the posts that I have posted
