# print hello world using ""
print("Hello World !!")
# print hello world using ''
print('Hello World !!')
# print hello world using combination of "" and ''
print("Hello" 'World !!')
# print  --> Hello' World' !!
print("Hello " "'World' !!")
# print --> "Hello" 'World' !!
# It has three options
# option 1
print(""" "Hello" 'World' !! """)
# option 2
print(''' "Hello" 'World' !! ''')
# option 3
print(" \"Hello\" 'World' !!")
# print -> Downloads\my-data\customer.csv
print(""" Downloads\my-data\customer.csv """)
# print -> Downloads\\my-data\\customer.csv
print(""" Downloads\\\my-data\\\customer.csv """)
# print -> """Hello""" '''World''' "!!!"
print(' \"\"\"Hello\"\"\" \'\'\'World\'\'\' \"!!!\"')
print(""" \"\"\"Hello\"\"\" \'\'\'World\'\'\' "!!!\" """)

#### Escape Sequence

# I am an data engineer
# Skills
#   - Python
#   - SQL
#   - Spark
print("""
I am an data engineer
 Skills
   - Python
   - SQL
   - Spark
""")
# Another way
print("I am an data engineer \nSkills\n\t- Python \n\t- SQL \n\t- Spark")