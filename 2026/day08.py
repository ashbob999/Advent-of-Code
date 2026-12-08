# @formatter:off
from os.path import isfile, join as path_join
from sys import path as sys_path
sys_path.insert(1, path_join(sys_path[0], '..'))
file_name = path_join('input', 'day08.txt')
def to_list(mf=int, sep='\n'): return [mf(x) for x in open(file_name).read().split(sep) if x]
def to_gen(mf=int, sep='\n'): return (mf(x) for x in open(file_name).read().split(sep) if x)
def p1(*args): ans = part1(*args); print(ans); return ans
def p2(*args): ans = part2(*args); print(ans); return ans

if not isfile(file_name):
	from aoc import get_input_file
	get_input_file(session_path=['..', '.env'])
# @formatter:on

from utils import *

data = parsefile(file_name, [[" "], "\n"])

start_pass = data[0][-1]
start = int(data[1][-1])
length = int(data[2][-1])

print(start_pass, start, length)

def step(p, n):
	if len(p) < n+n-1:
		print("pass too short")
	
	return p + p[n-1:n-1+n][::-1]

def part1():
	p = start_pass
	n = 1
	while len(p) < start+length-1:
		p = step(p, n)
		n+= 1

	return p[start-1:start-1+length]


def get_inc_count(size, n, target):
	while size < target:
		size += n
		n += 1
	return n-1

def sumn(n):
	return (n * (n - 1)) // 2

def rewind(sc, n, i):
	if i < sc:
		return i
	
	ns = n-1
	ne = n-1+n
	
	sni = sc + sumn(n)
	off = i - sni
	new_off = n - 1 - off
	new_i = ns + new_off
	
	new_n = get_inc_count(sc, 1, new_i+1)
	
	return rewind(sc, new_n, new_i)


def part2():
	ext = 100000000000000
	#ext = 0
	
	sc = len(start_pass)
	
	# assume pass in in the same n
	start_n = get_inc_count(sc, 1, ext+start)

	np = []
	for pi in range(ext+start, ext+start+length):
		if ext == 0:
			start_n = get_inc_count(sc, 1, pi)
		ni = rewind(sc, start_n, pi-1)
		np.append(start_pass[ni])
		
	return "".join(np)


p1()
p2()
