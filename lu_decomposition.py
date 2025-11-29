def matrix_einlesen(eingabe_string):
    #gibt in string ein
    zeilen = eingabe_string.strip().split(',')  # trenne die zeilen anhand von kommas
    return [list(map(int, zeile.split())) for zeile in zeilen]  # konvertiere jede zeile in ganzzahlen

def matrix_formatieren(matrix):
    """format"""
    return ', '.join(' '.join(map(str, zeile)) for zeile in matrix)

def LU_zerlegung(M):
    """ die lu-zerlegung für m """
    n = len(M)
    L = [[0] * n for _ in range(n)]  # untere dreiecksmatrix
    U = [[0] * n for _ in range(n)]  # obere dreiecksmatrix

    for i in range(n):
        L[i][i] = 1  # diagonalelemente von l sind 1

    for j in range(n):
        for i in range(j + 1):
            # calc u[i][j]
            U[i][j] = M[i][j] - sum(U[k][j] * L[i][k] for k in range(i))

        for i in range(j + 1, n):
            # calc l[i][j]
            L[i][j] = (M[i][j] - sum(U[k][j] * L[i][k] for k in range(j))) // U[j][j]

    #  l und u in eine einzige ausgabematrix
    ergebnis = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i > j:  # untere dreiecksmatrix ,keine diagonale
                ergebnis[i][j] = L[i][j]
            else:  # obere dreiecksmatrix
                ergebnis[i][j] = U[i][j]

    return ergebnis

def LU_decomposition(input_string):
    """führt die lu-zerlegung für eine matrix, gegeben als string, durch"""
    # eingabe
    matrix = matrix_einlesen(input_string)
    # lu-zerlegung result
    result = LU_zerlegung(matrix)
    # result final
    return matrix_formatieren(result)

