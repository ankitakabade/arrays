import importlib.util
import os

# Load local array.py even though name conflicts with built-in module
file_path = os.path.join(os.path.dirname(__file__), "array.py")
spec = importlib.util.spec_from_file_location("array_local", file_path)
array_local = importlib.util.module_from_spec(spec)
spec.loader.exec_module(array_local)

# Import the function from your file
process_scores = array_local.process_scores


def test_process_scores():
    numbers = [10, 20, 30, 40]

    total, average, maximum, minimum = process_scores(numbers)

    assert total == 100
    assert average == 25
    assert maximum == 40
    assert minimum == 10