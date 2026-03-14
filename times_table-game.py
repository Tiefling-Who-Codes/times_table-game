print("Welcomes to the times table quiz!")
print("What times table would you like to be tested on? ")
try:
    times_table = int(input())
except ValueError:
    print("You must enter a number")
    times_table = int(input())
print("Enter the maximum value you want be tested untill: ")
try:
    max_value = int(input())
except ValueError:
    print("You must enter a number")
    max_value = int(input())
max_value += 1

score = 0
answer = 0
print(f"Staring quiz....")
for x in range(1,max_value):
    answer = x * times_table
    print(f"What is {x} times {times_table}? ")
    try:
        ans = int(input())
    except ValueError:
        print("You must enter a number")
        ans = int(input())

    if ans == answer:
        print("You got it correct!")
        score += 1
    else:
        print("Incorrect")
        print(f"{x} times {times_table} is {answer}")

print(f"Your final score is {score} out of {max_value - 1}")
