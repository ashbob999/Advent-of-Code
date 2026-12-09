# @formatter:off
from os.path import isfile, join as path_join
from sys import path as sys_path
sys_path.insert(1, path_join(sys_path[0], '..'))
file_name = path_join('input', 'day09.txt')
def to_list(mf=int, sep='\n'): return [mf(x) for x in open(file_name).read().split(sep) if x]
def to_gen(mf=int, sep='\n'): return (mf(x) for x in open(file_name).read().split(sep) if x)
def p1(*args): ans = part1(*args); print(ans); return ans
def p2(*args): ans = part2(*args); print(ans); return ans

if not isfile(file_name):
	from aoc import get_input_file
	get_input_file(session_path=['..', '.env'])
# @formatter:on

from utils import *

data = parsefile(file_name, [[""], "\n"])

w = len(data[0])
h = len(data)

bc = 0
for r in data:
	bc += r.count("#")

counts = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
poses = {
	(False, False, True, True): "|",
	(True, True, False, False): "-",
	(False, True, False, True): "F",
	(True, False, False, True): "7",
	(False, True, True, False): "L",
	(True, False, True, False): "J",
}


def fill(g):
	added = set()
	put = False
	for y in range(h):
		for x in range(w):
			if g[y][x] != ".":
				continue
			
			left = False
			le = True
			right = False
			re = True
			top = False
			te = True
			bottom = False
			be = True
			
			# left
			if x > 0 and g[y][x-1] in [".", "-", "F", "L"]:
				left = True
				le = g[y][x-1] == "."
			
			# right
			if x < w-1 and g[y][x+1] in [".", "-", "7", "J"]:
				right = True
				re = g[y][x+1] == "."
			
			# top
			if y > 0 and g[y-1][x] in [".", "|", "F", "7"]:
				top = True
				te = g[y-1][x] == "."
			
			# bottom
			if y < h-1 and g[y+1][x] in [".", "|", "L", "J"]:
				bottom = True
				be = g[y+1][x] == "."
			
			
			ch = (left, right, top, bottom)
			
			if ch in poses:
				g[y][x] = poses[ch]
				added.add((x, y))
				put = True
			else:
				nch = (
					left and not le,
					right and not re,
					top and not te,
					bottom and not be,
				)
				
				if nch in poses:
					g[y][x] = poses[nch]
					added.add((x, y))
					put = True
			
			
	return put, added

def count(g, x ,y):
	if g[y][x] != "#" and g[y][x] != ".":
		return counts[g[y][x]] * (1 + x*1000 + y)
	return 0


grid = [row[:] for row in data]
minc = 0


def part1():
	global minc
	
	while True:
		if not fill(grid)[0]:
			break
	
	c = 0
	
	for y in range(h):
		for x in range(w):
			c += count(grid, x, y)
	
	minc = c
	return c


def possible(g, x, y):
	if g[y][x] != ".":
		return []
	
	left = False
	le = True
	right = False
	re = True
	top = False
	te = True
	bottom = False
	be = True
	
	# left
	if x > 0 and g[y][x-1] in [".", "-", "F", "L"]:
		left = True
		le = g[y][x-1] == "."
	
	# right
	if x < w-1 and g[y][x+1] in [".", "-", "7", "J"]:
		right = True
		re = g[y][x+1] == "."
	
	# top
	if y > 0 and g[y-1][x] in [".", "|", "F", "7"]:
		top = True
		te = g[y-1][x] == "."
	
	# bottom
	if y < h-1 and g[y+1][x] in [".", "|", "L", "J"]:
		bottom = True
		be = g[y+1][x] == "."
	
	ch = (left, right, top, bottom)
	
	nch = (
		left and not le,
		right and not re,
		top and not te,
		bottom and not be,
	)
	
	if nch.count(True) > 2:
		return []
		
	vals = []
	
	for k, v in poses.items():
		match = True
		for i in range(4):
			if nch[i]:
				if not k[i]:
					match = False
					break
				else:
					continue
			
			if not k[i]:
				continue
			
			if not ch[i]:
				match = False
				break
		
		if match:
			vals.append(v)
	
	return vals
		
	
	return []


adj = {
	"-": [(-1, 0), (1, 0)],
	"|": [(0, -1), (0, 1)],
	"J": [(-1, 0), (0, -1)],
	"7": [(-1, 0), (0, 1)],
	"F": [(1, 0), (0, 1)],
	"L": [(1, 0), (0, -1)],
}


def check_loop(g):
	ts = sum(w - r.count("#") for r in g)
	
	seen = set()
	
	start = None
	for y in range(h):
		for x in range(w):
			if g[y][x] != "#":
				start = (x, y)
				break
		if start is not None:
			break
	
	to_check = [start]
	
	while len(to_check) > 0:
		curr = to_check.pop(0)
		seen.add(curr)
		cx, cy = curr
		
		if g[cy][cx] not in adj:
			return False
		
		for ad in adj[g[cy][cx]]:
			nx = cx + ad[0]
			ny = cy + ad[1]
			
			if nx >= 0 and nx < w and ny >= 0 and ny < h:
				if (nx, ny) not in seen:
					to_check.append((nx, ny))
					seen.add((nx, ny))
	

	return len(seen) == ts


def is_loop(g, x, y):
	seen = set()
	
	start = (x, y)
	to_check = [start]
	
	while len(to_check) > 0:
		curr = to_check.pop(0)
		seen.add(curr)
		cx, cy = curr
		
		if g[cy][cx] not in adj:
			return False, seen
		
		for ad in adj[g[cy][cx]]:
			nx = cx + ad[0]
			ny = cy + ad[1]
			
			if nx >= 0 and nx < w and ny >= 0 and ny < h:
				if (nx, ny) not in seen:
					to_check.append((nx, ny))
					seen.add((nx, ny))
	
	return True, seen


def has_loop(g, p_to_check):
	seen = set()
	
	for v in p_to_check:
		if v in seen:
			continue
		
		isloop, see = is_loop(g, v[0], v[1])
		if isloop:
			return True, see
		seen |= see
	
	return False, None


def rec(g):
	curr = None
	
	for y in range(h):
		for x in range(w):
			if g[y][x] == ".":
				curr = (x, y)
				break
		
		if curr is not None:
			break
	
	if curr is None:
		if check_loop(g):
			return g
		else:
			return None
	
	x, y = curr
	
	for p in possible(g, x, y):
		ng = [r[:] for r in g]
		ng[y][x] = p
		
		added = set()
		
		while True:
			put, add = fill(ng)
			added |= add
			if not put:
				break
		
		isloop, seen = has_loop(ng, added)
		if isloop and len(seen) != w*h-bc:
			continue
		
		res = rec(ng)
		if res is not None:
			return res
		
	
	return None


def part2():
	fullg = rec(grid)
	
	if fullg is None:
		return None
	
	c = 0
	
	for y in range(h):
		for x in range(w):
			c += count(fullg, x, y)
	
	return c


p1()
p2()
