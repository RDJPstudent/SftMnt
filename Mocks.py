import unittest
from unittest.mock import patch, Mock
import requests

# Mock is capitalized bc its a class

# Function under test
def get_user_data(user_id):
    #sends an api request to an endpoint
    response = requests.get(f'https://api.example.com/users/{user-id}')
    return response.json()
# In this example, we care about the response


class TestGetUserData(unittest.TestCase):
    #'patch' replaces 'requests.get' with a Mock durung the test
    mock_response = Mock()
    
    #Define what .json() should return when called on the mock response
    response_dict = {'name': 'Jane Doe', 'email': 'jane.doe@example.com'}

    
# Objects and Maps are in CURLY BRACES
# Tuple (has immutable traits)

#Just throw Test, and it is Pascal case