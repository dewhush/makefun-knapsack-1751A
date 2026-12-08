import os
import sys
from bisect import bisect_right


def dp_capacity(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], dp)]
    return dp[W]


def dp_value(items, S, W):
    inf = 10 ** 30
    dp = [inf] * (S + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a <= b + w else b + w for a, b in zip(dp[v:], dp)]
    for value in range(S, -1, -1):
        if dp[value] <= W:
            return value
    return 0


def pareto(items, W, max_work, max_len):
    ws = [0]
    vs = [0]
    work = 0
    for w, v in items:
        lw = len(ws)
        nw = []
        nv = []
        a = 0
        b = 0
        best = -1
        while a < lw or b < lw:
            if b < lw and ws[b] + w > W:
                b = lw
                continue
            wa = ws[a] if a < lw else W + 1
            wb = ws[b] + w if b < lw else W + 1
            if wa <= wb:
                cw = wa
                cv = vs[a]
                a += 1
                if b < lw and ws[b] + w == cw:
                    t = vs[b] + v
                    if t > cv:
                        cv = t
                    b += 1
            else:
                cw = wb
                cv = vs[b] + v
                b += 1
            if cv > best:
                nw.append(cw)
                nv.append(cv)
                best = cv
        work += lw
        if max_len and len(nw) > max_len:
            return None
        if max_work and work > max_work:
            return None
        ws = nw
        vs = nv
    return vs[-1]


def mitm(items, W):
    half = len(items) // 2

    def enumerate_subsets(arr):
        states = [(0, 0)]
        for w, v in arr:
            states.extend([(a + w, b + v) for a, b in states if a + w <= W])
        return states

    right = enumerate_subsets(items[half:])
    right.sort()
    bw = []
    bv = []
    best = -1
    for w, v in right:
        if v > best:
            bw.append(w)
            bv.append(v)
            best = v

    answer = 0
    for w, v in enumerate_subsets(items[:half]):
        i = bisect_right(bw, W - w) - 1
        if i >= 0:
            t = v + bv[i]
            if t > answer:
                answer = t
    return answer


def reduce_items(items, W):
    items.sort()
    kept = []
    i = 0
    total = len(items)
    while i < total:
        w = items[i][0]
        j = i
        while j < total and items[j][0] == w:
            j += 1
        limit = W // w
        values = [item[1] for item in items[i:j]]
        if len(values) > limit:
            values.sort(reverse=True)
            del values[limit:]
        for v in values:
            kept.append((w, v))
        i = j
    return kept


def solve_case(nums, pos):
    n = nums[pos]
    W = nums[pos + 1]
    pos += 2
    end = pos + 2 * n
    items = []
    total_weight = 0
    total_value = 0
    while pos < end:
        w = nums[pos]
        v = nums[pos + 1]
        pos += 2
        if w <= W and v > 0:
            items.append((w, v))
            total_weight += w
            total_value += v

    if not items:
        return 0, pos
    if total_weight <= W:
        return total_value, pos

    count = len(items)
    if W <= 10000 and count > 4 * (W + 1):
        items = reduce_items(items, W)
        count = len(items)
        total_weight = sum(w for w, _ in items)
        total_value = sum(v for _, v in items)
        if not items:
            return 0, pos
        if total_weight <= W:
            return total_value, pos

    cap_ok = W <= 2000000
    val_ok = total_value <= 2000000
    huge = 10 ** 30
    cap_cost = count * (W + 1) if cap_ok else huge
    val_cost = count * (total_value + 1) if val_ok else huge
    cheapest = cap_cost if cap_cost <= val_cost else val_cost

    if cheapest > 20000 and not (val_cost <= cap_cost and total_value < 5000):
        items.sort(key=lambda item: -item[1])
        if cap_ok or val_ok:
            result = pareto(items, W, cheapest // 6, 0)
        elif count <= 30:
            result = pareto(items, W, 0, 6000)
        else:
            result = pareto(items, W, 0, 0)
        if result is not None:
            return result, pos

    if cap_ok and (not val_ok or cap_cost <= val_cost):
        return dp_capacity(items, W), pos
    if val_ok:
        return dp_value(items, total_value, W), pos
    return mitm(items, W), pos


def main():
    args = sys.argv[1:]
    if len(args) >= 2:
        in_path = args[0]
        out_path = args[1]
    else:
        source = None
        for name in os.listdir('/input'):
            if name.endswith('.in'):
                source = name
                break
        in_path = os.path.join('/input', source)
        out_path = os.path.join('/output', source[:-3] + '.out')

    with open(in_path) as handle:
        nums = list(map(int, handle.read().split()))

    cases = nums[0]
    pos = 1
    answers = []
    for _ in range(cases):
        answer, pos = solve_case(nums, pos)
        answers.append(str(answer))

    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, 'w') as handle:
        handle.write('\n'.join(answers) + '\n')


main()
