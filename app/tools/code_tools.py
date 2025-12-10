# app/tools/code_tools.py

def count_functions(code: str) -> int:
    return code.count("def ")


def calculate_complexity(code: str) -> int:
    return len([line for line in code.splitlines() if line.strip()])


def detect_issues(code: str) -> int:
    return code.count("TODO")
