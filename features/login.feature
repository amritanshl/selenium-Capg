Feature: ACME System 1 Login Functionality

  Scenario: Successful login with correct credentials
    Given I navigate to the ACME login page
    When I enter email "amritanshlal@gmail.com"
    And I enter password "Welcome@123"
    And I check the Remember Me box
    And I click the Login button
    Then I should be navigated to the dashboard
  
  Scenario: Attempt to lgoin with empty fields
    Given I navigate to the ACME login page
    When I click the Login button
    Then I should see a validation error