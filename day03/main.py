def solve1(ruta):
    mat = []
    with open(ruta) as f:
        mat = [line for line in f if line.strip()]
    n = len(mat)
    ans = 0
    for i in range(n):
        for j in range(n):
            if mat[i][j]=='.': continue
            for k in range(1,n):
                if j+k>=n or i+k>=n: continue
                if mat[i][j+k] == '#' and mat[i+k][j] == '#' and mat[i+k][j+k]=='#': ans += 1
    print(ans)
def solve2(ruta):
    mat = []
    with open(ruta) as f:
        mat = [line.strip() for line in f if line.strip()]
    n = len(mat)
    trees = set()
    for i in range(n):
        for j in range(n):
            if mat[i][j]=='#': trees.add((i,j))
    ans = 0
    for i,j in trees:
        for a in range(1,n):
            for b in range(n):
                if i+a>=n or j+b>=n: continue
                if (i+a,j+b) in trees and (i-b,j+a) in trees and (i+a-b,j+a+b) in trees: ans += 1
    print(ans)
solve2("input.txt")
