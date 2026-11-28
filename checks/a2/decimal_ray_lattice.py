"""Complete integer-lattice cover of the r=24 exponent window in A2-F10."""

from math import gcd

from gmpy2 import isqrt, mpz


def newton_root(quadratic, linear, constant, prime, exponent, root):
    """Lift a simple root modulo prime by doubling its known precision."""
    precision = 1
    while precision < exponent:
        precision = min(2 * precision, exponent)
        modulus = mpz(prime) ** precision
        value = (quadratic * root + linear) * root + constant
        derivative = 2 * quadratic * root + linear
        root = (root - value * pow(derivative, -1, modulus)) % modulus
    return root


def square_roots(d, e):
    exponent2, exponent5 = 4 * e, 4 * e - 2
    modulus2, modulus5 = mpz(2) ** exponent2, mpz(5) ** exponent5
    assert d % 8 == 1 and d % 5 == 4
    target = (d - 1) // 8
    s = newton_root(2, 1, -target, 2, exponent2 - 3, target % 2)
    root2 = 1 + 4 * s
    root5 = newton_root(1, 0, -d, 5, exponent5, 2)
    inverse2 = pow(modulus2, -1, modulus5)
    modulus = modulus2 * modulus5
    roots = set()
    for a in (root2, -root2, root2 + modulus2 // 2, -root2 + modulus2 // 2):
        for b in (root5, -root5):
            root = (a + modulus2 * ((b - a) * inverse2 % modulus5)) % modulus
            assert root * root % modulus == d % modulus
            roots.add(root)
    assert len(roots) == 8
    return modulus, sorted(roots)


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def reduce_basis(z, root, modulus):
    """Apply only lattice-preserving swaps and integer column operations."""
    u, v = (0, modulus), (z, root)
    target = isqrt(z * modulus)
    while v[1] > target:
        multiple, remainder = divmod(u[1], v[1])
        u, v = v, (u[0] - multiple * v[0], remainder)
    while True:
        if dot(u, u) > dot(v, v):
            u, v = v, u
        norm = dot(u, u)
        multiple = (2 * dot(u, v) + norm) // (2 * norm)
        if multiple == 0:
            return u, v
        v = (v[0] - multiple * u[0], v[1] - multiple * u[1])


def points_in_box(u, v, xmin, xmax, ymin, ymax):
    determinant = u[0] * v[1] - u[1] * v[0]
    if determinant < 0:
        u, v = v, u
        determinant = -determinant
    corners = [(x, y) for x in (xmin, xmax) for y in (ymin, ymax)]
    scaled_i = [x * v[1] - y * v[0] for x, y in corners]
    scaled_j = [u[0] * y - u[1] * x for x, y in corners]
    ilo = -(-min(scaled_i) // determinant)
    ihi = max(scaled_i) // determinant
    jlo = -(-min(scaled_j) // determinant)
    jhi = max(scaled_j) // determinant
    for i in range(ilo, ihi + 1):
        for j in range(jlo, jhi + 1):
            x, y = i * u[0] + j * v[0], i * u[1] + j * v[1]
            if xmin <= x <= xmax and ymin <= y <= ymax:
                yield x, y


def candidates(exponent):
    z = mpz(10) ** exponent
    z2, z3 = z * z, z**3
    d = 2639 * (z // 2) ** 2 - 31
    modulus, roots = square_roots(d, exponent)
    assert modulus == z**4 // 25
    for root in roots:
        shift = (1860 * z3 * pow(root, -1, modulus)) % modulus
        assert shift**2 % modulus == 0
        u, v = reduce_basis(z, root, modulus)
        assert abs(u[0] * v[1] - u[1] * v[0]) == z * modulus
        for kz, shifted_x in points_in_box(
            u, v, 5 * z2, 6 * z2, -139 * z2 - shift, -119 * z2 - shift
        ):
            k, remainder = divmod(kz, z)
            assert remainder == 0
            x = shifted_x + shift
            assert (x - root * k - shift) % modulus == 0
            yield k, x


def main():
    box_points = 0
    primitive_points = 0
    for exponent in range(13, 1001):
        for k, _ in candidates(exponent):
            box_points += 1
            primitive_points += gcd(k, 10) == 1
    assert primitive_points == 0
    print("E=13..1000; exponents=988; lattices=7904")
    print(f"box points={box_points}; primitive points={primitive_points}")


if __name__ == "__main__":
    main()
