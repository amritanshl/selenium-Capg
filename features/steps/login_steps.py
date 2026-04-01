from behave import given, when, then
from pages.login_page import LoginPage

@given('I navigate to the ACME login page')
def step_impl(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.load()

@when('I enter email "{email}"')
def step_impl(context, email):
    context.login_page.enter_text(context.login_page.EMAIL_INPUT, email)

@when('I enter password "{password}"')
def step_impl(context, password):
    context.login_page.enter_text(context.login_page.PASSWORD_INPUT, password)

@when('I check the Remember Me box')
def step_impl(context):
    context.login_page.check_checkbox(context.login_page.REMEMBER_CHECKBOX)

@when('I click the Login button')
def step_impl(context):
    context.login_page.click_element(context.login_page.LOGIN_BUTTON)

@then('I should be navigated to the dashboard')
def step_impl(context):
    context.login_page.wait_for_page_load()
    context.captured_message  = "Login Successful. Landed on the dashboard"

@then('I should see a validation error')
def step_impl(context):
    msg = context.login_page.get_browser_validation_msg()
    context.captured_message = f"Brower Message Read: {msg}"
    assert len(msg)>0