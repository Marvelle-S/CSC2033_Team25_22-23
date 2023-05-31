# Created by hnswp at 30/5/2023
Feature: student user
  all features of the user as a student

  Scenario: Working of the hyperlink text on title
    Given I’m in feed page
    When I click on the title of the post
    Then it will show me the full blog of the post

  Scenario: Rating the post
    Given I’m in feed page
    When I click on the rating page
    Then It giving me ability to rate it out of 5


  Scenario: Title redirection is working on profile pages
    Given I’m in profile page
    When I click on title of the posts
    Then it redirects me towards the page of the post



