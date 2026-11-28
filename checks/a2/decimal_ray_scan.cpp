// Portable exact lattice scanner for the r=24 decimal ray (A2-F13).
// Uses only public GMP C++ API (gmpxx.h). Supports optional self-certified
// norm-obstruction prime witnesses and VERIFY_SLOPE audit mode.

#include <gmpxx.h>

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using Z = mpz_class;

Z power(unsigned base, unsigned exponent) {
    Z result;
    mpz_ui_pow_ui(result.get_mpz_t(), base, exponent);
    return result;
}

Z mod(const Z& value, const Z& modulus) {
    Z result;
    mpz_mod(result.get_mpz_t(), value.get_mpz_t(), modulus.get_mpz_t());
    return result;
}

Z invert(const Z& value, const Z& modulus) {
    Z result;
    if (!mpz_invert(result.get_mpz_t(), value.get_mpz_t(), modulus.get_mpz_t())) {
        std::abort();
    }
    return result;
}

Z newton(unsigned prime, unsigned exponent, long a, long b, long c, long initial) {
    Z root(initial);
    unsigned precision = 1;
    while (precision < exponent) {
        precision = std::min(precision * 2, exponent);
        Z modulus = power(prime, precision);
        Z value = mod((a * root + b) * root + c, modulus);
        Z derivative = 2 * a * root + b;
        root = mod(root - value * invert(derivative, modulus), modulus);
    }
    return root;
}

struct Root {
    Z value;
    Z inverse;
};

std::array<Root, 2> decimal_roots(unsigned precision, const Z& inverse_modulus) {
    Z q2 = power(2, precision);
    Z q5 = power(5, precision);
    Z modulus = q2 * q5;
    Z r2 = mod(1 + 4 * newton(2, precision - 3, 2, 1, 4, 0), q2);
    Z r5 = newton(5, precision, 1, 0, 31, 2);
    Z inverse2 = invert(q2, q5);
    std::array<Root, 2> roots;
    for (unsigned i = 0; i < roots.size(); ++i) {
        Z target = i ? -r5 : r5;
        Z value = r2 + q2 * mod((target - r2) * inverse2, q5);
        assert(mod(value * value + 31, modulus) == 0);
        roots[i] = {value, invert(value, inverse_modulus)};
    }
    return roots;
}

struct Point {
    Z x;
    Z y;
};

Z dot(const Point& a, const Point& b) {
    return a.x * b.x + a.y * b.y;
}

Z determinant(const Point& a, const Point& b) {
    return a.x * b.y - a.y * b.x;
}

Z floor_div(const Z& numerator, const Z& denominator) {
    Z result;
    mpz_fdiv_q(result.get_mpz_t(), numerator.get_mpz_t(), denominator.get_mpz_t());
    return result;
}

unsigned long leading(const Z& value, mp_bitcnt_t shift) {
    Z high;
    mpz_tdiv_q_2exp(high.get_mpz_t(), value.get_mpz_t(), shift);
    return high.get_ui();
}

bool euclid_batch(Point& u, Point& v) {
    const size_t bits = mpz_sizeinbase(u.y.get_mpz_t(), 2);
    if (bits <= 61) return false;
    const mp_bitcnt_t shift = bits - 61;
    unsigned long a = leading(u.y, shift);
    unsigned long b = leading(v.y, shift);
    long p = 1, q = 0, r = 0, s = 1;
    unsigned steps = 0;
    while (b >= (1UL << 34) && steps < 24) {
        const long quotient = static_cast<long>(a / b);
        const unsigned long remainder = a % b;
        a = b;
        b = remainder;
        const long next_r = p - quotient * r;
        const long next_s = q - quotient * s;
        p = r;
        q = s;
        r = next_r;
        s = next_s;
        ++steps;
    }
    if (steps < 2) return false;
    assert(p * s - q * r == 1 || p * s - q * r == -1);
    Z ay = p * u.y + q * v.y;
    Z by = r * u.y + s * v.y;
    if (by < 0 || ay <= by || by >= v.y) return false;
    Z ax = p * u.x + q * v.x;
    Z bx = r * u.x + s * v.x;
    u = {std::move(ax), std::move(ay)};
    v = {std::move(bx), std::move(by)};
    return true;
}

