# example-hello-world

`example-hello-world` is a small Python library with no real use. It exists so that ASPEN-NET's documentation site has something to publish, and so that people can see what a documented library should look like. The Python package inside it is called `hello_world`.

The library turns a name into a greeting:

```python
>>> from hello_world import greet
>>> greet("Ada").text
'Hello, Ada!'
```

It has three public pieces:

| Name | What it is |
|---|---|
| `hello_world.Greeting` | A frozen dataclass (a class that cannot be changed after it is created) holding who was greeted and the words of the greeting |
| `hello_world.greet` | Makes a plain `Greeting` from a name |
| `hello_world.formal.greet_formally` | Makes a `Greeting` with a title, in a second module so the site shows more than one module page |

[`example-hello-friends`](https://github.com/quantum-aspen/example-hello-friends) builds on this library. Its documentation links into this library's pages.

## Documentation in the code

Every public module, class, function and field has a docstring (a comment in a fixed place that tools can read) in the Google style. Each one has type hints, an `Examples:` section where it helps, and links to other objects by their Python name, such as `[Greeting][hello_world.Greeting]`. The documentation site checks those links when it builds, so a renamed or removed object fails the build instead of leaving a dead link.

These docstrings are the only documentation this library holds. The library has no site configuration of its own.

## Tasks

[mise](https://mise.jdx.dev) installs the tools this repository needs, at the versions pinned in `mise.toml`, and runs the repository's tasks. After installing mise, run `mise install` once, then:

| Task | What it does |
|---|---|
| `mise run test` | Runs the tests with pytest, including the examples in the docstrings |
| `mise run lint` | Checks the code with ruff, a linter (a tool that flags likely bugs and style problems) and formatter, without changing anything |
| `mise run format` | Fixes what ruff can fix and formats the code |
| `mise run check` | Runs `lint` and `test`. Continuous integration (CI, the checks GitHub runs automatically) runs this task |
| `mise run docs` | Serves the central documentation site on this computer, with this working copy of the library in it |

## How the documentation reaches the site

The central site lives in [`aspen-docs`](https://github.com/quantum-aspen/aspen-docs). It builds the API reference for every ASPEN-NET library from that library's source code.

- **While you edit.** `mise run docs` clones `aspen-docs` into `.docs-site/`, which git ignores, or updates the clone if it is already there. It then serves the site with this working copy in place of the released version of the library, so unreleased docstrings show up. To use a different copy of `aspen-docs`, set `ASPEN_DOCS_REPO` to its address or path.
- **On a pull request.** `.github/workflows/docs.yml` calls a workflow that is shared by all libraries and kept in `aspen-docs`. It builds the whole site with the pull request's code, publishes a preview, and comments the preview's address on the pull request. A broken reference fails the check.
- **On a release.** When a release is published, the same workflow tells `aspen-docs`, which opens a pull request that moves its pointer to the new release tag. A person reviews and merges that pull request, and merging publishes the site.

`.github/workflows/ci.yml` runs `mise run check` on every push and pull request.
