Input = input("Enter a string: ")
result =""
for char in Input:
    if  char.lower() not in "aeiou":
        result += char
print(result)