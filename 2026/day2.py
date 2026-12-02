import sys
import numpy as npy

with open(sys.argv[1], 'r') as file:
    prog = file.readline()

#prog = 'vbgyor'

wp = npy.array(['r','o','y','g','b','v'])

d = 0

prog = 'r' + prog
prog.strip(' ')
print(prog)

for i in range(1,len(prog)):
    if prog[i] not in wp:
        continue
    print(prog[i],npy.where(wp==prog[i]))
    dist = npy.where(wp==prog[i])[0][0]-npy.where(wp==prog[i-1])[0][0]
    if dist <= 0: dist += 6
    #print(dist)
    d += dist

print(d)

# part 2

#prog = 'roygbvroygbvroygbv'
#prog = 'r' + prog


opt = npy.append(wp[0],wp[1:][::-1])

counts = [prog.count(x) for x in opt]
print(counts)

newprog = ''
for i in range(len(opt)):
    newprog += opt[i]*counts[i]
#newprog = newprog[1:][::-1]
print(newprog)

d = 0
for i in range(1,len(newprog)):
    if newprog[i] not in wp:
        continue
    print(prog[i],npy.where(wp==newprog[i]))
    dist = npy.where(wp==newprog[i])[0][0]-npy.where(wp==newprog[i-1])[0][0]
    if dist <= 0: dist += 6
    #print(dist)
    d += dist
print(d)