a = input("Символ 1: ")
b = input("Символ 2: ")
for i in range(ord(a), ord(b) + 1):
    print(chr(i), end='')