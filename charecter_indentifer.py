w = (input("Enter a word:"))
c = (input("Enter a charecter in the word to check:"))
count = 0
for i in w:
    if(i == c):
       count = count + 1
print("The total time the letter", c ,"has occured =", count)