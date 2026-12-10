"""The greeting type and the plain function that creates one.

See [`Greeting`][hello_world.greeting.Greeting] and
[`greet`][hello_world.greeting.greet].
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Greeting:
    """A greeting addressed to one person.

    A greeting cannot be changed after it is created, so it is safe to share
    between callers. Create one with [`greet`][hello_world.greeting.greet], or
    directly if you already know both fields.

    Examples:
        >>> Greeting(recipient="Ada", text="Hello, Ada!")
        Greeting(recipient='Ada', text='Hello, Ada!')
    """

    recipient: str
    """The name of the person being greeted, exactly as it was given."""

    text: str
    """The words of the greeting, such as `"Hello, Ada!"`."""

    def __str__(self) -> str:
        """Return the words of the greeting.

        Returns:
            The same string as [`text`][hello_world.greeting.Greeting.text].

        Examples:
            >>> str(Greeting(recipient="Ada", text="Hello, Ada!"))
            'Hello, Ada!'
        """
        return self.text


def greet(name: str, *, punctuation: str = "!") -> Greeting:
    """Greet one person by name.

    Preview test: this sentence exists only on the pull request preview.

    For a more formal greeting, use
    [`greet_formally`][hello_world.formal.greet_formally].

    Args:
        name: The name of the person to greet.
        punctuation: What to put after the name. The default is an exclamation
            mark.

    Returns:
        A [`Greeting`][hello_world.greeting.Greeting] whose recipient is `name`.

    Examples:
        >>> greet("Ada").text
        'Hello, Ada!'
        >>> greet("Ada", punctuation=".").text
        'Hello, Ada.'
    """
    return Greeting(recipient=name, text=f"Hello, {name}{punctuation}")
