def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0

    for ch in s:
        if ch in vowels:
            count += 1

    return count


if __name__ == "__main__":
    s = input().strip()
    print(count_vowels(s))