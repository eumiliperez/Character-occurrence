word=str(input("Enter your word"))
character=str(input("What character are u looking for?"))
count=0
for i in word:
    if i in character:
        count=count+1
print(count)