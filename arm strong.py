num=int(input())
temp=num
sum=0
while(num>0):
    rem=num%10
    sum=sum+rem*rem*rem
    num=num//10
print(sum)
if(temp==sum):
    print("the number is arm strong")
else:
    print("not a armstrong")