"""Certify closing-cap distance by pricing both true boundary tangent half planes on a complete time interval."""
import math,json
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=128
S=10**8
def rounded_lower(x,q):
    j=math.floor(float(x.lower())*q)-1
    if not arb(j)/q<=x:raise ArithmeticError("downward physical bound")
    return j
def rounded_upper(x,q):
    return -rounded_lower(-x,q)
def unit(X):
    return X/np.maximum(np.linalg.norm(X,axis=-1,keepdims=True),1e-14)
def support(U,V,d):
    a=np.sum(U*d,axis=-1);b=np.sum(V*d,axis=-1)
    return np.arccos(np.clip(np.hypot(np.maximum(0,a),b),0,1))
def phase_price(d,w,A,B,a,b,L,r):
    x=support(A,B,w);y=support(a,b,-w)
    # Best division of the available steering time in radians: take the highest deficits first.
    l=L/r
    rem=np.maximum(0.,.5*(x+y-l))
    x1=np.minimum(x,np.maximum(0.,np.maximum(x-l,rem)))
    y1=np.minimum(y,np.maximum(0.,np.maximum(y-l,rem)))
    return np.sum(w*d,axis=1)-L+r*(x-np.sin(x)+y-np.sin(y)-x1+np.sin(x1)-y1+np.sin(y1))
def lower_angle(w,U,V):
    gu=sum(x*y for x,y in zip(w,U));gv=sum(x*y for x,y in zip(w,V))
    z=arb(max(0,rounded_upper(gu,10**10)))/10**10
    cs=arb(min(10**10,rounded_upper((z*z+gv*gv).sqrt(),10**10)))/10**10
    return arb(max(0,rounded_lower(cs.acos(),10**10)))/10**10
def certify(X,U,V,i,j,direction,length):
    raw=[arb(int(z)) for z in direction];mag=sum(z*z for z in raw).sqrt()
    if not mag>0:raise ArithmeticError("direction vanished")
    w=[x/mag for x in raw];r=arb(4299)/10000
    x=lower_angle(w,U[i],V[i]);y=lower_angle([-a for a in w],U[j],V[j])
    # The chosen nonnegative times are rounded *down*, with sum <= tested length.
    top=length/r
    rem=max(arb(0),(x+y-top)/2)
    t1=min(x,top,max(arb(0),x-rem))
    t1=arb(max(0,rounded_lower(t1,10**10)))/10**10
    t2=min(y,top-t1)
    t2=arb(max(0,rounded_lower(t2,10**10)))/10**10
    if not t1+t2<=top or not t1<=x or not t2<=y:raise ArithmeticError("overlap of the two endpoint charges")
    d=sum(a*(b-c) for a,b,c in zip(w,X[j],X[i]))
    return d-length+r*(t1-x.sin()+(x-t1).sin()+t2-y.sin()+(y-t2).sin())
def main():
    out=Path("out");out.mkdir(exist_ok=True);src=Path("ledger")
    q=arb(43)/40;P=q*(1+q*q);r=arb(4299)/10000
    bound=((q+3*q**3)**2+16*q**4).sqrt()/P**2
    if not bound<1/r:raise ArithmeticError("rim curvature exceeds the claimed bound")
    data=[]
    for nom in ["3-5","31-50"]:
        files=np.load(next(src.rglob("all-ordered-rim-rectangles-"+nom+".npz")))
        n=int(files["angle_cells"]);why=files["proof_type"].copy()
        loss=int(files["one_pair_extension"])
        X=[];U=[];V=[]
        for k in range(n):
            t=arb.pi()*(2*k+1)/n;w=1+q*q
            X.append([q*t.cos()-q**3*(3*t).cos()/3,q*t.sin()+q**3*(3*t).sin()/3,q*q*(2*t).cos()])
            U.append([(t.cos()-q*q*(3*t).cos())/w,(t.sin()+q*q*(3*t).sin())/w,2*q*(2*t).cos()/w])
            V.append([(-q*t.sin()+q**3*(3*t).sin())/P,(q*t.cos()+q**3*(3*t).cos())/P,-2*q*q*(2*t).sin()/P])
        i,j=np.where(np.triu(why==0));tot=len(i)
        A,B,C=[np.array([[float(z) for z in row] for row in b]) for b in [X,U,V]]
        di=A[j]-A[i];w=unit(di);lo=files["chord_upper_integer"][i,j]+loss;L=lo.astype(float)/S
        ua,va,ub,vb=B[i],C[i],B[j],C[j]
        z1=unit(np.cross(w,np.eye(3)[np.argmin(abs(w),axis=1)]));z2=np.cross(w,z1)
        score=phase_price(di,w,ua,va,ub,vb,L,float(r));best=w.copy()
        for theta in [.07,.14,.24,.38,.56,.8]:
            for phi in range(16):
                v=np.cos(theta)*w+np.sin(theta)*(np.cos(2*np.pi*phi/16)*z1+np.sin(2*np.pi*phi/16)*z2)
                val=phase_price(di,v,ua,va,ub,vb,L,float(r))
                use=val>score;score[use]=val[use];best[use]=v[use]
        dirs=np.rint(best*10**6).astype(np.int64);ok=0
        margin=np.full((n,n),-1,np.int64)
        for k in np.where(score>=-1e-7)[0]:
            a,b=int(i[k]),int(j[k])
            f=certify(X,U,V,a,b,dirs[k],arb(int(lo[k]))/S)
            if f>0:
                ok+=1;why[a,b]=why[b,a]=5;margin[a,b]=margin[b,a]=rounded_lower(f,S)
        # The initial two axial obstacle estimates >=2.949004441396 hold on this exact free cap.
        # Only their endpoints and genuine boundary arcs are used for the other angular cells.
        bonus=0
        for a,b in zip(*np.where(np.triu(why==0))):
            for l,h in [(0,n//2),(n//4,3*n//4),(n//2,0),(3*n//4,n//4)]:
                du=min((2*a+1-2*l)%(2*n),(2*l-2*a-1)%(2*n));dv=min((2*b+1-2*h)%(2*n),(2*h-2*b-1)%(2*n))
                lower=arb(2949004)/10**6-P*arb.pi()*int(du+dv)/n
                if lower*S>int(files["chord_upper_integer"][a,b])+loss:
                    why[a,b]=why[b,a]=6;bonus+=1;break
        rec=dict(interval=nom,initial_pending=tot,half_plane=ok,axis_obstacle=bonus,remaining=int(np.sum(np.triu(why==0))))
        print("DIRECTED_FREE_CAP_HALF_PLANE_AND_TWO_PHYSICAL_OBSTACLES",json.dumps(rec),flush=True);data.append(rec)
        np.savez_compressed(out/f"half-plane-and-axial-{nom}.npz",proof_type=why,integer_steering_margin=margin,available_source=i,
                 available_target=j,support_direction_integers=dirs,scale=S)
    (out/"entire-outward-tangent-half-plane-counts.json").write_text(json.dumps(data,indent=2))
if __name__=="__main__":main()
