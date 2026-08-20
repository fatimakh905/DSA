#Dynamic programming is a method to solve problems by dividing the problem into simpler subproblems and storing 
# their results to avoid redundant calculations(When we solve a sub problem using recursion then we 
# solve a subproblem multiple times so when we use dynamic programming we store the result of that subproblem 
# to avoid redundant calculations).This technique is called memoization.
# In this context, dynamic programming is used to count 
# the number of ways to make coin change for smaller amounts first.

#Input the total amount and coin for denominations 

Total_amount=int(input("Enter the amount:"))
denominations=[]
for i in range(3):
    denom=int(input("Enter three coins denominations:"))
    denominations.append(denom)

print("Coin Denominations:",denominations)


#Function to calculate number of ways to make change

def number_of_ways(Total_amount,denominations):
#Here ,solve is a list.Its a python specific way to create list.I intializes a list with all elements as 0(from 0 to Total_amount)
#if the user enters total as 10 it will include 10 itself because Total number of ways is to be calculated for
#10,so it must be included in the list
    solve=[0]*(Total_amount+1)
#this is the base case.For zero amount,the no.ofways is 1(not using any coins).So we put 1 for amount 0.
#For other amounts,this case be will used as base(dependency of others)
    solve[0]=1
#Outer for loop will iterate over each coin in denominations.
#Inner loop will update the number of ways for every amount 1,2.....n with every coin one by one.
    for coin in denominations:
        for amount in range(coin,Total_amount+1):
            solve[amount]=solve[amount]+solve[amount-coin] 

    return solve[Total_amount]
#Returns the last value in the solve list that will provide the no.ofways for the total amount

print(f"The number of ways to make change for {Total_amount} with coin {denominations} is:{number_of_ways(Total_amount,denominations)}")

# Why the number of ways is calculated for every amount 1,2....10 and not for the total amount  directly?

#  Because this solution can be achieved incremently.We can calculate the number of ways for larger values
#  if we know the number of ways for smaller values.(previos result).It depends on the previous reult.

#Why This Approach?
#The solution array stores the results of subproblems.
#Avoids Redundancy: By using the solution list, we store the number of ways to make each amount, avoiding
#  the need to recompute this for every combination of coins.
#Builds on Subproblems: Each entry solution[amount] builds on previously computed 
# results (solution[amount - coin]), ensuring that every amount is computed only once.
#In summary, dynamic programming is used here to build the solution incrementally, 
#leveraging previously computed results to avoid redundant calculations and efficiently compute the number of ways to make the target amount


#The combinations are made by accumulating the number of ways to make each amount as you process each coin.
"""Process Each Coin
Processing Coin 1:

python
Copy code
for coin in denominations:
    for amount in range(coin, total_amount + 1):
        solution[amount] += solution[amount - coin]
solution after processing coin 1:
plaintext
Copy code
solution = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
This means:

solution[1] = 1 (1 way to make 1 using coin 1)
solution[2] = 1 (1 way to make 2 using coin 1)
...
solution[10] = 1 (1 way to make 10 using coin 1)
Processing Coin 2:

solution is updated to include combinations using coin 2:
plaintext
Copy code
solution[2] += solution[2 - 2]  -> solution[2] = 1 + 1 = 2
solution[3] += solution[3 - 2]  -> solution[3] = 1 + 1 = 2
solution[4] += solution[4 - 2]  -> solution[4] = 1 + 2 = 3
solution[5] += solution[5 - 2]  -> solution[5] = 1 + 2 = 3
solution[6] += solution[6 - 2]  -> solution[6] = 1 + 3 = 4
solution[7] += solution[7 - 2]  -> solution[7] = 1 + 3 = 4
solution[8] += solution[8 - 2]  -> solution[8] = 1 + 4 = 5
solution[9] += solution[9 - 2]  -> solution[9] = 1 + 4 = 5
solution[10] += solution[10 - 2] -> solution[10] = 1 + 5 = 6
Now:

plaintext
Copy code
solution = [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6]
This means:

solution[2] = 2 (2 ways to make 2 using coins 1 and 2)
solution[3] = 2 (2 ways to make 3 using coins 1 and 2)
...
solution[10] = 6 (6 ways to make 10 using coins 1 and 2)
Processing Coin 5:

solution is updated to include combinations using coin 5:
plaintext
Copy code
solution[5] += solution[5 - 5]  -> solution[5] = 3 + 1 = 4
solution[6] += solution[6 - 5]  -> solution[6] = 4 + 1 = 5
solution[7] += solution[7 - 5]  -> solution[7] = 4 + 1 = 5
solution[8] += solution[8 - 5]  -> solution[8] = 5 + 1 = 6
solution[9] += solution[9 - 5]  -> solution[9] = 5 + 1 = 6
solution[10] += solution[10 - 5] -> solution[10] = 6 + 1 = 7
Now:

plaintext
Copy code
solution = [1, 1, 2, 2, 3, 4, 5, 5, 6, 6, 7]
Combining Ways
When processing each coin, the solution array is updated such that for each amount amount, the number of ways to make that amount includes:

All ways to make amount without the current coin (already stored in solution[amount]).
All ways to make amount by including the current coin, which is solution[amount - coin].
Example:
For total_amount = 5 with coins `[1, 2, 5]"""