# @formatter:off
from os.path import isfile, join as path_join
from sys import path as sys_path
sys_path.insert(1, path_join(sys_path[0], '..'))
file_name = path_join('input', 'day07.txt')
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

instr = {}

for d in data:
	c = d[0]
	
	type = None
	dat = None
	other =None
	t3a = None
	t3b = None
	
	if "at" in d:
		type = 0
		coo = d[3].split(",")
		data = (int(coo[0]), int(coo[1]))
	elif "from" in d:
		type = 1
		dxy = d[2].split(",")
		
		data = (int(dxy[0]), int(dxy[1]), d[4])
		
		# reverse
		other = (data[2], (-data[0], -data[1], c))
	elif "between" in d:
		type = 2
		data = tuple(sorted([d[3], d[5]]))
		
		t3a = (d[5], (d[3], c))
		t3b = (d[3], (d[5], c))
	else:
		print("invalid type")
		assert False
	
	#if d[0] in instr:
	#	print("dupe key")
	if d[0] in instr:
		instr[d[0]].append((type, data))
	else:
		instr[d[0]] = [(type, data)]

	if other is not None:
		if other[0] in instr:
			instr[other[0]].append((type, other[1]))
		else:
			instr[other[0]] = [(type, other[1])]
			
	if t3a is not None:
		if t3a[0] in instr:
			instr[t3a[0]].append((3, t3a[1]))
		else:
			instr[t3a[0]] = [(3, t3a[1])]
			
	if t3b is not None:
		if t3b[0] in instr:
			instr[t3b[0]].append((3, t3b[1]))
		else:
			instr[t3b[0]] = [(3, t3b[1])]

to_res = set(instr.keys())


dc = {}
for c in instr.keys():
	#print("c",c)
	for i in instr[c]:
		if i not in dc:
			dc[i] = set()
			dc[i].add(c)
		else:
			dc[i].add(c)

#print(dc)
dupes = {}
for k, v in dc.items():
	if len(v) > 1:
		#print("dupe", k, v)
		for i1 in v:
			for i2 in v:
				if i1 == i2:
					continue
				if i1 in dupes:
					dupes[i1].add(i2)
				else:
					dupes[i1] = set()
					dupes[i1].add(i2)

#for k in dupes.keys():
#	print(k, dupes[k])
#print(dupes)
print("dupes", len(dupes))

print()
print("starting")

coords = {}

while len(to_res) > 0:
	#print(len(to_res))
	found = False
	for c in to_res:
		if c in dupes:
			for v in dupes[c]:
				if v in coords:
					coords[c] = coords[v]
					found = True
					to_res.remove(c)
					break
					
		if not found:
		
			for dat in instr[c]:
				#dat = instr[c]
				#print(c, dat)
				
				if dat[0] == 0:
					coords[c] = dat[1]
					#print("adding at value", c,coords[c])
					to_res.remove(c)
					found = True
					break
				elif dat[0] == 1:
					if dat[1][2] in coords:
						x, y = coords[dat[1][2]]
						nx = x + dat[1][0]
						ny = y + dat[1][1]
						coords[c] = (nx, ny)
						to_res.remove(c)
						found = True
						break
				elif dat[0] == 2:
					if dat[1][0] in coords and dat[1][1] in coords:
						#print(c, dat, coord[dat[1][0]])
						cx1, cy1 = coords[dat[1][0]]
						cx2, cy2 = coords[dat[1][1]]
						nx = (cx1 + cx2) / 2
						ny = (cy1 + cy2) / 2
						coords[c] = (nx, ny)
						to_res.remove(c)
						found = True
						break
				elif dat[0] == 3:
					if dat[1][0] in coords and dat[1][1] in coords:
						cx1, cy1 = coords[dat[1][0]]
						cx2, cy2 = coords[dat[1][1]]
						
						nx = cx2 + (cx2 - cx1)
						ny = cy2 + (cy2 - cy1)
						coords[c] = (nx, ny)
						to_res.remove(c)
						found = True
						break
		 
		if found:
			if c in dupes:
				#print(c, dupes[c])
				for v in dupes[c]:
					coords[v] = coords[c]
					if v in to_res:
						to_res.remove(v)
			break
	
	if not found:
		print("found no more")
		break


print(len(coords.keys()), len(to_res))
print()
#print(coords["WNBTKP"])

for v in sorted(coords.keys()):
	print(v, coords[v])

print()
print()
for v in sorted(to_res):
	print(v, instr[v])

print()
print()


import graphviz
graph = graphviz.Digraph()

for v in coords.keys():
	graph.node(v, style="filled", fillcolor="red", fontcolor="white")

for v in to_res:
	graph.node(v)
	
for v in to_res:
	for i in instr[v]:
		t = i[0]
		
		if t == 0:
			print("err")
		if t == 1:
			graph.edge(i[1][2], v, label="1")
		elif t == 2:
			graph.edge(i[1][0], v, label="2 (l)")
			graph.edge(i[1][1], v, label="2 (r)")
		elif t == 3:
			graph.edge(i[1][0], v, label="3 (l)")
			graph.edge(i[1][1], v, label="3 (r)")
			
#graph.render("day07_p2_3", format="pdf")

def part1():
	if "SHOVEL" in coords:
		x, y = coords["SHOVEL"]
		return str(x) + "," + str(y)
	pass

def part2():
	"""
	if "X" in coords:
		x, y = coords["X"]
		return str(x) + "," + str(y)
	pass
	"""
	
	import z3
	from z3 import Real, Solver, sat
	
	types = {}
	for c in instr.keys():
		tx = Real(c + "_x")
		ty = Real(c + "_y")
		types[c] = (tx, ty)
	
	s = Solver()
	
	for c in instr.keys():
		for i in instr[c]:
			ct = types[c]
			
			if i[0] == 0:
				s.add(ct[0] == i[1][0])
				s.add(ct[1] == i[1][1])
			elif i[0] == 1:
				dt = types[i[1][2]]
				s.add(ct[0] == dt[0] + i[1][0])
				s.add(ct[1] == dt[1] + i[1][1])
				
			elif i[0] == 2:
				dt1 = types[i[1][0]]
				dt2 = types[i[1][1]]
				
				s.add(ct[0] == (dt1[0] + dt2[0]) / 2.0)
				s.add(ct[1] == (dt1[1] + dt2[1]) / 2.0)
	
	#print(s)
	
	if s.check() == sat:
		#print("sat check = yes")
		m = s.model()
		shovel = types["SHOVEL"]
		x = types["X"]
		print(m[shovel[0]], m[shovel[1]])
		print(m[x[0]], m[x[1]])
		xx = m[x[0]]
		xy = m[x[1]]
		
		return str(xx) + "," + str(xy)
	else:
		print("failed sat check")
		return None
	
	
	return None


p1()
p2()
