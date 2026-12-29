import sys

# command to run this program python .\ArgumentPassing.py 10 20
script_path , num1 , num2 = sys.argv
num1 = int(num1)
num2 = int(num2)
sum = num1+num2
print(f"Sum is {sum}")