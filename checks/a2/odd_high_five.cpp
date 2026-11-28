// A2-F12. The inherited integrality gate uses 40000*T+34375, which equals K*M0.
#define A2_TAIL_U 40000
#define A2_MAX_KEY 405000
#include "periodic_recovery.hpp"

constexpr Long tail_denominator = 859375;
constexpr Long tail_scale = 1000000;
constexpr int b_constant = 34375;
constexpr int block_coefficient = 40000;

Long power_of(int base, int exponent) {
  Long result = 1;
  for (int i = 0; i < exponent; ++i)
    result *= base;
  return result;
}

int plus_cases(int m, int J, int C, int common, int &short_residues) {
  const int scale2 = 1 << m;
  const int modulus = power_of(5, m + 1);
  int rows = 0;
  for (int n = 5; n <= J + 1; ++n) {
    // Beyond n=J the normalized prefix power vanishes modulo the test modulus.
    const bool long_prefix = n == J + 1;
    const Long S = long_prefix ? 0 : power_of(10, n) / power_of(5, J - m);
    const Long dividend = scale2 * S + C;
    const Long constant = (scale2 / 2) * common * dividend;
    const Long linear = C + (scale2 / 2) * S;
    const int first = residue(-Wide(constant) * inverse(linear % modulus, modulus), modulus);
    ++rows;
    for (int K = first; 10 * K < 101 * common * scale2; K += modulus) {
      if (K <= common * scale2 || std::gcd(K, 10 * C) != 1)
        continue;
      assert(!long_prefix);
      assert(dividend % K != 0);
      ++short_residues;
    }
  }
  return rows;
}

int verify_plus_cases() {
  int rows = 0, short_residues = 0;
  for (const auto &shape : {std::array<int, 3>{4, 5, 3}, {5, 7, 1}, {6, 7, 11}})
    rows += plus_cases(shape[0], shape[1], shape[2], 1, short_residues);
  for (int m : {4, 5, 6}) {
    const int scale = 1 << m;
    for (int C = scale / 2 + 1; C < scale; C += 2) {
      if (C % 5 == 0 || (m >= 5 && 235 * C * C <= 121 * scale * scale))
        continue;
      for (int common = 1; common <= C; ++common) {
        if (C % common != 0 || std::gcd(common, C / common) != 1)
          continue;
        bool supported = true;
        for (int p = 3; p <= common; p += 4)
          if (common % p == 0)
            supported = false;
        if (supported)
          rows += plus_cases(m, m, C, common, short_residues);
      }
    }
  }
  assert(short_residues == 3);
  return rows;
}

bool in_window(int k, int a) {
  const int pn = k < 400000 ? 40000 : 1;
  const int pd = k < 400000 ? k : 10;
  const Wide left = Wide(pd + pn) * (pd + pn);
  const Wide right = Wide(100) * pn * pn;
  return Wide(a) * a * left * right <
         Wide(tail_denominator) * tail_denominator *
             (right * 81 * pd * pd - 64 * left * right - left * pd * pd);
}

std::vector<Gate> restrictions(int k, int p, const Gate &integral, bool expanded) {
  const auto &orbit_p = powers[p];
  const int period = orbit_p.size();
  const int relative_period = period / std::gcd(integral.period, period);
  const Long bk = Long(b_constant % p) * (k % p) % p;
  const int h = residue(Wide(k + 40000) * (k + 40000) - Wide(400000) * 400000, p);
  const Long ab = 8 * tail_denominator % p;
  const Long au = 8 * tail_scale % p;
  const Long coefficient = block_coefficient % p;
  const Long constant = b_constant % p;
  const auto &square = squares[p];
  std::vector<Gate> by_a;
  for (int a = 0; a < p; ++a) {
    Gate gate{relative_period, {}};
    const Long hc = Long(h) * (ab * ab + a * a) % p;
    const Long p2 = (bk * bk * au * au - hc * coefficient * coefficient) % p;
    const Long p1 = (2 * (bk * bk * au * a - hc * coefficient * constant)) % p;
    const Long p0 = (bk * bk * a * a - hc * constant * constant) % p;
    for (int j = 0; j < relative_period; ++j) {
      const int i = (integral.allowed.front() + Long(j) * integral.period) % period;
      const Long T = orbit_p[i];
      const Long left = bk * ((au * T + a) % p) % p;
      const Long right = (coefficient * T + constant) % p;
      const Long value = expanded ? (p2 * T + p1) * T + p0
                                  : left * left - hc * right * right;
      if (square[residue(value, p)])
        gate.allowed.push_back(j);
    }
    by_a.push_back(std::move(gate));
  }
  return by_a;
}

void exclude_minus_cases(bool expanded) {
  for (int i = 2; i <= A2_MAX_KEY; ++i)
    if (!spf[i])
      for (int j = i; j <= A2_MAX_KEY; j += i)
        if (!spf[j])
          spf[j] = i;
  for (int p = 3; p <= 1201; ++p)
    if (p != 5 && spf[p] == p) {
      primes.push_back(p);
      powers[p] = orbit(p);
      squares[p] = std::vector<bool>(p);
      for (int i = 0; i < p; ++i)
        squares[p][i * i % p] = true;
    }
  Long geometry_keys = 0, integral_keys = 0, labels = 0;
  for (int k = 40001; k < 404000; ++k) {
    if (k % 11 != 7 || k % 4 != 3 || (k % 5 != 2 && k % 5 != 3) ||
        !in_window(k, tail_scale))
      continue;
    ++geometry_keys;
    const Gate integral = integral_gate(1, b_constant, k);
    if (integral.allowed.empty())
      continue;
    ++integral_keys;
    std::vector<int> candidates;
    for (int a = tail_scale + 1; in_window(k, a); a += 2)
      if (a % 5 && a % 11)
        candidates.push_back(a);
    labels += candidates.size();
    std::vector<std::vector<Gate>> gates_by_prime;
    std::vector<int> used_primes;
    auto ordered = primes;
    std::stable_sort(ordered.begin(), ordered.end(), [&](int p, int q) {
      const int p_period = powers[p].size(), q_period = powers[q].size();
      return p_period / std::gcd(p_period, integral.period) <
             q_period / std::gcd(q_period, integral.period);
    });
    for (int p : ordered) {
      auto allowed = restrictions(k, p, integral, expanded);
      std::erase_if(candidates, [&](int a) { return allowed[a % p].allowed.empty(); });
      if (candidates.empty())
        break;
      used_primes.push_back(p);
      gates_by_prime.push_back(std::move(allowed));
      if ((used_primes.size() % 8 == 0 && candidates.size() < 3000) || p == ordered.back()) {
        std::erase_if(candidates, [&](int a) {
          std::vector<Gate> gates;
          for (size_t i = 0; i < used_primes.size(); ++i)
            gates.push_back(gates_by_prime[i][a % used_primes[i]]);
          return propagate(std::move(gates));
        });
        if (candidates.empty())
          break;
      }
    }
    assert(candidates.empty());
  }
  assert(geometry_keys == 234 && integral_keys == 81 && labels == 3327533);
  std::cout << "geometry keys=" << geometry_keys << "; integral keys=" << integral_keys
            << "; periodic labels=" << labels << "; residual=0\n";
}

int main(int argc, char **argv) {
  const bool expanded = argc > 1 && std::string(argv[1]) == "--expanded";
  const int rows = verify_plus_cases();
  std::cout << "5-adic plus cases=" << rows << "; three short residues fail integrality\n";
  exclude_minus_cases(expanded);
}
