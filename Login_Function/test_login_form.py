import pytest
from login_form import LoginForm

#Fresh form for each test
@pytest.fixture
def form(self):
    return LoginForm()

#setup the paramttrized test data for Email Validation
@pytest.mark.parametrized("email", [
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
#validation function is recieving the arguments above
