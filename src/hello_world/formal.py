"""A more formal way to greet someone.

This module builds on [`Greeting`][hello_world.Greeting] from the package root,
and it is a second module page on the documentation site.
"""

from hello_world.greeting import Greeting


def greet_politely(name: str, *, title: str = "Dr.") -> Greeting:
    """Greet one person with a title, such as `"Good day, Dr. Ada."`.

    This is the formal counterpart of [`greet`][hello_world.greet].

    Args:
        name: The name of the person to greet.
        title: The title to put before the name.

    Returns:
        A [`Greeting`][hello_world.Greeting] whose recipient is `name`, without
        the title.

    Examples:
        >>> greet_politely("Ada").text
        'Good day, Dr. Ada.'
        >>> greet_politely("Ada", title="Prof.").text
        'Good day, Prof. Ada.'
    """
    return Greeting(recipient=name, text=f"Good day, {title} {name}.")
