from collections import Counter, defaultdict


def squares_of_evens(nums):
    return [n * n for n in nums if n % 2 == 0]


def word_lengths(words):
    return {w: len(w) for w in words}


def unique_sorted(items):
    return sorted(set(items))


def invert(d):
    return {v: k for k, v in d.items()}


def count_words(text):
    return dict(Counter(text.split()))


def flatten(matrix):
    return [x for row in matrix for x in row]


def transpose(matrix):
    return [list(col) for col in zip(*matrix)]


def group_by_first_letter(words):
    groups = defaultdict(list)
    for w in words:
        groups[w[0]].append(w)
    return dict(groups)


def top_n(scores, n):
    return sorted(scores.items(), key=lambda kv: kv[1], reverse=True)[:n]


def merge_inventories(a, b):
    return {k: a.get(k, 0) + b.get(k, 0) for k in a | b}


if __name__ == "__main__":
    assert squares_of_evens([1, 2, 3, 4, 5, 6]) == [4, 16, 36]
    assert word_lengths(["rag", "agent", "llm"]) == {"rag": 3, "agent": 5, "llm": 3}
    assert unique_sorted([3, 1, 3, 2, 1]) == [1, 2, 3]
    assert invert({"a": 1, "b": 2}) == {1: "a", 2: "b"}
    assert count_words("the cat and the hat") == {"the": 2, "cat": 1, "and": 1, "hat": 1}
    assert flatten([[1, 2], [3], [4, 5]]) == [1, 2, 3, 4, 5]
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert group_by_first_letter(["apple", "avocado", "banana"]) == {"a": ["apple", "avocado"], "b": ["banana"]}
    assert top_n({"ana": 90, "bo": 75, "cy": 82}, 2) == [("ana", 90), ("cy", 82)]
    assert merge_inventories({"pen": 2, "ink": 1}, {"pen": 3, "pad": 4}) == {"pen": 5, "ink": 1, "pad": 4}
    print("All Day 2 checks passed")
