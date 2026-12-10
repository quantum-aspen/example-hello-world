import dataclasses

import pytest

from hello_world import Greeting, greet
from hello_world.formal import greet_politely


def test_greet_uses_the_name_and_default_punctuation():
    assert greet("Ada") == Greeting(recipient="Ada", text="Hello, Ada!")


def test_greet_accepts_other_punctuation():
    assert greet("Ada", punctuation=".").text == "Hello, Ada."


def test_greeting_cannot_be_changed():
    greeting = greet("Ada")
    with pytest.raises(dataclasses.FrozenInstanceError):
        greeting.text = "Goodbye"  # type: ignore[misc]


def test_greeting_prints_its_text():
    assert str(greet("Ada")) == "Hello, Ada!"


def test_greet_politely_adds_a_title_but_keeps_the_recipient_plain():
    greeting = greet_politely("Ada")
    assert greeting.text == "Good day, Dr. Ada."
    assert greeting.recipient == "Ada"


def test_greet_politely_accepts_another_title():
    assert greet_politely("Ada", title="Prof.").text == "Good day, Prof. Ada."
