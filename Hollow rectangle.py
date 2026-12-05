# HOLLOW SQUARE PATTERN
# Rows : 5 , Column = 7

rows = 5
column = 7

for n in range ( 1 , rows + 1 ):

    for m in range ( 1 , column + 1):

        if n == 1 or n == rows or m == 1 or m == column :
            print("*" , end = " ")

        else:
            print(" " , end = " ")

    print()