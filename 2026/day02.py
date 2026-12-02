# @formatter:off
from os.path import isfile, join as path_join
from sys import path as sys_path
sys_path.insert(1, path_join(sys_path[0], '..'))
file_name = path_join('input', 'day02.txt')
def to_list(mf=int, sep='\n'): return [mf(x) for x in open(file_name).read().split(sep) if x]
def to_gen(mf=int, sep='\n'): return (mf(x) for x in open(file_name).read().split(sep) if x)
def p1(*args): ans = part1(*args); print(ans); return ans
def p2(*args): ans = part2(*args); print(ans); return ans

if not isfile(file_name):
	from aoc import get_input_file
	get_input_file(session_path=['..', '.env'])
# @formatter:on

from utils import *

data = parsefile(file_name, "")

# roygbv
index = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}

def part1():
	dist = 0
	ci = 0
	
	for c in data:
		i = index[c]
		
		ni = ci % 6
		
		if i > ni:
			dist += i - ni
		else:
			dist += 6-ni + i
		
		ci = i
		
	return dist


def part2():
	rc = data.count("r")
	oc = data.count("o")
	yc = data.count("y")
	gc = data.count("g")
	bc = data.count("b")
	vc = data.count("v")
	
	data2 = "r" * rc + "v" * vc + bc * "b" + gc * "g" + yc * "y" + oc * "o"
	
	dist = 0
	ci = 0
	
	for c in data2:
		i = index[c]
		
		ni = ci % 6
		
		if i > ni:
			dist += i - ni
		else:
			dist += 6-ni + i
		
		ci = i
		
	return dist


p1()
p2()
