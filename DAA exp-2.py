import random
import string

# Generate a text of 10000 characters
random.seed(100)
text = ''.join(random.choice(string.ascii_lowercase) for _ in range(10000))

# Pattern lengths
pattern_lengths = [5, 10, 20, 50]

# Create patterns from the text (ensures they are found)
patterns = [text[5000:5000+l] for l in pattern_lengths]


# ---------------- NAIVE ----------------
def naive(text, pattern):
    comparisons = 0

    for i in range(len(text) - len(pattern) + 1):
        found = True

        for j in range(len(pattern)):
            comparisons += 1

            if text[i + j] != pattern[j]:
                found = False
                break

        if found:
            return comparisons

    return comparisons


# ---------------- KMP ----------------
def build_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):

        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1

        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp(text, pattern):

    lps = build_lps(pattern)

    i = j = 0
    comparisons = 0

    while i < len(text):

        comparisons += 1

        if text[i] == pattern[j]:
            i += 1
            j += 1

            if j == len(pattern):
                return comparisons

        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return comparisons


# ---------------- BOYER MOORE ----------------
def bad_character(pattern):

    table = {}

    for i in range(len(pattern)):
        table[pattern[i]] = i

    return table


def boyer(text, pattern):

    table = bad_character(pattern)

    comparisons = 0
    shift = 0

    while shift <= len(text) - len(pattern):

        j = len(pattern) - 1

        while j >= 0:

            comparisons += 1

            if pattern[j] == text[shift + j]:
                j -= 1
            else:
                break

        if j < 0:
            return comparisons

        shift += max(1, j - table.get(text[shift + j], -1))

    return comparisons

# ---------------- OUTPUT ----------------
print("=" * 42)
print(" STRING MATCHING ALGORITHM COMPARISON")
print("=" * 42)
print("{:<10}{:<10}{:<10}{:<10}".format(
    "Length", "Naive", "KMP", "Boyer"))
print("-" * 42)

for pattern in patterns:
    n = naive(text, pattern)
    k = kmp(text, pattern)
    b = boyer(text, pattern)

    print("{:<10}{:<10}{:<10}{:<10}".format(
        len(pattern), n, k, b))

print("=" * 42)


