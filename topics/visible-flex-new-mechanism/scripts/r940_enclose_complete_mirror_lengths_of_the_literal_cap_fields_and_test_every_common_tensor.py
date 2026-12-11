"""Directed arc lengths of the actual physical coefficients, with no registration quadrature."""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial,comb
import numpy as np
from flint import arb,ctx
import json,sys,hashlib
from r940_prove_the_full_normal_tube_and_material_invertibility_of_a_closed_moving_oval_by_bernstein_boxes import basis,D,replace

def ball(x):
    q=Q(x)
    return arb(int(q.numerator))/int(q.denominator)
def poly(c,x):
    z=arb(0)
    for a in c[::-1]:z=z*x+a
    return z
def span_data(cfg,span,kn,N,coeff,axis,t):
    lo=kn[span];hi=kn[span+1]
    m=cfg["modes"]
    shape=np.array([Q(float(x)) for x in coeff],dtype=object).reshape(-1,m+1)
    sign=np.array([Q((-1)**(axis*j)) for j in range(m+1)],dtype=object)
    h=sign@shape.T@N
    power=cfg["power"];I=Q(1)
    for j in range(1,power+1):I*=Q(2*j,2*j+1)
    M=Q(str(cfg["gap"]))/(I-Q(1,2*power+1))
    p=Q(str(cfg["base"]))+M*I
    q=p-Q(str(cfg["gap"]))
    radius=Q(str(cfg["base"]))+axis*M
    # The time-dependent harmonics all evaluate to +1 on both mirror axes.
    assert 25-168+143==0 and t>=0 and t<=1
    base=np.array([0,0,0,10,-15,6],dtype=object)*Q(1)
    pole=np.array([0,1,0,-6,8,-3],dtype=object)*Q(1)
    fade=np.array([0,0,0,Q(1,2),-1,Q(1,2)],dtype=object)
    h=h+(p if axis==0 else q)*base
    L=arb.pi()/2;H=ball(str(cfg["height"]));P=ball(str(cfg["pole"]))
    A=-ball(str(cfg["start_K"]))*(H*L)**2*ball(radius)
    rate=Q(str(cfg["fade"]))
    rows=[]
    for j in range(5):
        h=D(h);pole=D(pole);fade=D(fade)-rate*fade
        X=replace(h,1-lo,lo-hi);Y=replace(pole,1-lo,lo-hi);F=replace(fade,1-lo,lo-hi)
        rows.append(([(ball(c)+P*L*ball(e))/factorial(j) for c,e in zip(X,Y)],
            [A*ball(c)/factorial(j) for c in F]))
    return rows,H,L,ball(rate),ball(lo),ball(hi-lo)

def length_segment(data,n):
    rows,H,L,rate,lo,span=data
    def jet(x,order):
        u=lo+span*x;exp=(-rate*u).exp()
        z=L*u;sin=z.sin();cos=z.cos()
        U=[poly(C,x)+exp*poly(B,x) for C,B in rows[:order+1]]
        Z=[H*L**(j+1)*[cos,-sin,-cos,sin,cos][j%4]/factorial(j) for j in range(order+1)]
        y=U[0]*U[0]+Z[0]*Z[0]
        if not y>0:raise ValueError("speed interval needs subdivision")
        W=[y.sqrt()]
        for k in range(1,order+1):
            y=sum(U[j]*U[k-j]+Z[j]*Z[k-j] for j in range(k+1))
            y-=sum(W[j]*W[k-j] for j in range(1,k))
            W.append(y/(2*W[0]))
        return W[order]
    total=arb(0);error=arb(0);count=0
    pending=[(Q(i,n),Q(i+1,n),0) for i in range(n)]
    while pending:
        l,r,depth=pending.pop();m=(l+r)/2
        try:der=jet(ball(l).union(ball(r)),4)
        except ValueError:
            assert depth<20
            pending.extend([(l,m,depth+1),(m,r,depth+1)])
            continue
        h=span*ball(r-l)
        total+=h*(jet(ball(l),0)+4*jet(ball(m),0)+jet(ball(r),0))/6
        error+=h**5*abs(der).upper()/120
        count+=1
    return total+(-error).union(error),count

def square_integral(q,a,b):
    return sum(x*y*(b**(i+j+1)-a**(i+j+1))/Q(i+j+1)
        for i,x in enumerate(q) for j,y in enumerate(q))

