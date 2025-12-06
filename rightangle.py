#take input
print("Half Pyramid Pattern of Stars (*):")
n = int(input("enter the number of rows: "))
#outer loop to handle the rows
for i in range(n):
    #inner loop to handle columns
    for j in range(i+1):
        #display result
        print("* ", end="")
    print()