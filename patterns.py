# # Right angle triangle

# a=int(input())
# for x in range(1,a+1):
#     print("* "*x)

# # Square of Stars
# a=int(input())
# for x in range(1,a+1):
#     print("* "*a)


# # Inverted Right-Angle Triangle
# a=int(input())
# for x in range(a,0,-1):
#     print("* "*x)


# # Pyramid Pattern
# a=int(input())
# spaces=a
# for x in range(1,a+1):
#     print(" "*spaces+"* "*x)
#     spaces-=1


# # Diamond Shape
# a=int(input())
# spaces=a
# for x in range(1,a+1):
#     print(" "*spaces+"* "*x)
#     spaces-=1

# spaces=2
# for x in range(a-1,0,-1):
#     print(" "*spaces+"* "*x)
#     spaces+=1


# # Number Triangle
# a=int(input())
# for x in range(1,a+1):
#     for y in range(1,a+1):
#         if y<=x:
#             print(y,end='')
#     print()



# # Floyd’s Triangle
# a=int(input())
# num=1
# for x in range(1,a+1):
#     for y in range(1,a+1):
#         if y<=x:
#             print(num,end=' ')
#             num+=1
#     print()




# # Butterfly Pattern

# ip=int(input())
# a=2*ip

# for x in range(1,a//2+1):
#     if  x < a//2:
#         print("*"*x+" "*(a-x*2)+"*"*x)
#     elif x==a//2:
#         print("*"*a)
# for x in range(a//2-1,0,-1):
#     print("*"*x+" "*(a-x*2)+"*"*x)
    

#Hourglass Pattern
# a=int(input())    #odd numbers

# spaces=0
# for x in range(a,a//2,-1):
#         print(" "*spaces+"*"*(a-spaces*2))
#         spaces+=1

# spaces=a//2-1
# for x in range(1,a//2+1):
#         print(" "*spaces+"*"*(a-spaces*2))
#         spaces-=1


#pascals triangle
# pascal=1
# formula= pascal*(x-y)//y

# a=int(input())
# for x in range(1,a+1):   
#     pascal=1
#     for z in range(a-x):
#         print(' ',end='')
#     for y in range(1,x+1):
#         print(pascal,end=' ')
#         pascal=pascal*(x-y)//y
#     print()


########  practice

# a=int(input())
# for x in range (1,a+1):
#     for y in range(1,x+1):
#         if (x+y)%2==0:
#                 print(1,end='')
#         else:
#                 print(0,end='')
#     print()

# ##2..
# n=5
# for i in range(1,n+1):
#     for a in range(n-i):
#         print(" ",end=" ")
#     for j in range(i,0,-1):
#         print(j,end=" ")
#     for k in range(2,i+1):
#         print(k,end=" ")
#     print()


