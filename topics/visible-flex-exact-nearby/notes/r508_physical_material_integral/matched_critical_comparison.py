"""Complete momentum-to-height norm from two directed signed half-section prices."""
import argparse,json
from decimal import Decimal,localcontext
from pathlib import Path
import numpy as np
D=Decimal
def d(x):return D.from_float(float(x))
def read(p):
    a=json.loads(p.read_text());return a
def match(a,b):
    """Incident frequency bins are mean, 1, 2..3, 4..7, ..., and the infinite tail."""
    with localcontext() as ctx:
        ctx.prec=60
        fee=D('1.000000000000000000000000000000000001')
        z=D(2)**(-D(1)/3);tailstart=29;last=30
        kap=max(d(a['midK']),d(b['midK'])).sqrt();aver=min(d(a['midA']),d(b['midA']))
        def c(x,y):
            return kap*max(D(1),(aver/(d(x['weight'])*d(y['weight']))).sqrt())*fee
        def row(u,v,i,j):
            return min(c(x,y)*d(x['bands'][i][0])*d(y['bands'][j][0]) for x in u for y in v)
        def headtail(u,v,i):
            return min(c(x,y)*d(x['bands'][i][0])*d(y['tail']) for x in u for y in v)*z**(2*tailstart)/(1-z**4).sqrt()*fee
        ca=min(c(x,y)*d(x['tail'])*d(y['tail']) for x in a['strong'] for y in b['weak'])
        cb=min(c(x,y)*d(x['tail'])*d(y['tail']) for x in b['strong'] for y in a['weak'])
        tail=z**tailstart*((min(ca,cb)**2+(ca**2+cb**2)*z**4/(1-z**4))/(1-z**2)).sqrt()*fee
        K=[[D(0)]*(last+1) for _ in range(last+1)]
        for i in range(last):
            for j in range(last):K[i][j]=min(row(a['strong'],b['weak'],i,j),row(b['strong'],a['weak'],j,i))
            K[i][last]=headtail(a['strong'],b['weak'],i);K[last][i]=headtail(b['strong'],a['weak'],i)
        K[last][last]=tail
        def block(i):
            M=[[v for v in row[i:]] for row in K[i:]]
            x,_,y=np.linalg.svd(np.array(M,dtype=float),full_matrices=False)
            U=[d(max(abs(v),1e-14)) for v in x[:,0]]
            V=[d(max(abs(v),1e-14)) for v in y[0]]
            # Schur's weighted row/column test. Its actual weights are frozen binary64.
            A=max(sum(n*v for n,v in zip(row,V))/u for row,u in zip(M,U))
            B=max(sum(m[j]*u for m,u in zip(M,U))/v for j,v in enumerate(V))
            return float(((A*B).sqrt()*fee+D('1e-10')).next_plus())
        return {'all':block(0),'highBoth':{str(2**i):block(i+1) for i in range(14)},'tailEnd':float(tail)}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('south',type=Path);p.add_argument('north',type=Path);a=p.parse_args()
    print(json.dumps(match(read(a.south),read(a.north))))
