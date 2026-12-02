# swap case converts lowercase to uppercase and vice versa
def swap_case(s):
    result = ""
    for ch in s:
        if (ch.isupper()):
            result+=ch.lower()
        else:
            result+=ch.upper()
    return result
s = input()
result = swap_case(s)
print(result)

