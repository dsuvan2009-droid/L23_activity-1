list1 = [4,10,18,23,38]
list2 = [2,67,53,89,101]
result = map(lambda x,y: x+y, list1, list2)
print("The addition of the two lists is:", list(result))
list3 = [1, 2, 3, 4, 5]
def square(x):
    return x**2
result2 = map(square, list3)
print("The squares of the list are:", list(result2))
