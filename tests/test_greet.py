import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from greet import greet


def test_greet_with_name():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_default_name():
    assert greet() == "Hello, World!"
