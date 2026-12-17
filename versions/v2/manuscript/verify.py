from fractions import Fraction
from itertools import permutations, product


def add(*vectors):
    return tuple(map(sum, zip(*vectors, strict=True)))


def scale(scalar, vector):
    return tuple(scalar * entry for entry in vector)


def multiply(left, right):
    return add(*(scale(left[row] * right[col], table[row][col])
                 for row, col in product(range(3), repeat=2)))


def determinant(vectors):
    return sum((-1)**sum(order[first] > order[second]
                         for first in range(3) for second in range(first + 1, 3))
               * vectors[0][order[0]] * vectors[1][order[1]] * vectors[2][order[2]]
               for order in permutations(range(3)))


def check(condition):
    if not condition:
        raise ValueError('A multiplication-table identity failed.')


a, b, c = (1, 0, 0), (0, 1, 0), (0, 0, 1)
ab, ac, bc = (2, 2, 0), (2, 0, 2), (0, 2, 3)
table = ((a, ab, ac), (ab, b, bc), (ac, bc, c))
v, w, u, z = (1, 2, 0), (0, 1, 1), (1, 0, 2), (0, 1, 3)
for axis, vectors, values in (
    (a, (a, (2, 1, 0), (2, 0, 1)), (1, 2, 2)),
    (b, (b, v, w), (1, 2, 3)),
    (c, (c, u, z), (1, 2, 2)),
):
    check(determinant(vectors) != 0)
    for vector, value in zip(vectors, values, strict=True):
        check(multiply(axis, vector) == scale(value, vector))

check(add(w, scale(-1, b)) == c)
check(add(v, scale(-1, u), scale(-2, z)) == scale(-8, c))
check(scale(Fraction(1, 2), add(multiply(a, c), scale(-2, c))) == a)
check(scale(Fraction(1, 2), add(multiply(b, c), scale(-3, c))) == b)
for vector, value in ((b, 3), (v, 8), (w, 2)):
    check(add(multiply(c, vector), scale(-2, vector)) == scale(value, c))

family_k, family_ell = Fraction(2), Fraction(7, 8)
family_h, family_j = family_k / (family_k - 1), family_ell / (family_ell - 1)
family_ab, family_ac, family_bc = (
    scale(family_k, add(a, b)), scale(family_k, add(a, c)),
    scale(family_ell, add(b, c)),
)
table = ((a, family_ab, family_ac), (family_ab, b, family_bc),
         (family_ac, family_bc, c))
projection_rows = ((1, -family_h, -family_h), (-family_h, 1, -family_j),
                   (-family_h, -family_j, 1))
skeletal = (4, 1, 1)
check(all(sum(entry * coordinate for entry, coordinate in zip(row, skeletal, strict=True)) == 0
          for row in projection_rows))
check(projection_rows[0][0] * projection_rows[1][1]
      - projection_rows[0][1] * projection_rows[1][0] != 0)
check(determinant(projection_rows) == 0)
check(multiply(b, skeletal) == (8, Fraction(79, 8), Fraction(7, 8)))
check(multiply(b, skeletal) != scale(2, skeletal))
square = multiply(skeletal, skeletal)
quadratic_image = add(scale(2, multiply(skeletal, multiply(skeletal, a))),
                      scale(-1, multiply(square, a)))
check(quadratic_image == (69, Fraction(75, 2), Fraction(75, 2)))

print('All three eigenbases and all nine eigenvector identities hold.')
print('The orthogonality and ideal-generation vector identities hold.')
print('The three images under L_c - 2I are 3c, 8c, and 2c.')
print('For k = 2 and ell = 7/8, the projection kernel is the line Q(4a+b+c).')
print('Multiplying 4a+b+c by b gives 8a+(79/8)b+(7/8)c, outside that line.')
print('The quadratic operator at 4a+b+c sends a to 69a+(75/2)(b+c), outside that line.')
