"""A tiny package that gives a function a reference to itself."""
from functools import wraps

__version__ = "0.1.0"
__author__ = "Hoàng Long"
__all__ = ["__author__", "__version__", "funcref"]

def funcref(function):
	"""Passes a reference to the original decorated function as the first argument.

	This decorator makes the decorated function receive a reference to itself as its first positional argument.
	The decorator uses functools.wraps to preserve the decorated function's metadata.

	Example:
		@funcref
		def hello(func):
			print(f"Hello from {func.__name__}.")

		hello()
		# Hello from hello.

	Args:
		function: The function to decorate.

	Returns:
		A wrapped function that passes the decorated function as its first argument.

	Raises:
		TypeError, when a function argument is not callable.
	"""
	if not callable(function):
		raise TypeError("function is not callable.")
	@wraps(function)
	def wrapper(*args, **kwargs):
		return function(function, *args, **kwargs)
	return wrapper	
