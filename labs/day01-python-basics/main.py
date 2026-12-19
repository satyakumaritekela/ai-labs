def fizzbuzz(n):
    pass


def is_palindrome(s):
    pass


def count_vowels(s):
    pass


def fib(n):
    pass


def classify(x):
    pass


def greet(name, greeting="Hi", *, shout=False):
    pass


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
