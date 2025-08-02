#palindrome checker
print('Welcome to the python palindrome checker!')
text= input("Enter a text or a number: ")
reversed_text= text[::-1]

if text == reversed_text:
     print("Yes! It is a palindrome!")
else:
     print("NO! It is not a palindrome!")

    