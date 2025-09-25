n1=int(input("enter number"))

def factorial(n):
    result = 1
    for i in range(1,n+1):
        result *=i
        return result
    print(factorial(n1))


# # write a function largest_of_three(a,b,c)
n1=int(input("enter first number"))
n2=int(input("enter second number"))
n3=int(input("enter third number"))
def largest_of_three(a,b,c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c :
        return b
    else:
        return c
    print(largest_of_three(n1, n2, n3)) 


def count_vowels(word):
    vowels = "aeiouAEIOU"
    count = 0
    for char in word:
        if char in vowels:
            count += 1
            return count
print(count_vowels("programming")) 