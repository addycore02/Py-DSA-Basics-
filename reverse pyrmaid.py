# REVERSE PYRAMID
# Rows : 5

rows = 5

for n in range ( rows , 0 , -1 ):

    for m in range ( rows - n ):
        print(" " , end = " ")

    for m in range ( 2 * n - 1 ):
        print("*" , end = " ")

    print() 