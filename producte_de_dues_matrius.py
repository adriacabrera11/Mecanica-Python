def producte_matrius(m1,m2):

    r = []
    x = 0
    while x != len(m1):
        r.append([])
        x = x + 1
        
    for t in range(len(m1)):    
        for i in range(len(m2[0])):
            x = 0
            for j in range(len(m2)):
                x = x + (m1[t][j] * m2[j][i])
            r[t].append(x)

    return r
