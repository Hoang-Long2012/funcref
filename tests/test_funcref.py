import pytest

from funcref import funcref


class TestFuncref:
	def test_passes_original_function(self):
		def function(func):
			return func

		decorated = funcref(function)

		assert decorated() is function

	def test_passes_function_as_first_argument(self):
		def function(func, value):
			return func, value

		decorated = funcref(function)

		result = decorated(42)

		assert result == (function, 42)

	def test_preserves_positional_arguments(self):
		def function(func, *args):
			return func, args

		decorated = funcref(function)

		result = decorated(1, 2, 3)

		assert result == (function, (1, 2, 3))

	def test_preserves_keyword_arguments(self):
		def function(func, **kwargs):
			return func, kwargs

		decorated = funcref(function)

		result = decorated(value=42)

		assert result == (function, {"value": 42})

	def test_preserves_mixed_arguments(self):
		def function(func, *args, **kwargs):
			return func, args, kwargs

		decorated = funcref(function)

		result = decorated(1, 2, value=3)

		assert result == (function, (1, 2), {"value": 3})

	def test_preserves_return_value(self):
		def function(func):
			return object()

		decorated = funcref(function)

		assert decorated() is not None

	def test_preserves_exceptions(self):
		error = ValueError("test")

		def function(func):
			raise error

		decorated = funcref(function)

		with pytest.raises(ValueError) as exc_info:
			decorated()

		assert exc_info.value is error

	def test_preserves_function_name(self):
		def original_function(func):
			pass

		decorated = funcref(original_function)

		assert decorated.__name__ == original_function.__name__

	def test_preserves_function_docstring(self):
		def original_function(func):
			"""Original docstring."""

		decorated = funcref(original_function)

		assert decorated.__doc__ == original_function.__doc__

	def test_preserves_function_module(self):
		def original_function(func):
			pass

		decorated = funcref(original_function)

		assert decorated.__module__ == original_function.__module__

	def test_preserves_function_qualname(self):
		def original_function(func):
			pass

		decorated = funcref(original_function)

		assert decorated.__qualname__ == original_function.__qualname__

	def test_preserves_function_annotations(self):
		def original_function(func: object) -> str:
			return "test"

		decorated = funcref(original_function)

		assert decorated.__annotations__ == original_function.__annotations__

	def test_preserves_function_dict(self):
		def original_function(func):
			pass

		original_function.custom_attribute = "test"

		decorated = funcref(original_function)

		assert decorated.custom_attribute == "test"

	def test_rejects_non_callable(self):
		with pytest.raises(TypeError, match="function is not callable\\."):
			funcref(42)

	def test_rejects_none(self):
		with pytest.raises(TypeError, match="function is not callable\\."):
			funcref(None)

	def test_rejects_string(self):
		with pytest.raises(TypeError, match="function is not callable\\."):
			funcref("not a function")

	def test_rejects_object(self):
		with pytest.raises(TypeError, match="function is not callable\\."):
			funcref(object())

	def test_supports_callable_objects(self):
		class Callable:
			def __call__(self, func):
				return func

		instance = Callable()
		decorated = funcref(instance)

		assert decorated() is instance

	def test_supports_multiple_calls(self):
		def function(func, value):
			return func, value

		decorated = funcref(function)

		assert decorated(1) == (function, 1)
		assert decorated(2) == (function, 2)
		assert decorated(3) == (function, 3)

	def test_supports_recursive_reference(self):
		def function(func, value):
			if value == 0:
				return 0
			return func(func, value - 1)

		decorated = funcref(function)

		assert decorated(5) == 0

	def test_wrapper_is_not_original_function(self):
		def function(func):
			return func

		decorated = funcref(function)

		assert decorated is not function

	def test_wrapper_points_to_original_function(self):
		def function(func):
			return func

		decorated = funcref(function)

		assert decorated.__wrapped__ is function