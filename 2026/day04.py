# @formatter:off
from os.path import isfile, join as path_join
from sys import path as sys_path
sys_path.insert(1, path_join(sys_path[0], '..'))
file_name = path_join('input', 'day04.txt')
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


def check(code, segment):
	segment = list(segment)
	sl = len(segment)

	for i in range(0, len(code), sl):
		
		ss = code[i:i+sl]
		
		ml = min(len(code) - i, len(ss))

		for j in range(0, ml):
			if ss[j] == "?":
				continue
			
			if segment[j] == "?":
				segment[j] = ss[j]
			
			if ss[j] != segment[j]:
				return False
	
	return True

def complete(code):
	for i in range(1,len(code)+1):
		segment = code[:i]
		if check(code, segment):
			return i
	return None
	

def part1():
	c = 0
	for code in data:
		v = complete(code)
		c += v
	return c


def part2():
	return complete("".join(data))


p1()
p2()
