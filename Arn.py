arn = "partition:service:region:account-id/resource"
print(arn.split("/")[1])
str1 = "Hello"
str2 = "world"
result = str1+  " "  +str2
print(result)

A =  "venkat"
print(  (A))

#Python data types
#string concatation 
str1 = "Hello"
str2 = "world"
result = str1+  " "  +str2
print(result)

#string length
A = "venkat"
length = len(A)
print(len(A))

#Uppercase and lowercase
A = "VeNKat"
uppercase = A.upper()
lowercase = A.lower()
print(uppercase, lowercase)

#string replace
A = "venkat Ramana"
new_text = A.replace("Ramana", "Smith")
print(new_text)

#String split
A = "Venkat  Learner"
B = A.split()
print(B)

#Strip(eg:if we leave places we can fill those using this function)
A = " Venkat is great   "
B = A.strip()
print(B)

#Substring    need to try out with Example

A = "Venkat is cricketer"
substring = "is"
if substring in A:
    print(substring, "found in the text")

#Float variables
num = 5.8
num1 = 2
result = num + num1
print("Rounded:",result)

