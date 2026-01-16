string=input("please enter you own word")
char=input("please enter you own character")
i=0
count=0
while(i < len(string)):
    if(string[i]== char):
        count = count + 1
    i=i+1
print("the total number",char,"has ocurred=",count)