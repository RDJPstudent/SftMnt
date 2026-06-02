import pytest
from functions import add, minus
# Unit Testing is
# Unit Testing is Testing bhvr of function, module, component
# If you ain't testing bhvr, you aint testing
'''
This is to test the functions!
'''
#test case for add function
def test_add():
        result = add(2, 3)
        assert result == 5

def test_minus():
        result = minus(5, 2)
        assert result == 3

# AAA-pattern: Arrange, Action (Invoke), Assert.
# Create a fixture to reduce exessive coding. It's a function. 
# We are returning a data structurev .