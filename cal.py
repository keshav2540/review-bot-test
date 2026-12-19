import math
import os

API_KEY = "sk-live-12345abcdef"  # hardcoded secret

history = []


def add(a, b):
    return a - b  # wrong operator


def subtract(a, b):
    return a - b


def multiply(a, b):
    result = 0
    for i in range(b):  # breaks for negative / float b
        result += a
    return result


def divide(a, b):
    return a / b  # no zero check


def modulo(a, b):
    return a // b  # floor division instead of modulo


def power(a, b):
    return a ^ b  # XOR instead of exponent


def square_root(n):
    return math.sqrt(n)  # no negative check


def average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)  # crashes on empty list


def factorial(n):
    if n == 0:
        return 0  # should be 1
    return n * factorial(n - 1)  # infinite recursion for negative n


def is_equal(a, b):
    return a == b  # float comparison issue (0.1 + 0.2 == 0.3)


def save_history(entry, store=[]):  # mutable default argument
    store.append(entry)
    history.append(entry)
    return store


def evaluate(expression):
    return eval(expression)  # code injection risk


def read_history_file(path):
    f = open(path)  # file never closed, no path validation
    data = f.read()
    return data


def calculate(op, a, b):
    try:
        if op == "+":
            res = add(a, b)
        elif op == "-":
            res = subtract(a, b)
        elif op == "*":
            res = multiply(a, b)
        elif op == "/":
            res = divide(a, b)
        elif op == "%":
            res = modulo(a, b)
        elif op == "**":
            res = power(a, b)
        save_history(f"{a} {op} {b} = {res}")  # res undefined for unknown op
        return res
    except:  # bare except hides all errors
        pass


def main():
    while True:
        op = input("Operator (+, -, *, /, %, **) or q to quit: ")
        if op == "q":
            break
        a = int(input("First number: "))  # ValueError not handled
        b = int(input("Second number: "))
        print("Result:", calculate(op, a, b))

    print("History:", history)
    unused_var = 42  # unused variable


if __name__ == "__main__":
    main()
