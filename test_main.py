import random
from main import solve, GOAL
def apply(board, moves):
    b=list(board)
    for m in moves:
        i=b.index(0); d={'U':-4,'D':4,'L':-1,'R':1}[m]; j=i+d
        b[i],b[j]=b[j],b[i]
    return tuple(b)
random.seed(7)
for depth in (10,20,30,40):
    b=list(GOAL); prev=0
    for _ in range(depth):
        i=b.index(0); opts=[]
        for d in (-4,4,-1,1):
            if d==-prev: continue
            r,c=i//4,i%4
            if d==-4 and r==0: continue
            if d==4 and r==3: continue
            if d==-1 and c==0: continue
            if d==1 and c==3: continue
            opts.append(d)
        d=random.choice(opts); j=i+d; b[i],b[j]=b[j],b[i]; prev=d
    sol=solve(tuple(b))
    assert sol is not None and apply(b,sol)==GOAL and len(sol)<=depth, (depth,sol)
    print('scramble',depth,'-> optimal',len(sol))
print('all ok')
