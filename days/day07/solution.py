"""Day 7"""
from utils import *  # noqa: F401,F403  (ints, lines, grid, Counter, defaultdict, ...)
import numpy as np


def parse(data: str):
    return data.strip().splitlines()


def part1(data: str):
    return solve(data, "SHOVEL")

def part2(data: str):
    return solve(data, "X")

def solve(data: str, target):
    all = parse(data)
    variables = defaultdict(int)
    for raw in all:
        line = raw.split() 
        match line:
            case [a, "is", "at", _]:
                if a not in variables:
                    variables[a] = len(variables)
            case [a, "is", _, "from", b]:
                if a not in variables:
                    variables[a] = len(variables)
                if b not in variables:
                    variables[b] = len(variables)
            case [a, "is", "between", b, "and", c]:
                if a not in variables:
                    variables[a] = len(variables)
                if b not in variables:
                    variables[b] = len(variables)
                if c not in variables:
                    variables[c] = len(variables)
            case _: 
                raise RuntimeError("no matching")
    xs = []
    ansx = []
    ansy = []
    n = len(variables)
    for raw in all:
        line = raw.split() 
        x = [0] * n
        match line:
            case [a, "is", "at", coords]:
                xi, yi = ints(coords)
                index = variables[a]
                x[index] = 1
                ansx.append(xi)
                ansy.append(yi)
            case [a, "is", offset, "from", b]:
                xi, yi = ints(offset)
                a_index = variables[a]
                b_index = variables[b]
                x[a_index] = 1
                x[b_index] = -1
                ansx.append(xi)
                ansy.append(yi)
            case [a, "is", "between", b, "and", c]:
                a_index = variables[a]
                b_index = variables[b]
                c_index = variables[c]
                x[a_index] = 2
                x[b_index] = -1
                x[c_index] = -1
                ansx.append(0)
                ansy.append(0)
            case _: 
                raise RuntimeError("no matching")
        xs.append(x)

    x = np.linalg.lstsq(xs, ansx, rcond=None)[0]
    y = np.linalg.lstsq(xs, ansy, rcond=None)[0]
    key = variables[target]
    return f"{round(x[key])},{round(y[key])}"