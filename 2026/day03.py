# @formatter:off
from os.path import isfile, join as path_join
from sys import path as sys_path
sys_path.insert(1, path_join(sys_path[0], '..'))
file_name = path_join('input', 'day03.txt')
def to_list(mf=int, sep='\n'): return [mf(x) for x in open(file_name).read().split(sep) if x]
def to_gen(mf=int, sep='\n'): return (mf(x) for x in open(file_name).read().split(sep) if x)
def p1(*args): ans = part1(*args); print(ans); return ans
def p2(*args): ans = part2(*args); print(ans); return ans

if not isfile(file_name):
	from aoc import get_input_file
	get_input_file(session_path=['..', '.env'])
# @formatter:on

from utils import *

data = parsefile(file_name, [["\n"], "\n\n"])


def squares(g):
	gw = len(g[0])
	gh = len(g)
	
	count = 0
	
	for s in range(2, min(gw, gh)+1):
		for sx in range(0, gw - s + 1):
			for sy in range(0, gh - s + 1):
				tl = (sx, sy)
				tr = (sx+s-1, sy)
				bl = (sx, sy+s-1)
				br = (sx+s-1, sy+s-1)
				
				if g[tl[1]][tl[0]] == "#" and g[tr[1]][tr[0]] == "#" and g[bl[1]][bl[0]] == "#" and g[br[1]][br[0]] == "#":
					count += 1
					
	return count

def part1():
	c = 0
	for g in data:
		c += squares(g)
	return c


def squares_rot(g):
	gw = len(g[0])
	gh = len(g)
	
	count = 0
	
	for s in range(2, min(gw, gh)+1):
		seen = set()
		
		for sx in range(0, gw - s + 1):
			for sy in range(0, gh - s + 1):
				
				for x in range(sx, sx+s):
					if g[sy][x] != "#":
						continue
					
					max_dist = s-1
					
					t1 = (x, sy)
					
					dx = x-sx
					dy = s - dx-1
					
					t2 = (t1[0]+dx, t1[1]+dy)
					t3 = (t2[0]-dy, t2[1]+dx)
					t4 = (t3[0]-dx, t3[1]-dy)
					
					t2 = (t1[0]-dx, t1[1]+dy)
					t3 = (t2[0]+dy, t2[1]+dx)
					t4 = (t3[0]+dx, t3[1]-dy)
					
					if t2[0] >= gw or t2[1] >= gh:
						continue
					if t2[0] < 0 or t2[1] <0:
						continue
					if t3[0] >= gw or t3[1] >= gh:
						continue
					if t3[0] < 0 or t3[1] < 0:
						continue
					if t4[0] >= gw or t4[1] >= gh:
						continue
					if t4[0] < 0 or t4[1] < 0:
						continue
					
					if g[t1[1]][t1[0]] == "#" and g[t2[1]][t2[0]] == "#" and g[t3[1]][t3[0]] == "#" and g[t4[1]][t4[0]] == "#":
						ss = tuple(sorted([t1, t2, t3, t4]))
						if ss in seen:
							pass
						else:
							count += 1
						seen.add(ss)
					
	return count

def part2():
	c = 0
	for g in data:
		c += squares_rot(g)
	return c


p1()
p2()
