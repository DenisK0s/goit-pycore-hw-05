from typing import Callable, Iterator
import re

def generator_numbers(text: str) -> Iterator[float]:
    extract_float_pattern = r"(\d+\.\d+)"
    
    matches = re.findall(extract_float_pattern, text)

    for match in matches:
        yield float(match)

def sum_profit(text: str, func: Callable):
    total = 0

    for number in func(text):
        total += number
    
    return total


test_text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(test_text, generator_numbers)

print(f"Загальний дохід: {total_income}")