def is_pangram(s):
    s = s.lower()
    for i in "abcdefghijklmnopqrstuvwxyz":
        if i not in s:
            return False
    else:
        return True 
sentence = input("Enter the string:")
if is_pangram(sentence):
    print("is pangram")
else:
    print("not pangram")