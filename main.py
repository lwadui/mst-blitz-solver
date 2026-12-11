import os


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(input_dir)[0]
    with open(input_dir + '/' + name, 'rb') as fh:
        nums = list(map(int, fh.read().split()))
    n = nums[0]
    if n == 1:
        ans = 0
    else:
        edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
        parent = list(range(n))
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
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
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    with open(output_dir + '/' + name[:-3] + '.out', 'w') as fh:
        fh.write(str(ans) + '\n')


main()
