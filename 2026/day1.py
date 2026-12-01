import sys
import numpy as npy

ids = npy.loadtxt(sys.argv[1])

freq = npy.histogram(ids, bins=npy.arange(ids.min()-0.5,ids.max()+1.5,1))
top3 = (freq[1]+0.5)[:-1].astype(int)[npy.argsort(freq[0])[::-1]][0:3]

print(top3)
print(npy.prod(top3))


# part 2

order = npy.argsort(freq[0][freq[0]>0])
bottom3 = (freq[1]+0.5)[:-1][freq[0]>0].astype(int)[order][0:3]

print(bottom3)
print(npy.prod(bottom3))