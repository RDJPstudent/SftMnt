import pytest

# Use what is called a Decorator
'''
The @ is used for decorators (these were used in mobile/web app)
'''
@pytest.fixture
def simple_list():
    return [1, 2, 3, 4, 5]

@pytest.fixture
def simple_dict(): #Key-value pair is a dict (dictionary)
    return {"name": "Jordon", "age": 99}
''' fixtures hold data '''
# Markers are to mark what to test