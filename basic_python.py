'''Get the date of birth from and ID Number in the form DD/MM/YYYY'''
def date_of_birth(id):
    day = id[4:6]
    month = id[2:4]
    year = id[0:2]
    return f'{day}/{month}/{year}'

'''Extract a gender from the 13 digits from id , number 7 to 10 if  < 5000 the person is female if > 4999 then male'''
def get_gender(id_number):
    
    if int(id_number[6:10]) > 4999:
        return 'Male'
    else:
        return 'Female'
print(get_gender('1210300689084'))

'''#Write a function to determine Citizenship If Id_num 11-to-12 is less than 10 < the person is a SA if > non- SA'''
def citizenship(id_num):
    if int(id_num[-3:])>100:
        return 'Foreign'
    else:
        return "SA"
print(citizenship('1210300689184'))

'''#Write a function of multiple of 1 to, Multiples of 3 = “Fizz” and 5 = “Buzz” both = “FizzBuzz”'''

def fizzbuzz(num):
    
    for n in range(num+1):
        if n % 3 == 0 and n % 5 == 0:
            print('FizzBuzz')
        elif n % 5 == 0:
            print('Buzz')
        elif n % 3 == 0:
            print('Fizz')
        else:
            print(n)
print(fizzbuzz(20))

'''Count down in even numbers'''

def count_down(n):
    for i in range(n,0,-2):
        print(i)
        
print(count_down(10))

'''Password validator'''
def password(passw):
    if len(passw)<9:
        print('Invalid Passwors')
    else:
        alph = any(c.isalpha() for c in passw)
        num = any(c.isdigit() for c in passw)
        alphanumreic = any(c.isalnum() for c in passw)
        if alph and num and alphanumreic :
            print('Strong Password')
        else:
            print('weakpass')
print(password('Hdhgdsm@1fheiuwk'))

'''reverse a sentence'''

def rev(sentance):
    return sentance[::-1]
print(rev('Hi I am max'))

'''"""Return True if the string contains at least one vowel."""'''
def vowels(vow):
    return True if sum(1 for c in 'aeiou' if c in vow.lower()) else False
print(vowels('Mx'))

'''# Write a Python program to swap two variables without temp variable.'''

def swap(a,b):
    a,b = b,a
    return a,b
print(swap(2,3))

'''# Write a Python Program to Find the Factorial of a Number.'''

def fact(n):
    if n <1:
        return 1
    else:
        return n*fact(n-1)
print(fact(4))

'''# Write a Python program for removing 𝑖𝑡ℎ character from a string.'''

def rev(s,i):
    for num,ele in enumerate(s):
        if num == i-1:
            s = s.replace(ele,'')
    return s
print(rev('Max', 2))

def merge_dict(x,y): 
    new_dict = {**x, **y} 
    return new_dict 
x = {"Zack": 1, "Ehh": 2, "max": 3}
y = {"Kani": 2, "pirates": 2, "chiefs": 3} 
print(merge_dict(x,y))

