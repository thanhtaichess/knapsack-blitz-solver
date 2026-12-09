"""Exact 0/1 knapsack solver.

Reads one batch file from /input/<id>.in and writes the answers, one per
case, to /output/<id>.out.

Every case in a batch is guaranteed to satisfy at least one of four
bounds, and the solver picks, per case, the method that is cheap under
the bound that case meets:

  * all usable items fit        -> their total value is the answer
  * n * W small                  -> dynamic programming over capacities
  * n * (total value) small      -> dynamic programming over values
  * n <= 30                      -> meet in the middle

Only the Python standard library is used.
"""

import os
from bisect import bisect_right

_INF = 1 << 62


def _dp_capacity(items, cap):
    """Max value with capacity `cap`; dp[c] = best value using weight <= c."""
    dp = [0] * (cap + 1)
    for w, v in items:
        # new[c] = max(dp[c], dp[c - w] + v) for c >= w, read from a copy.
        src = dp[:cap + 1 - w]
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], src)]
    return dp[cap]


def _dp_value(items, total_value, cap):
    """Min weight achieving each value; answer is the largest reachable."""
    dp = [_INF] * (total_value + 1)
    dp[0] = 0
    cur = 0
    for w, v in items:
        src = dp[:cur + 1]
        dp[v:v + cur + 1] = [a if a <= b + w else b + w
                             for a, b in zip(dp[v:v + cur + 1], src)]
        cur += v
    for value in range(total_value, 0, -1):
        if dp[value] <= cap:
            return value
    return 0


def _subsets(items):
    out = [(0, 0)]
    for w, v in items:
        out += [(sw + w, sv + v) for sw, sv in out]
    return out


def _meet_middle(items, cap):
    half = len(items) // 2
    left = _subsets(items[:half])
    right = _subsets(items[half:])
    # Prune the right half: sorted by weight, keep only pairs whose value
    # beats every lighter pair (so value is strictly increasing).
    right.sort()
    weights = []
    values = []
    best = -1
    for w, v in right:
        if v > best:
            weights.append(w)
            values.append(v)
            best = v
    ans = 0
    for w, v in left:
        if w > cap:
            continue
        i = bisect_right(weights, cap - w) - 1
        if i >= 0:
            total = v + values[i]
            if total > ans:
                ans = total
    return ans


def _solve_case(items, cap):
    """items: usable (weight <= cap) pairs with value > 0."""
    n = len(items)
    if n == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= cap:
        return total_v
    cost_cap = n * cap
    cost_val = n * total_v
    if n <= 36:
        cost_mitm = n * (1 << ((n + 1) // 2))
        if cost_mitm <= cost_cap and cost_mitm <= cost_val:
            return _meet_middle(items, cap)
    if cost_cap <= cost_val:
        return _dp_capacity(items, cap)
    return _dp_value(items, total_v, cap)


def solve_all(data):
    """Solve a whole batch given as raw bytes; return the output text."""
    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    append = out.append
    for _ in range(t):
        n = nums[pos]
        cap = nums[pos + 1]
        pos += 2
        items = []
        iappend = items.append
        end = pos + 2 * n
        while pos < end:
            w = nums[pos]
            v = nums[pos + 1]
            pos += 2
            if w <= cap and v:
                iappend((w, v))
        append(str(_solve_case(items, cap)))
    return "\n".join(out) + "\n"


def main():
    # In the grading sandbox /input and /output are mounts; the harness
    # also names them in MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    result = solve_all(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(result)


if __name__ == "__main__":
    main()
