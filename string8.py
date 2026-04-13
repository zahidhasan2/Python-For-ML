def remove_special(s):
    result = ""

    for ch in s:
        if ch.isalnum():  
            result=result + ch

    return result


if __name__ == "__main__":
    s = input().strip()
    print(remove_special(s))