"""Directed continuous rim rectangles, using the actual free cap and its certified tangent potentials."""
import json,math,itertools
from pathlib import Path
from fractions import Fraction
import numpy as np
from flint import arb,ctx
from prepare_oblique import grid_endpoint
ctx.prec=140
Q=25*2**18
S=10**8
def low(z):
    k=math.floor(float(z.lower()))-1
    if not arb(k)<=z:raise ArithmeticError("lower integer")
    return k
def high(z):
    return -low(-z)
def main():
    inp=json.loads(Path("input.json").read_text())
    out=Path("out");out.mkdir(exist_ok=True)
    n=inp["n"]
    q=arb(43)/40;r=arb(4299)/10000;P=q*(1+q*q);pi=arb.pi();tick=2*pi/n
    cones=np.load(next(Path("world").rglob("entire-true-free-cap-tangent-cones-over-all-tetrahedra.npz")))
    cubes=cones["cube_indices"];box=set(map(tuple,cubes))
    pots=[np.load(p) for p in sorted(Path("world").rglob("verified-Enneper-free-tangent-potential-*.npz"))]
    if len(pots)!=2:raise ValueError("two physical potentials expected")
    dep=int(pots[0]["depth"]);nodes=pots[0]["nodes"]
    stride=1+(1<<dep);codes=(nodes[:,0]*stride+nodes[:,1])*stride+nodes[:,2]
    mark=[];normal=[];values=np.zeros((len(pots),n,2),dtype=np.int64)
    for i in range(n):
        a=(i+.5)*tick
        mark.append([q*a.cos()-q**3*(3*a).cos()/3,q*a.sin()+q**3*(3*a).sin()/3,q*q*(2*a).cos()])
        normal.append([-2*q*a.cos()/(1+q*q),2*q*a.sin()/(1+q*q),(1-q*q)/(1+q*q)])
        ids,wt,err,rounded=grid_endpoint(None,88,arb(128)*(2*i+1)/n,0,box,dep,codes,nodes)
        for z,raw in enumerate(pots):
            if i==0 and not np.array_equal(raw["nodes"],nodes):raise ValueError("chart mismatch")
            y=raw["integer_potential"];den=Q*int(raw["edge_norm_ceil"]);ds=int(raw["global_spatial_norm_ceil"])*err
            v=sum(int(y[j])*int(b) for j,b in zip(ids,wt))
            values[z,i]=[(S*(v-ds))//den,-((-S*(v+ds))//den)]
    loss=high(2*pi*P*S/n)
    jdx=np.arange(n);united=[]
    for tn,td in inp["times"]:
        T=arb(tn)/td
        phases=[];mon=[];native=[];A=[];B=[]
        for k in range(n):
            # The full rectangle has u+v in tick*[i+j,i+j+2].
            m=(2*k)%n;arg=2*pi*m/n;phases.append(min(arg.cos(),(arg+4*T).cos()) if 2*m>n or arg+4*T<pi else arb(-1))
            m0=2*((k-1)%n)%n;mon.append(2*m0>=n and 2*pi*(m0+4)/n+2*T<=2*pi)
            d=k*tick
            s=(d/2).sin()
            A.append(4*q*q*s*s+4*q**6*(3*d/2).sin()**2/9+2*q**4*d.sin()**2)
            B.append(8*q**4*s**4/3)
            # Straight material chord in the parameter plane is an upper bound
            # for the true globally minimizing geodesic internal to the hard disk.
            native.append(2*q*s*(1+q*q*(2+d.cos())/3))
        max_chord=np.zeros((n,n),np.int64);lower=np.zeros_like(max_chord);why=np.zeros((n,n),np.uint8)
        for i in range(n):
            for j in range(i,n):
                k=(i+j+1)%n;d=j-i
                z=A[d]-B[d]*phases[k]
                ub=high(S*max(arb(0),z).sqrt())+loss
                max_chord[i,j]=max_chord[j,i]=ub
                bound=max(int(values[h,j,0])-int(values[h,i,1]) for h in range(len(pots)))
                bound=max(bound,max(int(values[h,i,0])-int(values[h,j,1]) for h in range(len(pots))))-loss
                lower[i,j]=lower[j,i]=bound
                # A hard geodesic of length U<pi*r minimizes on the complete
                # body. At U>=pi*r, truncate it at pi*r and use triangle.
                U=native[d]*S+loss
                if U<pi*r*S or U+ub<2*pi*r*S:
                    kind=1
                elif mon[k]:
                    kind=2
                elif bound>=ub:
                    kind=3
                else:
                    v=[mark[j][t]-mark[i][t] for t in range(3)]
                    norm=sum(x*x for x in v).sqrt();dd=norm
                    if norm>=pi*r and i!=j:
                        for N in (normal[i],normal[j]):
                            a=abs(sum(x*y for x,y in zip(N,v)))/norm
                            # endpoint steering on a genuine shortest closed-surface
                            # geodesic; its two disjoint layers each have length <=pi*r/2.
                            al=max(arb(0),arb(low(S*a))/S)
                            dd+=r*(al.asin()-al)
                    b=low(S*dd)-loss
                    lower[i,j]=lower[j,i]=max(b,bound)
                    kind=4 if b>=ub else 0
                why[i,j]=why[j,i]=kind
        left=np.where(np.triu(why==0));gap=max_chord[left]-lower[left]
        counts=[int(np.sum(np.triu(why==k))) for k in range(5)]
        info=dict(ratio=[tn,td],angular_cells=n,unordered_rectangles=n*(n+1)//2,counts=counts,
             worst_remaining=[] if len(gap)==0 else [int(left[0][np.argmax(gap)]),int(left[1][np.argmax(gap)]),float(gap.max()/S)])
        print("ENTIRE_CONTINUOUS_RIM_RECTANGLE_PRICES",json.dumps(info),flush=True)
        np.savez_compressed(out/f"all-ordered-rim-rectangles-{tn}-{td}.npz",proof_type=why,chord_upper_integer=max_chord,
                cap_distance_lower_integer=lower,scale=S,angle_cells=n,material_potential_endpoint_intervals=values,one_pair_extension=loss)
        united.append(info)
    (out/"full-rim-cell-summary.json").write_text(json.dumps(united,indent=2))
if __name__=="__main__":main()
