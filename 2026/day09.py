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

raw = """F-7
|#|
L-J"""
raw = """...#..
......
F...F.
L..7..
......
...#.."""
raw = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""
#data = parse(raw, [[""], "\n"])

import sys
sys.setrecursionlimit(150 * 150)

w = len(data[0])
h = len(data)
print(w, h)
#quit()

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

"""
w = 4
h = 3
grid = [["F", "7", "F", "7"], [".", ".", ".", "."], [".", ".", ".", "."]]
"""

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
	#print(x, y, ch, nch)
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
			
			"""
			if nch[i] == True and nch[i] != k[i]:
				match = False
				break
			
			if k[i] == False:
				continue
			elif k[i] == True and k[i] != ch[i]:
				match = False
				break
			"""
		
		if match:
			vals.append(v)
	
	#print(x, y, vals)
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
	#print("to check")
	#for r in g:
	#	print("".join(r))
	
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
	
	#start = (0, 0)
	to_check = [start]
	
	while len(to_check) > 0:
		curr = to_check.pop(0)
		seen.add(curr)
		cx, cy = curr
		
		#print("curr", cx, cy, g[cy][cx])
		
		if g[cy][cx] not in adj:
			return False
		
		for ad in adj[g[cy][cx]]:
			nx = cx + ad[0]
			ny = cy + ad[1]
			
			if nx >= 0 and nx < w and ny >= 0 and ny < h:
				if (nx, ny) not in seen:
					#print("next", nx, ny, g[ny][nx])
					to_check.append((nx, ny))
					seen.add((nx, ny))
	
	print(ts, len(seen))
	print()
	return len(seen) == ts

def rec(g):
	for y in range(w):
		for x in range(h):
			if g[y][x] == ".":
				poss = possible(g, x, y)
				if len(poss) == 0:
					return None
				
				for p in poss:
					#print(x ,y, p)
					ng = [r[:] for r in g]
					ng[y][x] = p
					res = rec(ng)
					#print(x ,y, p, res != None)
					if res is not None:
						return res
				
				# all possible fail
				return None
					
	
	# g is full
	
	if check_loop(g):
		return g
	else:
		return None
	#return g


def bfs(g, x, y):
	start = (x, y)
	
	seen = set()
	seen.add(start)
	
	to_check = []
	to_check.append(start)
	
	while len(to_check):
		curr = to_check.pop(0)
		seen.add(curr)
		
		cx, cy = curr
		
		for dx in range(-1, 2):
			for dy in range(-1, 2):
				if dx == dy:
					continue
				
				nx = cx + dx
				ny = cy + dy
				
				if nx >= 0 and nx < w and ny >= 0 and ny < h:
					if g[ny][nx] == ".":
						if (nx, ny) not in seen:
							to_check.append((nx, ny))
							seen.add((nx, ny))
	
	return seen


def get_loop(g, x, y):
	seen = set()
	
	start = (x, y)
	to_check = [start]
	
	while len(to_check) > 0:
		curr = to_check.pop(0)
		seen.add(curr)
		cx, cy = curr
		
		for ad in adj[g[cy][cx]]:
			nx = cx + ad[0]
			ny = cy + ad[1]
			
			if nx >= 0 and nx < w and ny >= 0 and ny < h:
				if g[ny][nx] == ".":
					continue
				
				if (nx, ny) not in seen:
					to_check.append((nx, ny))
					seen.add((nx, ny))
	
	return seen

def get_loop2(gd, xy):
	seen = set()
	
	start = xy
	to_check = [start]
	
	while len(to_check) > 0:
		curr = to_check.pop(0)
		seen.add(curr)
		cx, cy = curr
		
		for ad in adj[gd[curr]]:
			nx = cx + ad[0]
			ny = cy + ad[1]
			if nx >= 0 and nx < w and ny >= 0 and ny < h:
				if (nx, ny) not in gd:
					continue
				
				if (nx, ny) not in seen:
					to_check.append((nx, ny))
					seen.add((nx, ny))
	
	return seen

def tmp_fill(g, current):
	g = [r[:] for r in g]
	for k, v in current.items():
		x, y = k
		g[y][x] = v
	
	for r in g:
		print("".join(r))

def perms(g, current, left, found):
	#print()
	#print(current)
	#print(left)
	
	#tmp_fill(g, current)
	
	#print()
	if len(left) == 0:
		#print("found", current)
		found.append(current)
		return
	
	perm_list = []
	
	xy = left.pop(0)
	x, y = xy
	
	if g[y][x] == ".":
		poss = possible(g, x, y)
		#print(x, y, poss)
		if len(poss) == 0:
			return
		
		for p in poss:
			#print(x ,y, p)
			#print(current, left)
			ng = [r[:] for r in g]
			ng[y][x] = p
			nc = current.copy()
			nc[(x, y)] = p
			nl = left.copy()
			#nl.remove((x, y))
			
			res = perms(ng, nc, nl, found)
			#print("res", res)
			#print(x ,y, p, res != None)
			#perm_list += res
	
	return
	return perm_list

