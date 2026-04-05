# github-first-package

Minimal demo package for testing installation from GitHub with `uv`.

## What it contains

One single Python module:

- `test.py`

That module exposes one function:

- `test()`
- `hello(name=None)`

## Local usage

```python
import test
test.test()
```

or:

```python
from test import test
test()
```

You can also call:

```python
from test import hello
hello("Anders")
```

Expected output:

```text
Hej pa dig!
Hoppas du far en fin dag!
```

For `hello("Anders")`, expected output is:

```text
Hej, Anders!
Hoppas du far en fin dag!
```

## Install from GitHub

After you push this folder to a GitHub repository:

```bash
uv pip install git+https://github.com/<user>/<repo>.git
```

If the package lives in a subdirectory inside a larger repo:

```bash
uv pip install "git+https://github.com/<user>/<repo>.git#subdirectory=github-first-package"
```
