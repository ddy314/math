"""Runner and audit for the portable r=24 decimal ray lattice certificate (E <= 200000)."""

import argparse
import concurrent.futures
import os
import re
import subprocess
import tempfile
from math import isqrt
from pathlib import Path

from sympy import n_order, primerange

CPP_SOURCE = Path(__file__).with_name("lattice_scan.cpp")
OUTPUT_RE = re.compile(
    r"E=(\d+)\.\.(\d+), precision=3E\+(\d+), primitive lattice points=(\d+), original solutions=(\d+)"
    r"(?:, norm obstructions=(\d+))?"
)


def discrete_log(prime: int, target: int, order: int) -> int:
    width = isqrt(order) + 1
    lookup: dict[int, int] = {}
    value = 1
    for digit in range(width):
        lookup.setdefault(value, digit)
        value = (100 * value) % prime
    step = pow(value, -1, prime)
    value = target
    for block in range(width):
        if value in lookup:
            return (width * block + lookup[value]) % order
        value = (value * step) % prime
    raise ArithmeticError("Target is outside the cyclic subgroup")


def write_obstruction_sieve(first: int, last: int, prime_limit: int, path: Path) -> int:
    """Generate p <= prime_limit (p % 4 == 3) odd-depth witnesses for S_E = 816*100^E - 31."""
    excluded = [0] * (last - first + 1)
    for prime in primerange(3, prime_limit + 1):
        if prime % 4 != 3 or 816 % prime == 0 or prime == 31:
            continue
        target = (31 * pow(816, -1, prime)) % prime
        if pow(target, (prime - 1) // 2, prime) != 1:
            continue
        period = int(n_order(100, prime))
        if pow(target, period, prime) != 1:
            continue
        residue = discrete_log(prime, target, period)
        assert pow(100, residue, prime) == target
        start = first + ((residue - first) % period)
        square = prime * prime
        power_100 = pow(100, start, square)
        step = pow(100, period, square)
        for exponent in range(start, last + 1, period):
            if not excluded[exponent - first] and (816 * power_100 - 31) % square:
                excluded[exponent - first] = prime
            power_100 = (power_100 * step) % square
    count = 0
    with path.open("w") as handle:
        for exponent, prime in enumerate(excluded, first):
            if prime:
                assert (816 * pow(100, exponent, prime) - 31) % prime == 0
                assert (816 * pow(100, exponent, prime * prime) - 31) % (prime * prime) != 0
                handle.write(f"{exponent} {prime}\n")
                count += 1
    return count


def compile_scanner(output: Path, *, ubsan: bool = False, verify_slope: bool = False) -> None:
    cmd = ["g++", "-O3", "-std=c++20", "-Wall", "-Wextra"]
    if ubsan:
        cmd += ["-fsanitize=undefined", "-fno-sanitize-recover=all"]
    if verify_slope:
        cmd.append("-DVERIFY_SLOPE")
    cmd += [str(CPP_SOURCE), "-o", str(output), "-lgmpxx", "-lgmp"]
    subprocess.run(cmd, check=True)


def run_scanner(
    binary: Path, start: int, end: int, extra: int, sieve: Path | None = None
) -> tuple[int, int, int | None]:
    cmd = [str(binary), str(start), str(end), str(extra)]
    if sieve is not None:
        cmd.append(str(sieve))
    res = subprocess.run(cmd, check=True, capture_output=True, text=True)
    match = OUTPUT_RE.fullmatch(res.stdout.strip())
    assert match, f"Unexpected scanner output: {res.stdout!r}"
    s_out, e_out, p_out, pts, sols, obs = match.groups()
    assert (int(s_out), int(e_out), int(p_out)) == (start, end, extra)
    assert int(sols) == 0
    return int(pts), int(sols), (int(obs) if obs is not None else None)


def quick_audit() -> None:
    with tempfile.TemporaryDirectory(prefix="ray24-scan-quick-") as tmpdir:
        tmp = Path(tmpdir)
        binary = tmp / "scan_ubsan_slope"
        compile_scanner(binary, ubsan=True, verify_slope=True)
        # Verify E=13..18 with extra=6 and E=19..2000 with extra=12 under UBSan + VERIFY_SLOPE.
        pts1, sols1, _ = run_scanner(binary, 13, 18, 6)
        pts2, sols2, _ = run_scanner(binary, 19, 2000, 12)
        assert pts1 == 0 and sols1 == 0 and pts2 == 0 and sols2 == 0

        # Boundary checks matching decimal_ray_lattice.py at E=13, 26, 1000 and mod-z^3 test at E=1285.
        for exp, ext in ((13, 6), (26, 12), (1000, 12)):
            pts_b, sols_b, _ = run_scanner(binary, exp, exp, ext)
            assert pts_b == 0 and sols_b == 0
        pts_1285_coarse, sols_1285_coarse, _ = run_scanner(binary, 1285, 1285, 0)
        pts_1285_fine, sols_1285_fine, _ = run_scanner(binary, 1285, 1285, 4)
        assert pts_1285_coarse > 0 and sols_1285_coarse == 0
        assert pts_1285_fine == 0 and sols_1285_fine == 0

        # Verify self-certified obstruction sieve integration on 1001..2000.
        sieve = tmp / "sieve_2000.txt"
        n_obs = write_obstruction_sieve(1001, 2000, 30000, sieve)
        pts_s, sols_s, obs_s = run_scanner(binary, 1001, 2000, 12, sieve)
        assert pts_s == 0 and sols_s == 0 and obs_s == n_obs and n_obs > 0

        print(
            f"PASS quick scan (UBSan + VERIFY_SLOPE): E=13..2000 primitive=0 solutions=0; "
            f"E=1285 extra=0 lattice_pts={pts_1285_coarse}, extra=4 lattice_pts=0; "
            f"sieve_obs(1001..2000)={n_obs}"
        )


def full_certificate() -> None:
    with tempfile.TemporaryDirectory(prefix="ray24-scan-full-") as tmpdir:
        tmp = Path(tmpdir)
        binary = tmp / "scan_fast"
        compile_scanner(binary, ubsan=False, verify_slope=False)
        sieve = tmp / "sieve_250000.txt"
        n_obs = write_obstruction_sieve(19, 200000, 300000, sieve)

        pts1, sols1, _ = run_scanner(binary, 13, 18, 6)
        assert pts1 == 0 and sols1 == 0

        ranges = [(19, 2000)]
        step = 2000
        for start in range(2001, 200001, step):
            ranges.append((start, min(start + step - 1, 200000)))

        workers = min(os.cpu_count() or 4, 9)
        total_obs = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
            futs = [
                pool.submit(run_scanner, binary, a, b, 12, sieve) for a, b in ranges
            ]
            for fut in concurrent.futures.as_completed(futs):
                pts, sols, obs = fut.result()
                assert pts == 0 and sols == 0 and obs is not None
                total_obs += obs

        assert total_obs == n_obs
        print(
            f"PASS full certificate: E=13..200000 (199,988 exponents), "
            f"norm obstructions={total_obs}, primitive lattice points=0, original solutions=0"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true", help="Scan full range E=13..200000")
    args = parser.parse_args()
    if args.full:
        full_certificate()
    else:
        quick_audit()


if __name__ == "__main__":
    main()
