import pytest

from stack import Stack


def test_new_stack_is_empty():
    assert Stack().size() == 0


def test_push_adds_an_item():
    stack = Stack()
    stack.push("a")
    assert stack.size() == 1
