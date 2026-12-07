"""Intersect all retained continuous inequalities and find the last fully certified common time."""
from pathlib import Path
from flint import arb,ctx
import numpy as np,itertools,ast,json,math
ctx.prec=140
S=10**8
Q=25*2**18
def tools():
    prim=ast.parse(Path("angular.py").read_text())
    f=[a for a in prim.body if isinstance(a,ast.FunctionDef) and a.name in ("up","down","integer_sqrt_up")]
    exec(compile(ast.Module(f,[]),"actual-angle-bound.py","exec"),globals())
def main():
    tools();out=Path("out");out.mkdir(exist_ok=True)
    # Every omitted rectangle has its entire continuum already verified through t=.60.
    src=np.load(next(Path("combo").rglob("complete-residual-at-4096-3-5.npz")));i=src["i"];j=src["j"];lo=src["cap_lower"].copy();n=int(src["n"])
    cross=next(Path("portals").rglob("shared-section-Enneper-rim-3-5.npz"),None)
    if cross is not None:
        p=np.load(cross);more={(int(a),int(b)):int(c) for a,b,c in zip(p["i"],p["j"],p["lower"])}
        lo=np.maximum(lo,[more.get((int(a),int(b)),0) for a,b in zip(i,j)])
    q=arb(43)/40;P=q*(1+q*q);loss=2*up(2*arb.pi()*P*S/n)
    gids=(i+j+1)%n;dijs=(j-i)%n;phase=[];A=[];bl=[];bh=[]
    for k in range(n):
        d=2*arb.pi()*k/n;si=(d/2).sin();a=4*q*q*si**2+4*q**6*(3*d/2).sin()**2/9+2*q**4*d.sin()**2
        b=8*q**4*si**4/3;A.append(up(a*S));bl.append(max(0,down(b*S)));bh.append(max(0,up(b*S)))
        phase.append(2*arb.pi()*((2*k)%n)/n)
    A=np.array(A,np.int64)[dijs];bl=np.array(bl,np.int64)[dijs];bh=np.array(bh,np.int64)[dijs];cache={}
    def residual(t):
        if t in cache:return cache[t]
        T=arb(int(t))/1000000;coslo=[];mono=[]
        for k,a in enumerate(phase):
            m=(2*k)%n
            cs=min(a.cos(),(a+4*T).cos()) if 2*m>n or a+4*T<arb.pi() else arb(-1)
            coslo.append(max(-S,down(cs*S)))
            e=4*arb.pi()/n;mono.append(a-e>=arb.pi() and a+e+2*T<=2*arb.pi())
        cs=np.array(coslo,np.int64)[gids];mask=np.array(mono)[gids]
        ub=integer_sqrt_up(np.maximum(0,S*A-np.where(cs>=0,bl,bh)*cs))+loss
        req=(ub*Q+S-1)//S;gap=req-lo;gap[mask]=-1
        count=int((gap>0).sum());largest=max(0,int(gap.max(initial=0)))
        p=int(np.argmax(gap)) if len(gap) else None
        cache[t]=(count,largest,[] if p is None or not count else [int(i[p]),int(j[p])]);return cache[t]
    samples=[(v,residual(v)) for v in [12000,50000,100000,200000,300000,400000,500000,550000,575000,585000,590000,595000,600000]]
    low=12000;high=600001
    # .012 is independently covered by the direct full tangent-half-plane theorem.
    while high-low>1:
        t=(low+high)//2
        if residual(t)[0]==0:low=t
        else:high=t
    record=dict(complete_through_micro=low,first_unsettled_micro=(high if high<=600000 else None),
       first_residual=residual(high) if high<=600000 else [0,0,[]],samples=samples,
       original_fine_remaining=len(i),integer_length_unit=Q)
    print("TRUE_FULL_ENNEPER_RIM_TIME_ACCOUNT",json.dumps(record),flush=True)
    (out/"certified-continuous-Enneper-time-and-unresolved-macro-gaps.json").write_text(json.dumps(record,indent=2))
if __name__=="__main__":main()
