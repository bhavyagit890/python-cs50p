def main():
    plate = input("Plate: ")


    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    if len(s) <2 or len(s)>6:
        return False
    if not s[0:2].isalpha():
        return False
    
    numbers_started = False
    for i in range(2, len(s)):
        if not s[i].isalnum():
            return False
        if s[i].isdigit():
          numbers_started = True
        if s[i] == '0' and (i == 2 or s[i-1].isalpha()):
          return False
        elif(numbers_started and s[i].isalpha()):
         return False
    
    return True


main()