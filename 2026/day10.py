# @formatter:off
from os.path import isfile, join as path_join
from sys import path as sys_path
sys_path.insert(1, path_join(sys_path[0], '..'))
file_name = path_join('input', 'day10.txt')
def to_list(mf=int, sep='\n'): return [mf(x) for x in open(file_name).read().split(sep) if x]
def to_gen(mf=int, sep='\n'): return (mf(x) for x in open(file_name).read().split(sep) if x)
def p1(*args): ans = part1(*args); print(ans); return ans
def p2(*args): ans = part2(*args); print(ans); return ans

if not isfile(file_name):
	from aoc import get_input_file
	get_input_file(session_path=['..', '.env'])
# @formatter:on

from utils import *

from heapq import heappush, heappop

data = parsefile(file_name, [[[""], "\n"], "\n\n"])


mem = {}
def bfs(grid, start):
	
	w = len(grid[0])
	h = len(grid)
	
	if (start, w, h) in mem:
		return mem[(start, w, h)]
	
	if grid[start[1]][start[0]] == "S":
		mem[(start, w, h)] = (0, start)
		return 0, start
	
	seen = set()
	seen.add(start)
	
	dist = {}
	dist[start] = 0
	
	to_check = []
	to_check.append(start)
	
	while len(to_check) > 0:
		curr = to_check.pop(0)
		x, y = curr
		cd = dist[curr]
	
		for dx in range(-1, 2):
			for dy in range(-1, 2):
				if abs(dx) == abs(dy):
					continue
				
				nx = x + dx
				ny = y + dy
				
				if nx >= 0 and nx < w and ny >= 0 and ny < h:
					if grid[ny][nx] == "#":
						continue
					
					if grid[ny][nx] == "S":
						mem[(start, w, h)] = (cd + 1, (nx, ny))
						return cd + 1, (nx, ny)
					
					if (nx, ny) not in seen or dist[(nx, ny)] > cd + 1:
						to_check.append((nx, ny))
						seen.add((nx, ny))
						dist[(nx, ny)] = cd + 1
	
	mem[(start, w, h)] = (None, None)
	return None, None

def find_starts(grid):
	starts = []
	
	for y in range(len(grid)):
		for x in range(len(grid[0])):
			if grid[y][x] == "@":
				starts.append((x, y))
	
	return starts

def part1():
	r = 1
	for grid in data:
		s = 0
		for start in find_starts(grid):
			res = bfs(grid, start)
			if res[0] is None:
				print("error")
			else:
				s += res[0]
		
		r *= s
	
	return r


def get_priority(grid, vals):
	s = 0
	
	for v in vals:
		res = bfs(grid, v)
		if res[0] is None:
			print("priority error", v)
		else:
			s = max(s, res[0])
	
	return s


def at_end(grid, vals):
	for v in vals:
		x, y = v
		if grid[y][x] != "S":
			return False
	return True


def move(grid, curr, dx, dy):
	x, y = curr
	if grid[y+dy][x+dx] == "#":
		return curr
	else:
		return x+dx, y+dy


def astar(grid, starts):
	
	seen = set()
	dist = {}
	
	to_check = []

	start = tuple(starts)
	
	heappush(to_check, (0, start))
	dist[start] = 0

	while len(to_check) > 0:
		cost, curr = heappop(to_check)
		cd = dist[curr]

		seen.add(curr)
		
		for dx in range(-1, 2):
			for dy in range(-1, 2):
				if abs(dx) == abs(dy):
					continue
				
				next = tuple([move(grid, c, dx, dy) for c in curr])
				
				if next == curr:
					continue
				
				p = get_priority(grid, next)
				
				if at_end(grid, next):
					return cd + 1
				
				if next not in seen or dist[next] > cd+1:
					dist[next] = cd+1
					heappush(to_check, ((p)+(cd), next))
					seen.add(next)
					


	return None


def part2():
	r = 1
	for grid in data:
		s = 0
		
		starts = find_starts(grid)
		
		res2 = astar(grid, starts)
		if res2 is None:
			print("error")
		else:
			r *= res2
	
	return r


p1()
p2()
 