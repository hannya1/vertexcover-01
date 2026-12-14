# Exact minimum vertex cover for batches of graphs on up to 40 vertices.
#
# Per connected component: bipartite components (trees, forests, grids,
# crown graphs, ...) are solved exactly by Koenig's theorem with a maximum
# matching. Every other component is solved as a maximum clique problem on
# the complement graph (cover = n - alpha) with a bitmask Tomita MCS
# branch-and-bound: greedy colouring of the candidate set gives the bound,
# vertices are expanded in reverse colour order. Leaf reductions shrink
# sparse components before either step. Adjacency is one Python int bitmask
# per vertex, so duplicate edges and isolated vertices cost nothing.
# Reads the only file in /input and writes /output/<id>.out; explicit
# in/out paths may be passed as argv for local testing.
import os
import sys


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m &= ~b


def components(adj, mask):
    comps = []
    while mask:
        lsb = mask & -mask
        stack = [lsb.bit_length() - 1]
        comp = 0
        mask &= ~lsb
        while stack:
            v = stack.pop()
            comp |= 1 << v
            nb = adj[v] & mask
            while nb:
                b = nb & -nb
                stack.append(b.bit_length() - 1)
                mask &= ~b
                nb &= ~b
        comps.append(comp)
    return comps


def bipartite_cover(adj, mask):
    """Minimum cover size if the component is bipartite, else None."""
    color = {}
    for s in bits(mask):
        if s in color:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            v = stack.pop()
            for u in bits(adj[v] & mask):
                cu = color.get(u)
                if cu is None:
                    color[u] = color[v] ^ 1
                    stack.append(u)
                elif cu == color[v]:
                    return None
    match_r = {}

    def augment(v, seen):
        for u in bits(adj[v] & mask):
            if u in seen:
                continue
            seen.add(u)
            w = match_r.get(u)
            if w is None or augment(w, seen):
                match_r[u] = v
                return True
        return False

    return sum(1 for v in bits(mask)
               if color[v] == 0 and augment(v, set()))


def max_clique_size(cadj, mask, best):
    """Tomita MCS maximum clique; cadj[v] is a bitmask, best a lower bound."""

    def expand(cands, depth):
        nonlocal best
        order = []
        colors = []
        p = cands
        color = 0
        while p:
            color += 1
            avail = p
            while avail:
                b = avail & -avail
                v = b.bit_length() - 1
                order.append(v)
                colors.append(color)
                p &= ~b
                avail &= ~b
                avail &= ~cadj[v]
        for idx in range(len(order) - 1, -1, -1):
            if depth + colors[idx] <= best:
                return
            v = order[idx]
            new = cands & cadj[v]
            if new:
                expand(new, depth + 1)
            elif depth + 1 > best:
                best = depth + 1
            cands &= ~(1 << v)

    expand(mask, 0)
    return best


def greedy_alpha(adj, mask):
    """One min-degree greedy independent set: a lower bound on alpha."""
    cnt = 0
    m = mask
    while m:
        bv = -1
        bd = 99
        for v in bits(m):
            d = (adj[v] & m).bit_count()
            if d < bd:
                bd = d
                bv = v
                if d <= 1:
                    break
        cnt += 1
        m &= ~(adj[bv] | (1 << bv))
    return cnt


def solve_component(adj, comp):
    # Leaf reduction: a leaf's neighbour is in some minimum cover.
    taken = 0
    mask = comp
    while True:
        leaf_nb = -1
        iso = 0
        for v in bits(mask):
            d = adj[v] & mask
            if d == 0:
                iso |= 1 << v
            elif d & (d - 1) == 0:
                leaf_nb = d.bit_length() - 1
                break
        if iso:
            mask &= ~iso
            continue
        if leaf_nb < 0:
            break
        taken += 1
        mask &= ~(1 << leaf_nb)
    if mask == 0:
        return taken
    total = taken
    for sub in components(adj, mask):
        bc = bipartite_cover(adj, sub)
        if bc is not None:
            total += bc
            continue
        cadj = [0] * len(adj)
        for v in bits(sub):
            cadj[v] = sub & ~adj[v] & ~(1 << v)
        alpha = max_clique_size(cadj, sub, greedy_alpha(adj, sub))
        total += sub.bit_count() - alpha
    return total


def solve(adj, n):
    return sum(solve_component(adj, comp)
               for comp in components(adj, (1 << n) - 1))


def main():
    if len(sys.argv) > 2:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
        out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
        name = os.listdir(in_dir)[0]
        in_path = os.path.join(in_dir, name)
        out_path = os.path.join(out_dir, name[:-2] + 'out')
    with open(in_path, 'rb') as f:
        nums = list(map(int, f.read().split()))
    out = []
    i = 1
    for _ in range(nums[0] if nums else 0):
        n, m = nums[i], nums[i + 1]
        i += 2
        adj = [0] * n
        for _ in range(m):
            u, v = nums[i], nums[i + 1]
            i += 2
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        out.append(str(solve(adj, n)))
    with open(out_path, 'w') as f:
        f.write('\n'.join(out) + ('\n' if out else ''))


if __name__ == '__main__':
    main()
