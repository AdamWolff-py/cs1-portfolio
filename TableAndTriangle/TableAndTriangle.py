#TableandTriangle


""" This program will prompt the user for two integers, the number of rows and number of columns. Then it will create a rectangular table and then a triangular table, telling the columns and rows for the rectangle and the rows for the triangle."""


numrows = int(input("Enter number of rows:"))
numcols = int(input("Enter number of columns:"))
print()

if numrows > 0:
    if numrows <= 80:
        if numcols > 0:
            if numcols <= 80:
                print(f"The following rectangle has {numrows} rows and {numcols} columns:\n")
                for counter in range(numrows):
                    for counter2 in range(numcols):
                        print("*",end = "")
                    print()

if numrows <= 0:
    print("Number of rows must be greater than zero.")
elif numrows > 80:
    print("Number of rows must be less than or equal to 80.")

if numcols > 80:
    print("Number of columns must be less than or equal to 80.")
elif numcols <= 0:
    print("Number of columns must be greater than zero.")

if numrows > 0:
    if numrows <= 80:
        if numcols > 0:
            if numcols <= 80:
                print(f"\nThe following triangle has {numrows} rows:\n")
                numrows2 = numrows
                for counter in range(numrows): #counter will equal 0,1,2,...,rows - 1
                    numrows = numrows2
                    while numrows > 0:
                        print("*",end = "")
                        numrows -= 1
                    numrows2 -= 1 
                    print()
                
                
             
