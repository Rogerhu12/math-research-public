"""Replay a small true-world Enneper obstruction with independently enlarged balls and arbitrary integer arithmetic."""
import ast,json,math,hashlib,time
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=160
Q=6553600
def checked_module():
    st=ast.parse(Path("independent-box.py").read_text());fs=[n for n in st.body if isinstance(n,ast.FunctionDef) and n.name in ("get_root","tree","replay","smaller")]
    if len(fs)!=4:raise ValueError("missing independent full-space replay")
    exec(compile(ast.Module(fs,[]),"unbounded-replay.py","exec"),globals())
def point(p,a,t):
    co=a.cos();si=a.sin();b=3*a+4*t
    H=[p*co-p**3*b.cos()/3,p*si+p**3*b.sin()/3,p*p*(2*(a+t)).cos()]
    N=[-2*p*(a+2*t).cos()/(1+p*p),2*p*(a+2*t).sin()/(1+p*p),(1-p*p)/(1+p*p)]
    return H,N
def snap(v):
    x=[round(float(y)) for y in v]
    if not sum((y-i)**2 for y,i in zip(v,x))<4:raise ArithmeticError("insufficient directed center precision")
    return x
def ceil(a,b):return (a+b-1)//b
def main():
    tic=time.perf_counter();checked_module();out=Path("out");out.mkdir(exist_ok=True)
    old=np.load(next(Path("actual").rglob("exact-data-of-the-registered-Enneper-exterior-box-search.npz")))
    src=np.load(next(Path("bank").rglob("all-directed-closed-Enneper-world-to-hard-distance-brackets.npz")))
    reg=src["hard_registration"];H0=src["world_hard"][0];q=arb(43)/40
    ul=old["initial_upper"];ll=old["initial_lower"];X=old["true_world"];e=old["position_error"];ids=old["material_id"]
    zeroL=old["L"];zeroU=old["U"]
    for j in range(len(ids)):
        ds=np.sum((X[j]-H0)**2,axis=1)
        if np.any(ds>(zeroU[j]+e[j]+6)**2) or np.any(ds<np.maximum(0,zeroL[j]-e[j]-6)**2):raise ArithmeticError(("false zero-time chord shell",int(ids[j])))
    results=np.loadtxt(next(Path("actual").rglob("three-dimensional-exact-positions-and-outcomes.txt")),dtype=np.int64)
    empties=results[results[:,1]==0];selected=empties[np.argsort(empties[:,2])[:16],0].tolist();index={int(v):i for i,v in enumerate(ids)}
    traces={};rows=iter(next(Path("actual").rglob("all-actually-empty-outer-box-leaves.txt")).read_text().splitlines())
    for head in rows:
        i,n=map(int,head.split());uses=set()
        for j in range(n):
            line=next(rows)
            if i in selected:
                b=list(map(int,line.split()));uses.add((b[-2],b[-1]))
        if i in selected:traces[i]=uses
    target=arb(3)/5;msgs=[]
    # In the present physical gauge, |d_t F|<2.86, |d_t N|<=2.
    speed=((4*q**3/3)**2+(2*q*q)**2).sqrt()
    if not speed<arb(29)/10:raise ArithmeticError("true hard trajectory speed")
    for num,den in [(2,5),(21,50),(107,250)]:
        R=Q*num//den
        if R*den>Q*num or int(src["diameter_lower"])<=10*R+100:raise ArithmeticError("invalid rational rolling radius")
        previous=msgs.copy()
        for half in [10000,2000,0]:
            if msgs:break
            dt=arb(half)/10**6;vpay=ceil(29*Q*half,10*10**6)+4;nprice=ceil((29*Q+20*R)*half,10*10**6)+4
            for i in selected:
                j=index[i];uses=set(traces[i]);U=ul[j];L=ll[j]
                usedroot=set()
                for k in range(3):
                    usedroot.add(int(np.argmax(old["H"][:,k]-old["U"][j])))
                    usedroot.add(int(np.argmin(old["H"][:,k]+old["U"][j])))
                uses|={(1,a) for a in usedroot}
                lines=[]
                for kind,a in sorted(uses):
                    if kind in (1,2):
                        kr,ku,nu=map(int,reg[a]);h,_=point(q*kr/100,2*arb.pi()*ku/nu,target);c=snap([Q*v for v in h])
                        assert max(abs(np.asarray(c)-old["H"][a]))<=2
                        if kind==1:rv=ceil(int(U[a])*1000002,10**6)+vpay
                        else:
                            val=arb(int(L[a]))*999998/(10**6*2*R)
                            s=2*R*(arb(1) if val>arb.pi()/2 else val.sin())
                            rv=max(0,math.floor(float(s.lower()))-vpay)
                            assert arb(rv+vpay)<=s or rv==0
                        lines.append([kind,*c,rv,kind,int(a)])
                    else:
                        site,sign=divmod(a,2);rad,ang=(0,0) if site==0 else (1+(site-1)//256,(site-1)%256)
                        h,n=point(q*rad/32,2*arb.pi()*ang/256,target)
                        c=snap([Q*v+(1 if sign else -1)*R*w for v,w in zip(h,n)])
                        lines.append([3,*c,R-nprice,3,int(a)])
                cert=tree(lines,31,16000)
                if cert is None:continue
                small,cert=smaller(lines,cert);num,gap,chosen=replay(small,cert)
                # The independent Python-int replay uses different initial enclosing boxes and all three strict exclusions.
                name=f"one-genuine-Enneper-material-cannot-be-placed-{i}.json"
                payload=dict(Q=Q,material_id=int(i),radius=R,halfwidth_micro=half,true_world_base=X[j].tolist(),initial_point_error=int(e[j]),
                   root=cert[:3],d=cert[3],rows=small,material_distance_bounds=[[int(r[6]),int(U[r[6]]),int(L[r[6]])] for r in small if r[0] in (1,2)],
                   counts=[sum(r[0]==k for r in small) for k in (1,2,3)],leaf_count=num,min_sq_slack=gap)
                raw=json.dumps(payload,separators=(",",":")).encode();(out/name).write_bytes(raw)
                msgs.append(dict(id=i,radius=R/Q,halfwidth_micro=half,rows=len(small),counts=payload["counts"],leaves=num,
                    square_slack=gap/Q**2,world=(X[j]/Q).tolist(),error=float(e[j]/Q),member=name,sha256=hashlib.sha256(raw).hexdigest()));break
        if msgs:break
    result=dict(zero_time_same_material_controls=len(ids),certificate=msgs,seconds=time.perf_counter()-tic)
    (out/"independent-Enneper-genuine-material-obstruction.json").write_text(json.dumps(result,indent=2))
    print("INDEPENDENT_GENUINE_ENNEPER_FREE_POINT_OBSTRUCTION",json.dumps(result),flush=True)
if __name__=="__main__":main()
