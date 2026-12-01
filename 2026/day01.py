# @formatter:off
from os.path import isfile, join as path_join
from sys import path as sys_path
sys_path.insert(1, path_join(sys_path[0], '..'))
file_name = path_join('input', 'day01.txt')
def to_list(mf=int, sep='\n'): return [mf(x) for x in open(file_name).read().split(sep) if x]
def to_gen(mf=int, sep='\n'): return (mf(x) for x in open(file_name).read().split(sep) if x)
def p1(*args): ans = part1(*args); print(ans); return ans
def p2(*args): ans = part2(*args); print(ans); return ans

if not isfile(file_name):
	from aoc import get_input_file
	get_input_file(session_path=['..', '.env'])
# @formatter:on

from utils import *

data = parsefile(file_name, [int])

d = {}

for v in data:
	if v in d:
		d[v] += 1
	else:
		d[v] = 1

vals = [(k, v) for k, v in d.items()]
vals = sorted(vals, key=lambda x: x[1], reverse=True)

def part1():
	return vals[0][0] * vals[1][0] * vals[2][0]


def part2():
	return vals[-1][0] * vals[-2][0] * vals[-3][0]


p1()
p2()

