tuple1 = (12,14,17,18,19,20)# round brackests specify that it's a tuple

# list are mutable - this means we can change list items/vlaues
list1 = [34,89,29]
print(list1)
list1[1] = 100
print(list1)

# tuples are immutable - this means we can't change the tuple items/values,it makes tuples safer in comparison to lists

# work-arounds for changing a tuple

tuple2 = (200,300)
tuple3 = tuple1 + tuple2

print(tuple3)
print(tuple3[1:4])


tuple1 = (0,0,1,1,1,0,0,1)
bw = 0
gw = 0
for i in range(0 to 2):
    if i == 0:
        bw = bw + 1
    else:
        gw = gw + 1
if bw > gw:
    print("It's going to be a bad wheater outside today")
else:
    print("It's going to be a good wheater outside today")
    