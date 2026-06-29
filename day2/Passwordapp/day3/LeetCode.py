CheckPalindrom=input("enter the text")
cleaned=""
for ch in CheckPalindrom:
    if ch.isalnum():
        cleaned+=ch.lower()
if cleaned==cleaned[::-1]:
    print(True)
else:
     print(False)
