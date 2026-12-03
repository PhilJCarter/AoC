import sys
import numpy as npy

forest = npy.loadtxt(sys.argv[1], dtype="U", comments='!')

#print(forest, forest[0][0], len(forest[0]), len(forest))

sq = 0

for i in range(len(forest[0])-1):
    for j in range(len(forest)-1):
        if forest[i][j] == '#':
            for n in range(1,len(forest)-max(i,j)):
                #print(i,j,n)
                if forest[i][j+n] == forest[i+n][j] == forest[i+n][j+n] == '#':
                    sq +=1

print(sq)

# part 2

for i in range(len(forest[0])-1):
    for j in range(len(forest)-1):
        if forest[i][j] == '#':
            for n in range(1,len(forest)-i):
                for m in range(1,min(i+1,len(forest)-j-n)):
                    if forest[i-m][j+n] == forest[i+n][j+m] == forest[i+n-m][j+n+m] == '#':
                        sq +=1

print(sq)

# part 2

