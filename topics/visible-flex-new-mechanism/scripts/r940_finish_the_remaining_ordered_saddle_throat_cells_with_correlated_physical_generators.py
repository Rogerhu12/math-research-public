"""Complete the remaining three wide charts using the original signed generators in every interval."""
import sys,json
from pathlib import Path
from functools import lru_cache
import bank
from bank import g,t,R,integer_box,separated,static_bank,v
out=Path('wide-final');out.mkdir(exist_ok=True)
@lru_cache(maxsize=64000)
def actual(b):
    raw=(b[0],b[1],b[2]+b[4],b[3]+b[5],b[2]-b[5],b[3]-b[4])
    t0,n,_=g.xyz(raw);return integer_box(v(t0,n,-R)),integer_box(v(t0,n,R))
def prove(k,i):
    la,ha,lb,hb=static_bank(k);bars=[100000,250000,550000,1000000,2000000,4500000,7500000,10000000]
    stack=[(tuple([bars[i],bars[i+1],-1350000,755000,-50000,50000]),0)];ct=0;deep=0
    while stack:
        b,lev=stack.pop();ct+=1;deep=max(deep,lev);aa,bb=actual(b)
        if aa is not None and bb is not None and separated(aa,lb,hb) and separated(bb,la,ha):continue
        if ct>4500000:raise ArithmeticError(('unresolved true-generator boxes',k,i,b,lev,ct))
        w=[1.65e6*(b[1]-b[0])/b[0],1.7*(b[3]-b[2]),1.7*(b[5]-b[4])]
        j=max([j for j in range(3) if b[2*j+1]-b[2*j]>1],key=lambda j:w[j])*2
        for child in t.box_halves(list(b),j):stack.append((tuple(child),lev+1))
    return dict(chart=k,slab=i,physical_moving_boxes=ct,static_full_boxes=len(la),depth=deep)
if __name__=='__main__':
    k=sys.argv[1];ids=[6] if k=='first' else range(7)
    for i in ids:
        z=prove(k,i);print(json.dumps(z),flush=True);(out/(k+'-'+str(i)+'.json')).write_text(json.dumps(z,indent=2))
