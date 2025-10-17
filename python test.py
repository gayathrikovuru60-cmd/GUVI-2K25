def is_palindrome(s):
    s = s.lower()
    return s == s[::-1]


string = 'malayalam'
print(is_palindrome(string))  







        
lst = [1,2,3,4,5]
target =4

if target in lst :
     print("target is present in the list")
else:
    print("target is not present in the list")





num = int(input("enter a number :"))
fact=1

for i in range(1,num + 1):
    fact*=i

print("factorial of",num,"is", fact)



  lst = [1,2,3,4,5,6]
sum_squares = 0

for i in lst:
    if i %2==0:
        sum_squares += i**2


str1 = "banana"
count = str1.count('a')
print("number of occuranc

