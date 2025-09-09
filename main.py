import numpy as np

list = [1,2,3,4]
# print(list)
# print(list[0])

list2 = ["john", 41, [1,3,4,5,], True]

# numpy = numeric python
# array=> ndrray : n-dimenttional array

np1 = np.array([0,1,2,3,4,5,6,7,8,9])
# print(np1)
# print(np1.shape) # size

np2 = np.arange(10)
# print(np2) 

np3 = np.arange(0,10, 2)
# print(np3)

np4 = np.zeros(10)
# print(np4)

np5 = np.zeros((2, 10))
# print(np5)

# full

np6 = np.full(10, 3)
# print(np6)

np7 = np.full((3,4), 6)
# print(np7)

my_list= [1,5 ,9]
np8 = np.array(my_list)
# print(type(np8))

## slicing numpy array

# np9 = np.array([1,2,3,4,5,6,7,8,9])

# return 2,3,4,5
# print(np9[1:5])

# return from something till the end of array
# print(np9[3:])


# return negative slices: 7,8
# print(np9[-3:-1])

# steps
# print(np9[0:9:3])

# print(np9[::2])

# slice a 2-d array:
# np10 = np.array([[1, 2, 3], 
#                  [4, 5, 6],
#                  [7, 8, 9]])
# print(np10)
# print(np10[0, 1])
# print(np10[0,0])
# print(np10[1,0])
# print(np10[1,1])

# print(np10[0])
# print(np10[1])


# print(np10[:, 0])
# print(np10[:, 1])

# print([np10[0:2, 1:3]])

## univeral function
# np11 = np.array([-3,-2,-1,0,1,2,3,4,5,6,7,8,9])
# print(np11)

#square root of each element
# print(np.sqrt(np11))

# absolute value
# print(np.absolute(np11))

# exponents
# print(np.exp(np11))

# min amd max
# print(np.min(np11))
# print(np.max(np11))

# print(np.sign(np11))

# print(np.cos(np11))

# print(np.log(np.array([np.e, np.e**2])))

##coppy vs. view

# they are both copies of an array but view is connected to the original array
# create a view

# np13 = np.array([1,2,3,4,5])
# np13_view = np13.view()

# np13[0] = 10000

# print(f'original array: {np13}')
# print(f'view array: {np13_view}')

# create a copy
# np13_copy = np13.copy()
# np13_copy[0] = 111
# print(f'original array: {np13}')
# print(f'copy of attay: {np13_copy}') 

np14 = np.array([-2,-1,0,1,2,3,4,5,6,7,8,9])
print(np14)
print(np14.shape)

np15 = np.array([[1,2,3,4], [5,6,7,8]])
print(np15.shape)

# reshape 2-arrau
# np16 = np14.reshape(4,3)
# print(np16)

# reshape 3-d array
# np17 = np14.reshape(3, 2,2) 
# print(np17)

# # flatten to 1-d array
# np18= np17.reshape(-1)
# print(np18)