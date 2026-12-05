# funcref

A tiny package that gives a function a reference to itself.

## Installation

```bash
pip install funcref
```

## Usage

Import `funcref` and use it as a decorator:

```python
from funcref import funcref

@funcref
def hello(func):
	print(f"Hello from {func.__name__}.")

hello()
# Hello from hello.
```

The decorated function receives the original function as its first positional argument.

### Arguments and Return Values

All positional arguments, keyword arguments, and return values are preserved:

```python
@funcref
def greet(func, name, greeting="Hello"):
	return f"{greeting}, {name}!"

print(greet("Long"))
# Hello, Long!

print(greet("Long", greeting="Hi"))
# Hi, Long!
```

The decorator uses `functools.wraps` to preserve the original callable's metadata.

## Requirements

- Python >= 3.8

No runtime dependencies.

## License

MIT License. See [LICENSE](https://github.com/Hoang-Long2012/funcref/blob/main/LICENSE) for details.