def valid(loops, p):
	ext = []
	for k, v in p.items():
		x, y = k
		for ad in adj[v]:
			dx, dy = ad
			nx = dx + x
			ny = dy + y
			
			if (nx, ny) not in p:
				ext.append((k, (nx, ny)))
	
	#print("ext",p, ext)
	p_loops = []
	
	comb_loops = set()
	
	for k, v in p.items():
		x, y = k
		if (x, y) in comb_loops:
			continue
			
		loop = get_loop2(p, k)
		#print(loop)
		p_loops.append(loop)
		comb_loops |= loop
	
	#print("p loop",p_loops)
	
	
	for v in ext:
		i, e = v
		
		el = None
		for loop in loops:
			if e in loop:
				el = loop
				break
		
		if el is None:
			print("found no e loop")
			return False
		
		il = None
		for loop in p_loops:
			if i in loop:
				il = loop
				break
		
		if il is None:
			print("found no i loop")
			return False
		
		c = 0
		for v2 in ext:
			if v2 == v:
				continue
			i2, e2 = v2
			
			if i2 in il and e2 in el:
				#print("found closed loop")
				return False

	return True

def purge(loops, perms_):
	res = []
	for p in perms_:
		if valid(loops, p):
			res.append(p)
			
	return res


def is_loop(g, x, y):
	#print("to check")
	#for r in g:
	#	print("".join(r))
	
	#ts = sum(w - r.count("#") for r in g)
	
	seen = set()
	
	start = (x, y)
	to_check = [start]
	
	while len(to_check) > 0:
		curr = to_check.pop(0)
		seen.add(curr)
		cx, cy = curr
		
		#print("curr", cx, cy, g[cy][cx])
		
		if g[cy][cx] not in adj:
			#print("is loop has invchatr")
			return False, seen
		
		for ad in adj[g[cy][cx]]:
			nx = cx + ad[0]
			ny = cy + ad[1]
			
			if nx >= 0 and nx < w and ny >= 0 and ny < h:
				if (nx, ny) not in seen:
					#print("next", nx, ny, g[ny][nx])
					to_check.append((nx, ny))
					seen.add((nx, ny))
	
	return True, seen
	print(ts, len(seen))
	print()
	return len(seen) == ts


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


def rec2(g, left):
	if len(left) == 0:
		if check_loop(g):
			return g
		else:
			return None


	curr = left.pop(0)
	
	for c in curr:
		ng = [r[:] for r in g]
		
		for k, v in c.items():
			x, y = k
			ng[y][x] = v
		
		if len(left) > 0:
			if has_loop(g, c.keys()):
				print("has short loops")
				continue
		
		nl = left.copy()
		
		res = rec2(ng, nl)
		if res is not None:
			return res
					
	return None


def part2():
	for r in grid:
		print("".join(r))
	print()
	print()

	#quit()
	
	
	with open("day09_grid.txt", "w") as file:
		for r in grid:
			file.write("".join(r))
			file.write("\n")
	

	
	groups = []
	comb_groups = set()
	
	print("groups")
	for y in range(h):
		for x in range(w):
			if (x, y) in comb_groups:
				continue
			
			if grid[y][x] != ".":
				continue
			
			group = bfs(grid, x, y)
			groups.append(group)
			comb_groups |= group
	
	#print(groups)
	print(len(groups))
	
	loops = []
	comb_loops = set()
	
	print("loops")
	for y in range(h):
		for x in range(w):
			if (x, y) in comb_loops:
				continue
			
			if grid[y][x] == "#":
				continue
			if grid[y][x] == ".":
				continue
			
			loop = get_loop(grid, x, y)
			#print(loop)
			loops.append(loop)
			comb_loops |= loop
	
	#print(loops)
	print(len(loops))
	
	
	"""
	gg = None
	for g in groups:
		if (34, 62) in g:
			gg = g
			break
	
	if gg is not None:
		
		print(gg, sorted(list(gg)))
		found = []
		perms(grid, {}, sorted(list(gg)), found)
		print(len(found),found)
		pass
	
	
	
	quit()
	
	"""
	
	
	
	print()
	
	ms1 = [0, 1, 0]
	ms2 = [0, 1, 0]
	mm= 1
	
	perm_groups = []
	for group in groups:
		#print(group)
		found = []
		perms(grid, {}, sorted(list(group)), found)
		#print(len(found),found)
		#perm_groups.append(found)
		ms1[0] += len(found)
		ms1[1] *= len(found)
		ms1[2] = max(ms1[2], len(found))
		#print()
		
		pruned = purge(loops, found)
		ms2[0] += len(pruned)
		ms2[1] *= len(pruned)
		ms2[2] = max(ms2[2], len(pruned))
		perm_groups.append(pruned)
		
	print()
	print("ms2", *ms1)
	print("ms2", *ms2)
	print(len(perm_groups))
	
	#fullg = grid # temp
	
	fullg = rec2(grid, perm_groups)
	if fullg is None:
		return None
	
	c = 0
	
	for y in range(h):
		for x in range(w):
			c += count(fullg, x, y)
	
	return c



def rec3(g):
	#print()
	#for r in g:
	#	print("".join(r))
	#if 
	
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
	#print("\n"*3)
	#print("xy", x, y)
	for p in possible(g, x, y):
		ng = [r[:] for r in g]
		ng[y][x] = p
		
		#print()
		#print("pos", p)
		#for r in ng:
		#		print("".join(r))
		
		added = set()
		
		while True:
			put, add = fill(ng)
			added |= add
			if not put:
				break
		
		#print()
		#for r in ng:
		#	print("".join(r))
		
		isloop, seen = has_loop(ng, added)
		if isloop and len(seen) != w*h-bc:
			print("early skip")
			continue
		
		res = rec3(ng)
		if res is not None:
			return res
		
	
	return None


def part3():
	fullg = rec3(grid)
	
	if fullg is None:
		return None
	
	c = 0
	
	for y in range(h):
		for x in range(w):
			c += count(fullg, x, y)
	
	return c


p1()
#p2()

print(part3())
