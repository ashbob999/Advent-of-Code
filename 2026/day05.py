# @formatter:off
from os.path import isfile, join as path_join
from sys import path as sys_path
sys_path.insert(1, path_join(sys_path[0], '..'))
file_name = path_join('input', 'day05.txt')
def to_list(mf=int, sep='\n'): return [mf(x) for x in open(file_name).read().split(sep) if x]
def to_gen(mf=int, sep='\n'): return (mf(x) for x in open(file_name).read().split(sep) if x)
def p1(*args): ans = part1(*args); print(ans); return ans
def p2(*args): ans = part2(*args); print(ans); return ans

if not isfile(file_name):
	from aoc import get_input_file
	get_input_file(session_path=['..', '.env'])
# @formatter:on

from utils import *

data = parsefile(file_name, " ")

data = [d[1:-1] for d in data]

size = len(data)

def apply(curr, button):
	bl = len(button)
	
	if bl == 1:
		curr *= 10
		curr += int(button)
		return curr
	
	if button[0] == "*":
		curr *= int(button[1:])
		return curr
	
	if button[0] == "/":
		curr //= int(button[1:])
		return curr
	
	if bl > 1 and button[1] == "-":
		curr = int(str(curr).replace(button[0], button[3]))
		return curr
	
	if button[0] == "o":
		curr = int(oct(curr)[2:])
		return curr
	
	if button[0] == "b":
		curr //= 10
		return curr

def part1():
	vals = set()
	
	for i in range(size):
		for j in range(size):
			for k in range(size):
				v1 = data[i]
				v2 = data[j]
				v3 = data[k]
				
				val = 0
				val = apply(val, v1)
				vals.add(val)
				
				val = apply(val, v2)
				vals.add(val)
				
				val = apply(val, v3)
				vals.add(val)
	
	return sum(vals)


def bfs(start):
	
	seen = set()
	to_check = [start]
	
	seen.add(start)
	
	while len(to_check) > 0:
		curr = to_check.pop(0)
	
		for d in data:
			n = apply(curr, d)
			
			if n > 9999:
				continue
			
			if n in seen:
				continue
			
			if n in seen:
				continue
			
			to_check.append(n)
			seen.add(n)
	
	return seen

def part2():
	s = bfs(0)
	return sum(s)

p1()
p2()
