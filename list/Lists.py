my_list =[1,"abc",45,True,3.14,False]
print(my_list)
print("Positive index..........")
print(my_list[2])
print(my_list[4])
print(my_list[5])
print("Negative index..........")
print(my_list[-2])
print(my_list[-4])
print(my_list[-5])

# Slicing
# my_list =[1,"abc",45,True,3.14,False]
# positive index
print(my_list[1:3])
print(my_list[0:3])
print(my_list[3:6])

# negative index
print(my_list[-5:-3])
print(my_list[-6:-3])
print(my_list[-3:-1])

# l1 = [11,22,33,44,55,66,77,88,99,111]
print("Printing new list l1.")
l1 = [11,22,33,44,55,66,77,88,99,111]
print(l1[:4])
print(l1[3:9])
print(l1[8:])
print(l1[:-7])
print(l1[-7:])
# Step
print("Steps................")

print(l1[0:4:1])
print(l1[7:1:-1])
print(l1[7:1:-1])
print(l1[-3:-7:-1])
print("Steps.......another.........")
# l1 = [11,22,33,44,55,66,77,88,99,111]
print(l1[:5:2])
print(l1[4:9:2])
