"""Day 9"""
from utils import *  # noqa: F401,F403  (ints, lines, grid, Counter, defaultdict, ...)


def parse(data: str):
    return [list(s) for s in data.strip().splitlines()] 

dirs = [[0, 1], [1, 0], [-1, 0], [0, -1]]
prices = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

def part1(data: str):
    grid = parse(data)
    n, m = len(grid), len(grid[0])
    naive(grid)
    res = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] in prices:
                res += prices[grid[i][j]] * (1 + i + 1000 * j)
    return res

def naive(grid):
    n, m = len(grid), len(grid[0])
    changed = True
    while changed:
        changed = False
        for i in range(n):
            for j in range(m):
                if mark(i, j, grid):
                    changed = True

def mark(i, j, grid):
    if grid[i][j] != '.':
        return False
    connections = []
    if i + 1 < len(grid) and (grid[i + 1][j] == '|' or grid[i + 1][j] == 'J' or grid[i + 1][j] == 'L'):
        connections.append("below")
    if i - 1 >= 0 and (grid[i - 1][j] == '|' or grid[i - 1][j] == 'F' or grid[i - 1][j] == '7'):
        connections.append("above")
    if j + 1 < len(grid[0]) and (grid[i][j + 1] == '-' or grid[i][j + 1] == 'J' or grid[i][j + 1] == '7'):
        connections.append("right")
    if j - 1 >= 0 and (grid[i][j - 1] == '-' or grid[i][j - 1] == 'F' or grid[i][j - 1] == 'L'):
        connections.append("left")

    if "below" in connections and "above" in connections:
        grid[i][j] = '|'
    elif "right" in connections and "left" in connections:
        grid[i][j] = '-'
    elif "below" in connections and "left" in connections:
        grid[i][j] = '7'
    elif "below" in connections and "right" in connections:
        grid[i][j] = 'F'
    elif "above" in connections and "left" in connections:
        grid[i][j] = 'J'
    elif "above" in connections and "right" in connections:
        grid[i][j] = 'L'
    if grid[i][j] != '.':
        return True
    
    if i + 1 < len(grid) and grid[i + 1][j] == '.':
        connections.append("below")
    if i - 1 >= 0 and grid[i - 1][j] == '.':
        connections.append("above")
    if j + 1 < len(grid[0]) and grid[i][j + 1] == '.':
        connections.append("right")
    if j - 1 >= 0 and grid[i][j - 1] == '.':
        connections.append("left")
    
    if len(connections) != 2:
        return False
    
    if "below" in connections and "above" in connections:
        grid[i][j] = '|'
    elif "right" in connections and "left" in connections:
        grid[i][j] = '-'
    elif "below" in connections and "left" in connections:
        grid[i][j] = '7'
    elif "below" in connections and "right" in connections:
        grid[i][j] = 'F'
    elif "above" in connections and "left" in connections:
        grid[i][j] = 'J'
    elif "above" in connections and "right" in connections:
        grid[i][j] = 'L'
    if grid[i][j] != '.':
        return True
    return False

def part2(data: str):
    grid = parse(data)
    naive(grid)
    n, m = len(grid), len(grid[0])
    parents = defaultdict(tuple)
    w = defaultdict(int)
    for i in range(n):
        for j in range(m):
            parents[(i, j)] = (i, j)
            w[(i, j)] = 1
    cons = defaultdict(list)
    obs = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == '#':
                obs += 1

    def find(val):
        if val != parents[val]:
            parents[val] = find(parents[val])
        return parents[val]

    def union(a, b):
        aa = find(a)
        bb = find(b)
        if aa == bb and w[aa] != n * m - obs:
            return
        cons[a].append(b)
        cons[b].append(a)
        if w[aa] > w[bb]:
            parents[bb] = aa
            w[aa] += w[bb]
        else:
            parents[aa] = bb
            w[bb] += w[aa]


    
    for i in range(n):
        for j in range(m):
            match grid[i][j]:
                case '-':
                    union((i, j - 1), (i, j))
                    union((i, j + 1), (i, j))
                case '|':
                    union((i - 1, j), (i, j))
                    union((i + 1, j), (i, j))
                case 'L':
                    union((i - 1, j), (i, j))
                    union((i, j + 1), (i, j))
                case 'J':
                    union((i - 1, j), (i, j))
                    union((i, j - 1), (i, j))
                case 'F':
                    union((i + 1, j), (i, j))
                    union((i, j + 1), (i, j))
                case '7':
                    union((i + 1, j), (i, j))
                    union((i, j - 1), (i, j))

    changed = True
    while changed:
        changed = False
        for i in range(n):
            for j in range(m):
                if grid[i][j] == '#':
                    continue
                cand = []
                if len(cons[(i, j)]) == 2:
                    continue
                for x, y in dirs:
                    if i + x < 0 or i + x >= n or j + y < 0 or j + y >= m:
                        continue
                    if grid[i + x][j + y] == '#':
                        continue
                    if len(cons[(i, j)]) == 2 or len(cons[(i + x, j + y)]) == 2:
                        continue
                    a, b = find((i, j)), find((i + x, j + y))
                    if a == b and w[a] != n * m - obs:
                        continue
                    cand.append((i + x, j + y))
                if len(cand) == 1:
                    union((i, j), cand[0])
                    changed = True
                if len(cand) == 2 and find(cand[0]) != find(cand[1]) and len(cons[(i, j)]) == 0:
                    union((i, j), cand[0])
                    union((i, j), cand[1])
                    changed = True

    res = 0

    for i in range(n):
        for j in range(m):
            base = 0
            if (i + 1, j) in cons[(i, j)] and (i, j + 1) in cons[(i, j)]:
                base = prices['F']
                grid[i][j] = 'F'
            elif (i - 1, j) in cons[(i, j)] and (i, j + 1) in cons[(i, j)]:
                base = prices['L']
                grid[i][j] = 'L'
            elif (i, j - 1) in cons[(i, j)] and (i + 1, j) in cons[(i, j)]:
                base = prices['7']
                grid[i][j] = '7'
            elif (i, j - 1) in cons[(i, j)] and (i - 1, j) in cons[(i, j)]:
                base = prices['J']
                grid[i][j] = 'J'
            elif (i, j - 1) in cons[(i, j)] and (i, j + 1) in cons[(i, j)]:
                base = prices['-']
                grid[i][j] = '-'
            elif (i - 1, j) in cons[(i, j)] and (i + 1, j) in cons[(i, j)]:
                base = prices['|']
                grid[i][j] = '|'
            res += base * (1 + i + j * 1000)

    return res

