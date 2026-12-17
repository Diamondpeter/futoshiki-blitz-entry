# Futoshiki Blitz solver.
# Bitmask domains with queue-driven propagation: singletons clear their
# row/column peers, and every inequality pushes bounds through empty
# cells both ways. Branching picks the fewest-candidates cell (MRV),
# values ascending, copying the small domain list.

import os
import sys


def solve(n, givens, ineqs):
    cells = n * n
    full = (1 << n) - 1
    peers = []
    for r in range(n):
        for c in range(n):
            p = [r * n + j for j in range(n) if j != c]
            p += [i * n + c for i in range(n) if i != r]
            peers.append(p)
    greater = [[] for _ in range(cells)]  # greater[a] = cells that must exceed a
    lesser = [[] for _ in range(cells)]   # lesser[b] = cells that must stay below b
    for a, b in ineqs:
        greater[a].append(b)
        lesser[b].append(a)

    dom = [full] * cells
    for i, v in enumerate(givens):
        if v:
            dom[i] = 1 << (v - 1)

    units = [[r * n + c for c in range(n)] for r in range(n)]
    units += [[r * n + c for r in range(n)] for c in range(n)]

    def propagate(dom, stack):
        # stack holds cells whose domain just shrank.
        while True:
          while stack:
            cell = stack.pop()
            d = dom[cell]
            if d == 0:
                return False
            if d & (d - 1) == 0:  # singleton: clear peers
                nd_bit = ~d
                for p in peers[cell]:
                    pd = dom[p]
                    if pd & d:
                        pd &= nd_bit
                        if pd == 0:
                            return False
                        dom[p] = pd
                        stack.append(p)
            # inequality bounds: neighbours greater than cell must beat
            # its minimum; neighbours lesser must stay under its maximum.
            lo = (d & -d).bit_length()        # minimum value still possible
            hi = d.bit_length()               # maximum value still possible
            keep_above = full ^ ((1 << lo) - 1)
            for b in greater[cell]:
                bd = dom[b]
                nb = bd & keep_above
                if nb != bd:
                    if nb == 0:
                        return False
                    dom[b] = nb
                    stack.append(b)
            keep_below = (1 << (hi - 1)) - 1
            for a in lesser[cell]:
                ad = dom[a]
                na = ad & keep_below
                if na != ad:
                    if na == 0:
                        return False
                    dom[a] = na
                    stack.append(a)
          # hidden singles: a value fitting one cell of a row/column
          # belongs there even if that cell still lists other values.
          progressed = False
          for unit in units:
              seen_once = 0
              seen_twice = 0
              for i in unit:
                  d = dom[i]
                  seen_twice |= seen_once & d
                  seen_once |= d
              hidden = seen_once & ~seen_twice
              while hidden:
                  bit = hidden & -hidden
                  hidden ^= bit
                  for i in unit:
                      if dom[i] & bit:
                          if dom[i] != bit:
                              dom[i] = bit
                              stack.append(i)
                              progressed = True
                          break
          if not progressed:
              return True

    def search(dom):
        # MRV branch cell
        best = -1
        best_count = n + 1
        for i, d in enumerate(dom):
            cnt = d.bit_count()
            if cnt == 0:
                return None
            if 1 < cnt < best_count:
                best_count = cnt
                best = i
                if cnt == 2:
                    break
        if best < 0:
            return dom
        d = dom[best]
        while d:
            bit = d & -d
            d ^= bit
            child = dom[:]
            child[best] = bit
            if propagate(child, [best]):
                solved = search(child)
                if solved is not None:
                    return solved
        return None

    if not propagate(dom, list(range(cells))):
        return None
    solved = search(dom)
    return [d.bit_length() for d in solved]


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    data = None
    out_path = None
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        out_path = os.path.join(out_dir, name[:-3] + ".out")
    else:
        data = sys.stdin.buffer.read()

    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        n = nums[pos]
        k = nums[pos + 1]
        pos += 2
        cells = n * n
        givens = nums[pos:pos + cells]
        pos += cells
        ineqs = []
        for _ in range(k):
            r1, c1, r2, c2 = nums[pos:pos + 4]
            pos += 4
            ineqs.append((r1 * n + c1, r2 * n + c2))
        grid = solve(n, givens, ineqs)
        for r in range(n):
            out_lines.append(" ".join(map(str, grid[r * n:(r + 1) * n])))
    text = "\n".join(out_lines) + "\n"
    if out_path:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
