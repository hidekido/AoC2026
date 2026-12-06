"""Day 3"""
from utils import *  # noqa: F401,F403  (ints, lines, grid, Counter, defaultdict, ...)


def parse(data: str):
    return data.strip().splitlines()


def part1(data: str):
    xs = parse(data)
    n, m = len(xs), len(xs[0])
    grid = [[True] * m for _ in range(n)]
    
    for i, _ in enumerate(xs):
        for j, _ in enumerate(xs[i]):
            grid[i][j] = xs[i][j] == '#'
    res = 0
    for i, _ in enumerate(grid):
        for j, _ in enumerate(grid[i]):
            if not grid[i][j]:
                continue
            for add in range(1, min(i, j) + 1):
                x = i - add
                y = j - add
                
                if not grid[x][y]:
                    continue
                
                if grid[i][y] and grid[x][j]:
                    res += 1
    return res


def part2(data: str):
    xs = parse(data)
    n, m = len(xs), len(xs[0])
    grid = [[True] * m for _ in range(n)]
    
    for i, _ in enumerate(xs):
        for j, _ in enumerate(xs[i]):
            grid[i][j] = xs[i][j] == '#'
    res = 0
    for i in range(n):
        for j in range(m):
            if not grid[i][j]:
                continue
            for x in range(i):
                for y in range(j + 1):
                    if not grid[x][y]:
                        continue
                    hor = i - x
                    ver = j - y
                    diff = (hor - ver)
                    if diff % 2 != 0:
                        continue
                    diff = diff // 2
                    ii, jj = x + diff, j + diff
                    xx, yy = i - diff, y - diff
                    if ii >= n or ii < 0 or jj >= m or jj < 0 or xx < 0 or xx >= n or yy < 0 or yy >= m:
                        continue
                    print((i,j), (x, y), (ii,jj), (xx, yy))
                    if grid[ii][jj] and grid[xx][yy]:
                        
                        res += 1
    return res
