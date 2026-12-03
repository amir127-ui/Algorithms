def minor(A, row, col):

    result = []
    
    for i in range(len(A)):
        if (i == row):
            continue
        
        new_row = []
        
        for j in range(len(A)):
            if (j == col):
                continue
            
            new_row.append(A[i][j])
        
        result.append(new_row)
        
    return result


# calculate determinant of matrix by using first row
def calDet(A):
    if (len(A) == 1):
        return A[0][0]
    
    if (len(A) == 2):
        return (A[0][0]*A[1][1] - A[0][1]*A[1][0])
    
    det = 0
    for j in range(len(A)):
        det += A[0][j]*((-1)**j)*calDet(minor(A, 0, j))
    
    return det

n = int(input("Enter size of matrix:"))

A = []

for i in range(n):
    row = []
    
    for j in range(n):
        x = int(input(f"A[{i}][{j}]:")) 
        row.append(x)
    A.append(row)
    
print("Matrix")

for row in A:
    print(row)

print("Determinant:", calDet(A))

#complexibility: T(n) = nT(n-1) + n^3  --> T(n) = O(n!)
