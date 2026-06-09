import pytest
from login_form import LoginForm

#Fresh form for each test
@pytest.fixture
def form():
    return LoginForm()

#setup the parametrized test data for Email Validation
@pytest.mark.parametrize("email", [
    "user@example.com",
    "23456Sharo@example.com",
    "user@crypto.co",
    "user@domain.ai",
    "user@test.org",
    "john.doe@example.com",
    "jane.doe@yahoo.ca",
    "first.last@company.io",
    "user123@sub.domain",
    "alpha.beta@education.edu",
    "test-user@service.net",
    "user+tag@gmail.com",
    "simple@example.co.uk",
    "customer.support@example.com",
    "dev_team@startup.tech"
])
# Assemble, action, assert
#validation function is recieving the arguments above
#Positive
def test_valid_email(form, email):
    assert LoginForm.validate_email(form, email) is True

#Negative
def test_valid_email(form, email):
    assert LoginForm.validate_email(form, email) is False

@pytest.mark.parametrize("email", [
    "su4^%U.comm",
    ""
])

@pytest.mark.parametrize("password", [
    "Password123",
    "JohnB",
    "MyStrongPass1",
    "UpperCase3"
])

# test the validation

def test_valid_password(form, password):
    assert LoginForm.validate_email(form, password) is True