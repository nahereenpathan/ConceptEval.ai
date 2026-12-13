from app.analysis.ast_parser.python_parser import PythonASTParser

parser = PythonASTParser()


def test_detects_loop():
    code = """
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        print(a)
        a, b = b, a + b
"""
    findings = parser.analyze(code)
    assert findings.uses_loops is True
    assert findings.uses_recursion is False


def test_detects_recursion():
    code = """
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
"""
    findings = parser.analyze(code)
    assert findings.uses_recursion is True
    assert findings.uses_loops is False


def test_detects_nested_loops():
    code = """
def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(len(arr) - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
"""
    findings = parser.analyze(code)
    assert findings.max_loop_nesting_depth == 2