def continuous_lengths(cfg,a,kn,Ns,out,endpoint_error=None,reference_lower=None):
    fields=a["restored"];m=cfg["modes"]
    values=[];limits=[];signs=[np.array([Q((-1)**(axis*j)) for j in range(m+1)],dtype=object) for axis in range(2)]
    D0=Q("2.23681")
    assert ball(D0)<ball(str(cfg["height"]))*arb.pi()/2
    for it in range(len(fields)-1):
        delta=np.array([Q(float(y))-Q(float(x)) for x,y in zip(fields[it],fields[it+1])],dtype=object)
        delta=delta.reshape(-1,m+1)
        axis_limits=[]
        for axis in range(2):
            upper=Q(0)
            for j,N in enumerate(Ns):
                du=D(signs[axis]@delta.T@N)
                low=1-kn[j+1];high=1-kn[j]
                if low>0:
                    upper+=square_integral(du,low,high)/low
                else:
                    assert du[0]==du[1]==0
                    upper+=sum(x*y*high**(p+q)/Q(p+q)
                        for p,x in enumerate(du) for q,y in enumerate(du) if x and y)
            axis_limits.append(upper/(8*D0))
        limits.extend(axis_limits)
        values.append(dict(slab=it,loss_upper=[str(ball(z)) for z in axis_limits]))
    bound=max(limits)+(Q(cfg["directed_endpoint_error"]) if endpoint_error is None else endpoint_error)
    common_lower=Q("2.25632979916") if reference_lower is None else reference_lower
    relative=(1+bound/common_lower)**2-1
    result=dict(loss_upper=str(ball(max(limits))),all_time_absolute=str(ball(bound)),
        relative_length_squared=str(ball(relative)),slabs=values)
    path=out/"continuous-actual-meridians.json";path.write_text(json.dumps(result,indent=2))
    print("CONTINUOUS_ACTUAL_MERIDIANS",json.dumps(dict({k:v for k,v in result.items() if k!="slabs"},number_of_slabs=len(values),sha=hashlib.sha256(path.read_bytes()).hexdigest())),flush=True)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    ctx.prec=cfg["precision"];source=cfg["sources"][0];file=Path(source["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==source["sha"]
    a=np.load(file,allow_pickle=False)
    kn=list(map(lambda x:Q(str(x)),cfg["knots"]))
    Ns=[basis(i,kn) for i in range(len(kn)-1)]
    if cfg.get("continuous_only",False):return continuous_lengths(cfg,a,kn,Ns,out)
    result=[];old={};new={};cells=0
    repaired=cfg.get("repaired",False)
    for name in (["restored"] if repaired else ["physical","restored"]):
        data=a[name]
        clocks=[0,16] if name=="physical" else list(range(len(data)))
        for it in clocks:
            assert a["times"][it]==it/(len(data)-1)
            vals=[]
            for axis in range(2):
                length=arb(0);n=0
                for span,N in enumerate(Ns):
                    item=span_data(cfg,span,kn,N,data[it],axis,Q(it,len(data)-1))
                    y,v=length_segment(item,cfg["subdivisions"])
                    length+=y;n+=v
                cells+=n
                assert length>2 and length<3
                vals.append(length)
            (old if name=="physical" else new)[it]=vals
            result.append(dict(field=name,clock_index=it,subdivisions=len(data)-1,values=[str(z) for z in vals]))
    if repaired:
        max_spread=max(abs(x-new[0][0]).upper() for pair in new.values() for x in pair)
        assert new[0][0]>ball("2.2641327607") and new[0][0]<ball("2.2641327608")
        assert max_spread<ball(".00000000001")
        output=dict(precision=ctx.prec,cells=cells,clocks=result,new_common_spread_upper=str(max_spread))
        path=out/"directed-mirrors.json";path.write_text(json.dumps(output,indent=2))
        print("REPAIRED_DIRECTED_MERIDIANS",json.dumps(dict(precision=ctx.prec,cells=cells,
            first=result[0],last=result[-1],maximum_endpoint_spread=str(max_spread),
            sha=hashlib.sha256(path.read_bytes()).hexdigest())),flush=True)
        return continuous_lengths(cfg,a,kn,Ns,out,Q(".00000000001"),Q("2.2641327607"))
    # The terminal shift of a quarter period swaps the two fixed material meridians.
    floors=[]
    for p,q in [(old[0][0],old[16][1]),(old[16][0],old[0][1])]:
        assert p>q
        floors.append((p*p-q*q)/(p*p+q*q))
    assert floors[1]>ball(".01633")
    max_error=max(abs(x-y).upper() for x,y in new.values())
    max_spread=max(abs(x-new[0][0]).upper() for pair in new.values() for x in pair)
    output=dict(precision=ctx.prec,cells=cells,clocks=result,
        matched_lower_bounds=[str(z) for z in floors],new_pair_max_upper=str(max_error),
        new_common_spread_upper=str(max_spread))
    path=out/"directed-mirrors.json";path.write_text(json.dumps(output,indent=2))
    print("DIRECTED_ACTUAL_MERIDIANS",json.dumps(dict(output,sha=hashlib.sha256(path.read_bytes()).hexdigest())),flush=True)
if __name__=="__main__":main()
