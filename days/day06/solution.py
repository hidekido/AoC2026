"""Day 6"""
from utils import *  # noqa: F401,F403  (ints, lines, grid, Counter, defaultdict, ...)


def parse(data: str):
    xs = data.strip().splitlines()
    grid = defaultdict(int)
    for line in xs:
        source, targets = line.split("-")
        source = int(source)
        targets = targets.split(",")
        if not grid[source]:
            grid[source] = {}
        for target in targets:
            target = int(target)
            grid[source][target] = 1
            if not grid[target]:
                grid[target] = {}
            grid[target][source] = 1
    return grid


def part1(data: str):
    grid = parse(data)
    total = len(grid)
    start = -1
    for node in grid:
        if len(grid[node]) == 2:
            start = node
            break
    target = int(math.sqrt(total)) // 2
    visited = defaultdict(int)
    for _ in range(target):
        layer = []
        for next in grid[start]:
            if visited[next]:
                continue
            visited[next] = True
            layer.append(next)
        for next in grid[layer[0]]:
            if next in grid[layer[1]] and next != start:
                start = next
                break

    return start


REAL_ANCHORS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}


def part2(data: str, anchors=REAL_ANCHORS, target=2026):
    grid = parse(data)
    for corner in grid:
        if len(grid[corner]) != 2:
            continue
        for bot in grid[corner]:
            pos = solve2(corner, bot, grid)
            shifts = {(ax - pos[i][0], ay - pos[i][1]) for i, (ax, ay) in anchors.items()}
            if len(shifts) == 1:
                (dx, dy), = shifts
                x, y = pos[target]
                return f"{x + dx},{y + dy}"
    return None

def solve2(start, bot, grid):
    pos = {start: [0, 0]}
    pos[bot] = [1, 0]
    top = start
    layer = [bot]
    while True:
        right = -1
        for node in grid[top]:
            if node not in pos:
                right = node
                break
        if right == -1:
            break
        for node in grid[bot]:
            if node in grid[right] and node != top:
                bot = node
                break
        pos[right] = [pos[top][0], pos[top][1] + 1]
        pos[bot] = [pos[top][0] + 1, pos[top][1] + 1]
        top = right
        layer.append(bot)
    while len(layer) > 0:
        nextLayer = []
        for node in layer:
            for next in grid[node]:
                if next in pos:
                    continue
                pos[next] = [pos[node][0] + 1, pos[node][1]]
                nextLayer.append(next)
        layer = nextLayer
    return pos