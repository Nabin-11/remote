#word = str(input("Enter a word or number"))


# word2 = "".join(reversed(word))
# if str(word) == str(word2):
#     print(f"{word} is pallindrome")
# else:
#     print(f"{word} is not pallindrome")
    
#try by creating function my self in main 2
word = str(input("Enter a word or number :"))

def reverse(a):
    return a[::-1]
word2 = reverse(word)
print(word2)
if str(word2.lower()) == str(word.lower()):
    print(f"{word} is pallindrome")
else:
    print(f"{word} is not  pallindrome")





