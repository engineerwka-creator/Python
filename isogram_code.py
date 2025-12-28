
def isIsogram(word):
    char_set = set()
    for c in word:
        if c.isalpha() == False:
            continue
        if c in char_set:
            return False
        else:
            char_set.add(c)
    return True

word = "asdfghjkjkl"

result = isIsogram(word)
if result == True:
   print(f"{word} Yes")
else:
   print(f"{word} No")
print("\n\n")
word = "Is it Isogram? "
result = isIsogram(word)

if result == True:
   print(f"{word} Yes")
else:
   print(f"{word} No")

