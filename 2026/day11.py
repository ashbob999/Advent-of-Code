# @formatter:off
from os.path import isfile, join as path_join
from sys import path as sys_path
sys_path.insert(1, path_join(sys_path[0], '..'))
file_name = path_join('input', 'day11.txt')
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

instrs = []

for d in data:
	type = None
	adj = None
	val = None
	cond = None
	
	if d[2] == "acc":
		type = 0
		adj = 0 if d[3] == "+" else 1
		val = int(d[4])
	else:
		type = 1
		adj = 0 if d[3] == "+" else 1
		val = int(d[2])
	
	if len(d) > 5:
		cond = (0 if d[7] == "<" else 1, int(d[8]))
	
	instrs.append((type, adj, val, cond))


def match_cond(acc, inst):
	if inst[3] is not None:
		if inst[3][0] == 0:
			if acc < inst[3][1]:
				return True
			else:
				return False
		else:
			if acc > inst[3][1]:
				return True
			else:
				return False
	return True


def apply(acc, inst):
	if not match_cond(acc, inst):
		return acc
	
	if inst[0] == 0:
		if inst[1] == 0:
			return acc + inst[2]
		else:
			return acc - inst[2]
	else:
		if inst[1] == 0:
			return inst[2] + acc
		else:
			return inst[2] - acc
	
	print("faioed")
	quit()


def part1():
	#acc = 2026
	
	acc = 2026
	
	for i in instrs:
		acc = apply(acc, i)
	
	return acc


def rev_apply_single(acc, inst):
	#print("rev a single", acc, inst)
	if inst[3] is not None:
		pass#print("dont call with cond")
		#quit()
	
	if inst[0] == 0:
		if inst[1] == 0:
			# b = a + x
			# a = b - x
			return acc - inst[2]
		else:
			# b = a - x
			# a = b + x
			return acc + inst[2]
	else:
		if inst[1] == 0:
			# b = x + a
			# a = b - x
			return acc - inst[2]
		else:
			# b = x - a
			# b + a = x
			# a = x - b
			return inst[2] - acc
	
	print("error")
	quit()


def rev_apply_range(rng, inst):
	if inst[3] is None:
		print("dont call without cond")
		quit()
	
	cond_rng = None
	
	if inst[3][0] == 0:
		cond_rng = (max(inst[3][1], rng[0]), rng[1])
	else:
		cond_rng = (rng[0], min(inst[3][1], rng[1]))
	
	if cond_rng is None:
		print("error")
		quit()
	
	rv1 = rev_apply_single(rng[0], inst)
	rv2 = rev_apply_single(rng[1], inst)
	
	rev2 = None	
	
	if rv1 > rv2:
		rv1, rv2 = rv2, rv1
	
	if inst[3][0] == 0:
		rev2 = (rv1, min(inst[3][1] - 1, rv2))
	else:
		rev2 = (max(inst[3][1] + 1, rv1), rv2)
	
	
	if rev2 is None:
		print("error")
		quit()
	
	res = []
	
	if cond_rng[0] <= cond_rng[1]:
		res.append(cond_rng)
	
	if rev2[0] <= rev2[1]:
		res.append(rev2)
	
	return res


def simplify_ranges(ranges):
	res = []
	
	for r in sorted(ranges):
		if len(res) == 0:
			res.append(list(r))
		else:
			if r[0] - res[-1][1] <= 1:
				res[-1][1] = r[1]
			else:
				res.append(list(r))
	
	return res

def get_prev_ranges(ranges, inst):
	if inst[3] is None:
		rngs = []
		for v in ranges:
			v1 = rev_apply_single(v[0], inst)
			v2 = rev_apply_single(v[1], inst)
			if v1 < v2:
				rngs.append((v1, v2))
			else:
				rngs.append((v2, v1))
		
		return rngs
	
	rngs = []
	for rng in ranges:
		rngs += rev_apply_range(rng, inst)
	
	return simplify_ranges(rngs)


def part2():
	ranges = [(2026, 2026)]
	
	i = len(instrs)
	for d in instrs[::-1]:
		ranges = get_prev_ranges(ranges, d)
		i -= 1
	
	return sum(v[1] - v[0] + 1 for v in ranges)

p1()
p2()
