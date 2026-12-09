"""Day 9"""
from utils import *  # noqa: F401,F403  (ints, lines, grid, Counter, defaultdict, ...)


def parse(data: str):
    return data.strip().splitlines()

dirs = [[0, 1], [1, 0], [-1, 0], [0, -1]]

def part1(data: str):
    xs = parse(data)
    grid = [list(s) for s in xs]
    n, m = len(xs), len(xs[0])
    changed = True
    while changed:
        changed = False
        for i in range(n):
            for j in range(m):
                if mark(i, j, grid):
                    changed = True
    res = 0
    
    prices = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    for i in range(n):
        for j in range(m):
            if grid[i][j] in prices:
                res += prices[grid[i][j]] * (1 + i + 1000 * j)
    return res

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
    xs = parse(data)
    return None