std::pair<Point, Point> lattice_basis(const Z& z, const Z& slope, const Z& modulus) {
    Point u{0, modulus}, v{z, slope};
    Z target_squared = z * modulus;
    Z target;
    mpz_sqrt(target.get_mpz_t(), target_squared.get_mpz_t());
    while (v.y > target) {
        if (euclid_batch(u, v)) continue;
        Z quotient, remainder;
        mpz_fdiv_qr(quotient.get_mpz_t(), remainder.get_mpz_t(),
                    u.y.get_mpz_t(), v.y.get_mpz_t());
        Point next{u.x - quotient * v.x, std::move(remainder)};
        u = std::move(v);
        v = std::move(next);
    }
    while (true) {
        Z norm = dot(u, u);
        Z other = dot(v, v);
        if (norm > other) {
            std::swap(u, v);
            norm = std::move(other);
        }
        Z quotient = floor_div(2 * dot(u, v) + norm, 2 * norm);
        if (quotient == 0) break;
        v.x -= quotient * u.x;
        v.y -= quotient * u.y;
    }
    return {u, v};
}

struct Box {
    Z xmin;
    Z xmax;
    Z ymin;
    Z ymax;
};

std::pair<Z, Z> coefficient_bounds(const Box& box, const Point& form, const Z& det) {
    const Z min_x = form.x >= 0 ? box.xmin : box.xmax;
    const Z min_y = form.y >= 0 ? box.ymin : box.ymax;
    const Z max_x = form.x >= 0 ? box.xmax : box.xmin;
    const Z max_y = form.y >= 0 ? box.ymax : box.ymin;
    Z lo = -floor_div(-(form.x * min_x + form.y * min_y), det);
    Z hi = floor_div(form.x * max_x + form.y * max_y, det);
    return {lo, hi};
}

bool original_candidate(const Z& z, const Z& k, const Z& x) {
    Z z2 = z * z;
    Z z3 = z * z2;
    Z c = (744 * z2) / 5;
    Z d = 2639 * (z2 / 4) - 31;
    if (x * x != (d * k + 3720 * z3) * k - c * c) return false;
    if (mpz_gcd_ui(nullptr, k.get_mpz_t(), 310) != 1) return false;
    Z raw = x + 30 * z * k;
    if (raw % 31 != 0) return false;
    Z n = raw / 31;
    if (mpz_gcd_ui(nullptr, n.get_mpz_t(), 30) != 1) return false;
    if (25 * n <= 24 * z2 || n >= z2 || k <= 5 * z || 31 * k >= 174 * z) return false;
    Z l = 120 * z3 + 60 * n * z - (1 + (31 * z2) / 2) * k;
    if (l < 93 * z3 || 20 * l >= 1953 * z3) return false;
    assert(l % 93 == 0);
    std::cout << "SOLUTION z=" << z << " k=" << k << " N=" << n << " a=" << l / 93
              << std::endl;
    return true;
}

unsigned check_box(const Point& u, const Point& v, const Box& box, const Z& det,
                   const Z& offset, const Z& rema, const Z& remb,
                   const Z& z, int sign) {
    auto [ilo, ihi] = coefficient_bounds(box, {v.y, -v.x}, det);
    auto [jlo, jhi] = coefficient_bounds(box, {-u.y, u.x}, det);
    unsigned count = 0;
    for (Z i = ilo; i <= ihi; ++i) {
        for (Z j = jlo; j <= jhi; ++j) {
            Z kz = i * u.x + j * v.x;
            Z y = i * u.y + j * v.y;
            if (kz < box.xmin || kz > box.xmax || y < box.ymin || y > box.ymax) continue;
            if (mpz_gcd_ui(nullptr, kz.get_mpz_t(), 10) != 1) continue;
            ++count;
            Z x = z * (y + offset) + rema * kz + remb;
            if (original_candidate(z, kz, sign * x)) std::exit(2);
        }
    }
    return count;
}

struct RootSequence {
    Z head;
    Z tail;
    Z correction;
    Z offset;

    RootSequence(const Root& root, const Z& z, const Z& padding)
        : correction(mod(2639 * root.inverse, 8 * padding * z)),
          offset(mod(1860 * root.inverse, padding)) {
        mpz_fdiv_qr(head.get_mpz_t(), tail.get_mpz_t(), root.value.get_mpz_t(), z.get_mpz_t());
    }

    Z slope(const Z& z_over_8, const Z& modulus) const {
        Z value = head + z_over_8 * correction;
        if (value >= modulus) value -= modulus;
        return value;
    }

    unsigned advance(const Z& next_z, const Z& modulus, const Z& correction_modulus) {
        Z digit;
        Z next_tail;
        mpz_fdiv_qr(digit.get_mpz_t(), next_tail.get_mpz_t(), tail.get_mpz_t(), next_z.get_mpz_t());
        tail = std::move(next_tail);
        head = mod(10 * head + digit, modulus);
        correction = mod(correction, correction_modulus);
        return digit.get_ui();
    }
};

