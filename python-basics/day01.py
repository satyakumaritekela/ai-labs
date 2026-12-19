def fizzbuzz(n):
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(i)
    return result


def is_palindrome(s):
    cleaned = "".join(s.lower().split())
    return cleaned == cleaned[::-1]


def count_vowels(s):
    return sum(1 for c in s.lower() if c in "aeiou")


def fib(n):
    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result


def classify(x):
    match x:
        case 0:
            return "zero"
        case _ if x < 0:
            return "negative"
        case _ if x < 10:
            return "small"
        case _:
            return "big"


def greet(name, greeting="Hi", *, shout=False):
    message = f"{greeting}, {name}"
    return message.upper() if shout else message


if __name__ == "__main__":
    assert fizzbuzz(5) == [1, 2, "Fizz", 4, "Buzz"]
    assert is_palindrome("Never odd or even")
    assert not is_palindrome("Python")
    assert count_vowels("Forward Deployed") == 5
    assert fib(7) == [0, 1, 1, 2, 3, 5, 8]
    assert [classify(x) for x in (0, -3, 7, 42)] == ["zero", "negative", "small", "big"]
    assert greet("Satya") == "Hi, Satya"
    assert greet("Satya", "Hello", shout=True) == "HELLO, SATYA"
    print("All Day 1 checks passed")
