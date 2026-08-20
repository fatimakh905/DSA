num=int(input("Enter a number:"))
#To calculte factorial of a number input by zero
fac=1           
# Factorial of a number 5 =5*4*3*2*1,1 is initialization part,num+1 is like the condition 
#that we have used in c ,step is like the increment part here.
for i in range(1,num+1):
    fac=fac*i
print("Factorial of number is:",fac)

#Converting the factorial into string so that  we cam iterate over each character and find the trailing zeros
Convert_to_String=str(fac)

count=0
#The loop iterates over the string in reverse(from last character to first character)
for c in  reversed(Convert_to_String):
    if c=='0':
        count=count+1
    else:     #if we do not use this break statement then it will count all the zeros in string even if 
        break    #it is not trailing so break statement will end the loop when any non zero character is found

print("The number of trailing zeros in the factorial of number is",count)

