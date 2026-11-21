def read_matrix(name):
    rows = int(input(f"Enter the number of rows in matrix {name}: "))
    columns = int(input(f"Enter the number of columns in matrix {name}: "))

    matrix = []
    print(f"Enter the elements of matrix {name} row by row:")
    for i in range(rows):
        row = list(map(float, input(f"Row {i + 1}: ").split()))
        if len(row) != columns:
            raise ValueError(f"Matrix {name} must have exactly {columns} elements per row.")
        matrix.append(row)

    return matrix


def multiply_matrices(matrix_a, matrix_b):
    rows_a = len(matrix_a)
    columns_a = len(matrix_a[0])
    rows_b = len(matrix_b)
    columns_b = len(matrix_b[0])

    if columns_a != rows_b:
        raise ValueError("Matrix multiplication is not possible: columns of A must equal rows of B.")

    result = [[0.0] * columns_b for _ in range(rows_a)]
    for i in range(rows_a):
        for j in range(columns_b):
            for k in range(columns_a):
                result[i][j] += matrix_a[i][k] * matrix_b[k][j]

    return result


def inverse_matrix(matrix):
    size = len(matrix)
    if size == 0 or any(len(row) != size for row in matrix):
        raise ValueError("The product must be a square matrix.")

    augmented = [
        row[:] + [1.0 if i == j else 0.0 for j in range(size)]
        for i, row in enumerate(matrix)
    ]

    for column in range(size):
        pivot_row = max(range(column, size), key=lambda row: abs(augmented[row][column]))
        pivot = augmented[pivot_row][column]

        if abs(pivot) < 1e-12:
            raise ValueError("The matrix is singular, so it has no inverse.")

        augmented[column], augmented[pivot_row] = augmented[pivot_row], augmented[column]

        pivot = augmented[column][column]
        augmented[column] = [value / pivot for value in augmented[column]]

        for row in range(size):
            if row != column:
                factor = augmented[row][column]
                augmented[row] = [
                    augmented[row][j] - factor * augmented[column][j]
                    for j in range(2 * size)
                ]

    return [row[size:] for row in augmented]


def print_matrix(matrix):
    for row in matrix:
        print(" ".join(f"{value:.6f}" for value in row))


try:
    matrix_a = read_matrix("A")
    matrix_b = read_matrix("B")

    product = multiply_matrices(matrix_a, matrix_b)
    inverse = inverse_matrix(product)

    print("\nA x B:")
    print_matrix(product)
    print("\nInverse of (A x B):")
    print_matrix(inverse)
except (ValueError, ZeroDivisionError) as error:
    print(f"Error: {error}")
