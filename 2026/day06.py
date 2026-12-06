# @formatter:off
from os.path import isfile, join as path_join
from sys import path as sys_path
sys_path.insert(1, path_join(sys_path[0], '..'))
file_name = path_join('input', 'day06.txt')
def to_list(mf=int, sep='\n'): return [mf(x) for x in open(file_name).read().split(sep) if x]
def to_gen(mf=int, sep='\n'): return (mf(x) for x in open(file_name).read().split(sep) if x)
def p1(*args): ans = part1(*args); print(ans); return ans
def p2(*args): ans = part2(*args); print(ans); return ans

if not isfile(file_name):
	from aoc import get_input_file
	get_input_file(session_path=['..', '.env'])
# @formatter:on

from utils import *

data = parsefile(file_name, ["\n"])

conns = {}

for d in data:
	c1, rest = d.split("-")
	
	c1 = int(c1)
	
	if c1 not in conns:
		conns[c1] = set()
	
	for co in rest.split(","):
		co = int(co)
		if co not in conns:
			conns[co] = set()
			
		conns[c1].add(co)
		conns[co].add(c1)

corners = []

for val, adj in conns.items():
	if len(adj) == 2:
		corners.append(val)

size = len(conns)
w = int(size ** 0.5)
h = int(size ** 0.5)

grid = [[0 for x in range(w)] for y in range(h)]

grid[0][0] = corners[0]
placed = set()
placed.add(grid[0][0])

# top side
for x in range(0, w-1):
	c = grid[0][x]
	
	adj = conns[c]
	
	if len(adj) != 2:
		assert("not side")
	
	found=False
	
	for v in adj:
		vc = conns[v]
		if len(vc) == 3 and v not in placed:
			grid[0][x+1] = v
			placed.add(v)
			found=True
			break
	
	if not found:
		assert("not found")

#top right corner
for v in corners:
	if v in conns[grid[0][w-2]]:
		grid[0][w-1] = v
		placed.add(v)
		break

# left side
for y in range(0, h-1):
	c = grid[y][0]
	
	adj = conns[c]
	
	if len(adj) != 2:
		assert("not side")
	
	found=False
	
	for v in adj:
		vc = conns[v]
		if len(vc) == 3 and v not in placed:
			grid[y+1][0] = v
			placed.add(v)
			found=True
			break
	
	if not found:
		assert("not found")

# bottom left
for v in corners:
	if v in conns[grid[h-2][0]]:
		grid[h-1][0] = v
		placed.add(v)
		break

# right side
for y in range(0, h-1):
	c = grid[y][w-1]
	
	adj = conns[c]
	
	if len(adj) != 2:
		assert("not side")
	
	found=False
	
	for v in adj:
		vc = conns[v]
		if len(vc) == 3 and v not in placed:
			grid[y+1][w-1] = v
			placed.add(v)
			found=True
			break
	
	if not found:
		assert("not found")

# bottom right
for v in corners:
	if v in conns[grid[h-2][w-1]]:
		grid[h-1][w-1] = v
		placed.add(v)
		break

# bottom side
for x in range(0, w-1):
	c = grid[h-1][x]
	
	adj = conns[c]
	
	if len(adj) != 2:
		assert("not side")
	
	found=False
	
	for v in adj:
		vc = conns[v]
		if len(vc) == 3 and v not in placed:
			grid[h-1][x+1] = v
			placed.add(v)
			found=True
			break
	
	if not found:
		assert("not found")

# middle
for y in range(1, h-1):
	for x in range(0, w-2):
		curr = grid[y][x]
		adj = conns[curr]
		
		p =False
		for v in adj:
			vc = conns[v]
			
			if len(vc) != 4 or v in placed:
				continue
			
			fit = True
			
			for dx in range(-1, 2):
				for dy in range(-1, 2):
					if abs(dx) == abs(dy):
						continue
					
					n = grid[y+dy][x+dx+1]
					if n == 0:
						continue
					
					if n not in vc:
						fit = False
			
			if fit:
				grid[y][x+1] = v
				placed.add(v)
				p = True
				break
		
		if not p:
			print("no fit")
			assert False
			a = "a" + 1


def part1():
	return grid[h//2][w//2]


def flip(tile, dir):
	if dir == 0:
		return [tile[i] for i in range(len(tile) - 1, -1, -1)]
	elif dir == 1:
		return [t[::-1] for t in tile]


def transpose(tile):
	return [x for x in zip(*tile)]


def rotate(tile, dir):
	if dir == 0:
		return tile
	if dir == 90:
		tile = transpose(tile)
		return flip(tile, 1)
	
def find(g, n):
	for y in range(0, h):
		for x in range(0, w):
			if g[y][x] == n:
				return x, y
	return None

def part2():
	c1 = (47, 30)
	c2 = (29, 59)
	c3 = (56, 35)
	
	cd2 = (c2[0] - c1[0], c2[1] - c1[1])
	cd3 = (c3[0] - c2[0], c3[1] - c2[1])
	
	# create all orientations
	images = []
	for i in range(4):
		tmp_img = grid

		for j in range(i):
			tmp_img = rotate(tmp_img, 90)
		images.append(tmp_img)
		images.append(flip(tmp_img, 0))
		images.append(flip(tmp_img, 1))

	for img in images:
		p1 = find(img, 1)
		p2 = find(img, 2)
		p3 = find(img, 3)
		
		pd2 = (p2[0] - p1[0], p2[1] - p1[1])
		pd3 = (p3[0] - p2[0], p3[1] - p2[1])
		
		if cd2 == pd2 and cd3 == pd3:
			coord = find(img, 2026)
			
			dx = coord[0] - p1[0]
			dy = coord[1] - p1[1]
			
			cx = c1[0] + dx
			cy = c1[1] + dy
			
			return str(cx) + "," + str(cy)

p1()
p2()
