import pytest

from stack import Stack


def test_new_stack_is_empty():
    assert Stack().size() == 0


def test_push_adds_an_item():
    stack = Stack()
    stack.push("a")
    assert stack.size() == 1


def test_pop_returns_last_item_pushed():
    stack = Stack()
    stack.push("a")
    stack.push("b")
    assert stack.pop() == "b"
    assert stack.pop() == "a"


def test_pop_on_empty_stack_raises():
    with pytest.raises(IndexError, match="stack is empty"):
        Stack().pop()


def test_peek_shows_top_without_removing_it():
    stack = Stack()
    stack.push("a")
    stack.push("b")
    assert stack.peek() == "b"
    assert stack.size() == 2


def test_peek_on_empty_stack_raises():
    with pytest.raises(IndexError, match="stack is empty"):
        Stack().peek()
