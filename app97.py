def logic_circuit(A, B, C):
    AND1 = A and B
    OR1 = B or C
    AND2 = B and C

    AND3 = OR1 and AND2

    Q = AND1 or AND3

    return Q

for A in [0, 1]:
    for B in [0, 1]:
        for C in [0, 1]:
            result = logic_circuit(A, B, C)
            print(f"A={A}, B={B}, C={C} => Q={result}")
