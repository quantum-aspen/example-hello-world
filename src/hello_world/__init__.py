"""A tiny example library that shows how ASPEN-NET documentation is built.

`hello_world` has no real use. It exists so that the documentation pipeline has
something small to publish. It turns a name into a [`Greeting`][hello_world.Greeting]
with [`greet`][hello_world.greet], and the [`hello_world.formal`][] module does the
same in a more formal tone.

Version 0.1.1 adds only this paragraph. It is there to test that a release
reaches the documentation site.

Examples:
    >>> from hello_world import greet
    >>> greet("Ada").text
    'Hello, Ada!'
"""

from hello_world.greeting import Greeting, greet

__all__ = ["Greeting", "greet"]
