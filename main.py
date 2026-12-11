import os


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(input_dir)[0]
    with open(input_dir + '/' + name, 'rb') as fh:
        nums = list(map(int, fh.read().split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        # Pack each non-loop edge into one int: (w << 2b) | (u << b) | v with
        # b = bits needed for a vertex id (n <= 50000 < 2^16, w < 2^62), so
        # sorting plain ints orders by weight and is far faster than tuples.
        b = (n - 1).bit_length()
        sh2 = b + b
        mask = (1 << b) - 1
        packed = [(w << sh2) | (u << b) | v
                  for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3])
                  if u != v]
        if len(packed) < n - 1:
            ans = -1
        else:
            packed.sort()
            parent = list(range(n))
            total = 0
            taken = 0
            need = n - 1
            for e in packed:
                u = (e >> b) & mask
                v = e & mask
                ru = u
                while parent[ru] != ru:
                    parent[ru] = parent[parent[ru]]
                    ru = parent[ru]
                rv = v
                while parent[rv] != rv:
                    parent[rv] = parent[parent[rv]]
                    rv = parent[rv]
                if ru != rv:
                    parent[ru] = rv
                    total += e >> sh2
                    taken += 1
                    if taken == need:
                        break
            ans = total if taken == need else -1
    with open(output_dir + '/' + name[:-3] + '.out', 'w') as fh:
        fh.write(str(ans) + '\n')


main()
