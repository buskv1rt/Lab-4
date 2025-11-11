s = input()
words = [''.join(c for c in w if c.isalpha()) for w in s.split()]
words = [w for w in words if w]
print(max(words, key=len) if words else '')