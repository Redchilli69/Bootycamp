# Program to multiply two 2x2 matrices

def multiply_matrices(A, B):
    # Initialize a 2x2 result matrix with zeros
    result = [[0, 0], [0, 0]]
    
    # Multiplying
    for i in range(2):
        for j in range(2):
            for k in range(2):
                result[i][j] += A[i][k] * B[k][j]
    return result

# Define two 2x2 matrices
matrix_A = [[1, 2], 
            [3, 4]]

matrix_B = [[5, 6], 
            [7, 8]]

print("Matrix A:", matrix_A)
print("Matrix B:", matrix_B)
print("Product of A and B:", multiply_matrices(matrix_A, matrix_B))