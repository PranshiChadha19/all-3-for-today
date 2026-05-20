# Program to show time complexity(O(n^2)) by entering any n.

def OnSquare(n):
    iteration = 0

    for i in range(n):
        for j in range(n):
            iteration += 1

    print("\nWhen n is ", n, " Iterations = ", iteration)

OnSquare(10)
OnSquare(20)
OnSquare(42)

print("\nWith every 'n' the time taken and iterations will increase rapidly")