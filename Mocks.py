import unittest
from unittest.mock import patch, Mock
import requests

# Mock is capitalized bc its a class

# Function under test
def get_user_data(user_id):
    #sends an api request to an endpoint
    response = requests.get(f'https://api.example.com/users/{user_id}')
    return response.json()
# In this example, we care about the response


class TestGetUserData(unittest.TestCase):
    # patch decorate used for dependency injection
    @patch('requests.get')
    # we are patching 'request.get'
    # This is also called 'Dependency Injection'
    def test_get_user_data(self, mock_get):

        #'patch' replaces 'requests.get' with a Mock durung the test
        mock_response = Mock()
        
        #Define what .json() should return when called on the mock response
        response_dict = {'name': 'Jane Doe', 'email': 'jane.doe@example.com'}
        mock_response.json.return_value = response_dict


        # Configure the mocked 'request.get' to return our mock response
        mock_get.return_value = mock_response
        # The return value ^

        #Call the function under test
        user_data = get_user_data(1)
        
        #Verify 'request.get' has been called with the correct URL
        mock_get.assert_called_with('https://api.example.com/users/1')
        # Mock is from the assertion class, or vice verse, we needo refinement.
        # A test class should be a Test Suite.

        #assert that the returned mock user data is same as real user data
        self.assertEqual(user_data, response_dict)

if __name__ == '__main__':
    unittest.main()
    #

        
        
    # Objects and Maps are in CURLY BRACES
    # Tuple (has immutable traits)

    #Just throw Test, and it is Pascal case