bool prime_witness(unsigned prime) {
    if (prime < 3 || prime % 4 != 3) return false;
    for (unsigned factor = 3; factor <= prime / factor; factor += 2) {
        if (prime % factor == 0) return false;
    }
    return true;
}

std::uint64_t modular_power(unsigned exponent, std::uint64_t modulus) {
    std::uint64_t factor = 100 % modulus;
    std::uint64_t result = 1;
    while (exponent > 0) {
        if (exponent & 1) result = (static_cast<__uint128_t>(result) * factor) % modulus;
        factor = (static_cast<__uint128_t>(factor) * factor) % modulus;
        exponent >>= 1;
    }
    return result;
}

std::vector<unsigned char> load_obstructions(const char* path, unsigned start, unsigned end) {
    std::vector<unsigned char> skip(end - start + 1);
    if (!path) return skip;
    std::ifstream file(path);
    if (!file) throw std::runtime_error("Could not open exponent certificate");
    unsigned exponent, prime;
    while (file >> exponent) {
        if (!(file >> prime)) throw std::runtime_error("Missing obstruction prime");
        if (exponent < start || exponent > end) continue;
        if (!prime_witness(prime)) throw std::runtime_error("Invalid obstruction prime");
        const std::uint64_t square = std::uint64_t(prime) * prime;
        const std::uint64_t product =
            (static_cast<__uint128_t>(816) * modular_power(exponent, square)) % square;
        if (product == 31 % square || product % prime != 31 % prime) {
            throw std::runtime_error("Incorrect obstruction valuation");
        }
        skip[exponent - start] = 1;
    }
    if (!file.eof()) throw std::runtime_error("Malformed exponent certificate");
    return skip;
}

int main(int argc, char** argv) {
    if (argc != 4 && argc != 5) return 64;
    const unsigned start = std::stoul(argv[1]);
    const unsigned end = std::stoul(argv[2]);
    const unsigned extra = std::stoul(argv[3]);
    assert(start <= end && start >= extra + 7);
    const auto skip = load_obstructions(argc == 5 ? argv[4] : nullptr, start, end);
    const Z padding = power(10, extra);
    Z z = power(10, end);
    Z z2 = z * z;
    Z modulus = z2 * padding;
    auto initial_roots = decimal_roots(3 * end + extra, 8 * padding * z);
    std::array<RootSequence, 2> roots = {
        RootSequence(initial_roots[0], z, padding),
        RootSequence(initial_roots[1], z, padding),
    };
    unsigned count = 0;
    unsigned skipped = 0;
    for (unsigned exponent = end; ; --exponent) {
        Z z_over_8 = z / 8;
        if (skip[exponent - start]) {
            ++skipped;
        } else {
            for (size_t index = 0; index < roots.size(); ++index) {
                const auto& root = roots[index];
                Z a = root.slope(z_over_8, modulus);
                Z b = z2 * root.offset;
#ifdef VERIFY_SLOPE
                const Z full_modulus = modulus * z;
                const Z direct_correction = mod(2639 * initial_roots[index].inverse, 8 * padding * z);
                const Z direct_slope =
                    mod(initial_roots[index].value + z2 / 8 * direct_correction, full_modulus);
                assert(direct_slope == z * a + root.tail);
#endif
                auto [u, v] = lattice_basis(1, a, modulus);
                Z det = determinant(u, v);
                if (det < 0) {
                    det = -det;
                    std::swap(u, v);
                }
                assert(det == modulus);
                count += check_box(u, v, {5 * z, 6 * z, -145 * z - 1 - b, -119 * z - b},
                                   det, b, root.tail, 0, z, 1);
                count += check_box(u, v, {5 * z, 6 * z, 113 * z - 1 - b, 139 * z - b},
                                   det, b, root.tail, 0, z, -1);
            }
        }
        if (exponent == start) break;
        z /= 10;
        z2 /= 100;
        modulus /= 100;
        for (size_t index = 0; index < roots.size(); ++index) {
            roots[index].advance(z, modulus, 8 * padding * z);
        }
    }
    std::cout << "E=" << start << ".." << end << ", precision=3E+" << extra
              << ", primitive lattice points=" << count << ", original solutions=0";
    if (argc == 5) std::cout << ", norm obstructions=" << skipped;
    std::cout << '\n';
}
