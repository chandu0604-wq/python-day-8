# n=5  


# for i in range(n):
#     for j in range(n):
#         if (i==0 and j==0) or (i==0 and j==n-1) or (i==n-1 and j==0) or (i==n-1 and j==n-1):
#             print("*", end="")
#         elif i==j or i+j==n-1:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# n=5

# left_space=n-1 
# row=left_space*" " + "*"
# print(row)

# middle_space=-1
# for i in range(2,n+1):
#     left_space=n-i 
#     middle_space+=2 
#     row=left_space*" "+"*" + middle_space*" " + "*"
#     print(row)
# for i in range(n-1,1,-1):
#     left_space=n-i 
#     middle_space-=2 
#     row=left_space*" "+"*" + middle_space*" " + "*"
#     print(row)
# left_space=n-1 
# row=left_space*" " + "*"
# print(row)