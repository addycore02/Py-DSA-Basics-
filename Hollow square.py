# HOLLOW SQUARE PATTERN
# Rows : 5

rows = 5

for n in range ( 1 , rows + 1 ) :

    for m in range ( 1 , rows + 1 ):

        if n == 1 or n == rows or m == 1 or m == rows :
            print("*" , end = " ")

        else :
            print(" " , end = " ")

    print()