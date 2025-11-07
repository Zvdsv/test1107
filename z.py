

def kill(pid, ppid, k):
    dic = {}
    for (i, j) in zip(ppid, pid):
        dic.setdefault(i, [])
        dic[i].append(j)
    res = []
    return dfs(k, dic, res)
def dfs(k, dic, res):
    res.append(k)
    if k not in dic:
        return res
    else:
        for v in dic[k]:
            dfs(v, dic, res)
    return res

pid = [1, 3, 10, 5]
ppid = [3, 0, 5, 3]
k = 3
print(kill(pid, ppid, k))