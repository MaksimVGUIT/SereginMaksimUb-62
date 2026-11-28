def row_sums(matrix):
    return [sum(row) for row in matrix]

def column_sums(matrix):
    if not matrix:
        return []

    columns = len(matrix[0])
    sums = []

    for column in range(columns):
        total = 0

        for row in matrix:
            total += row[column]

        sums.append(total)

    return sums