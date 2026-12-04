def problem1(pattern):
    colors = "roygbv"
    cur = 0
    ans = 0
    for c in pattern:
        id = colors.find(c)
        if cur == id: ans+=6
        elif cur < id: ans += id-cur
        else: ans += 6 + (id-cur)
        cur = id
    print(ans)

def problem2(pattern):
    colors = "roygbv"
    map = {}
    for c in colors: map[c] = 0
    for c in pattern: map[c] = map.get(c,0)+1
    cur = 0
    ans = 0
    for _ in range(len(pattern)):
        for i in range(6,0,-1):
            if i == 6 and map[colors[cur]]>0:
                map[colors[cur]]-=1
                ans += 6
                break
            elif map[colors[(cur+i)%6]]>0:
                map[colors[(cur+i)%6]]-=1
                ans += i
                cur = cur + i - 6
                break

    print(ans)

problem2(input())
