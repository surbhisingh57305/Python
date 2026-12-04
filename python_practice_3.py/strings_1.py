# given a string, it contains a zip code.
# a valid zip consists of exactly 5 digits.check whether it is valid.

def is_valid(zip_code):
    if(len(zip_code)==5 and zip_code.isdigit()): #isdigit is a function of string which ensures that only digits are there
        return True
    else:
        return False

result = is_valid("34567")
print(result)