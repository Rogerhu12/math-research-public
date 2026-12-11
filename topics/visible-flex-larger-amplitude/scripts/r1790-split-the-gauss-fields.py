"""Directed split of the two physical Gauss cones. HIGHER_POWER 0 to 3.
Use the unchanged R1751 and R1739 modules alongside this file.
"""
import numpy as np, os, json, hashlib
from pathlib import Path
import endpoint_normal_tubes as tube
from endpoint_normal_tubes import aa,A,I,advance,physical,angles,coeff
from deformed_two_eight_geometry import radial,posjet,invariants
case=int(os.environ["HIGHER_POWER"])
s=tube.s=aa(".12" if case<2 else ".32")
e=tube.e=aa(".323" if case%2==0 else ".330")
e8=tube.e8
def query(data,ang):
    (r,ry,ryy,Z,zy,zyy),modes=data
    # scaled derivative vectors (horizontal/r, vertical/r^2).
    zero=I(0)
    margin=np.inf;lower=np.inf
    for sign in [-1,1]:
        xx,xy,z=I(1),zero,Z
        ux,uy,uz=ry,zero,zy
        vx,vy,vz=zero,I(1),zero
        ax,ay,az=ryy,zero,zyy
        bx,by,bz=zero,ry,zero
        gx,gy,gz=I(-1),zero,zero
        for m,(h,hy,hyy,p,py,pyy) in modes:
            amp=I(e if m==2 else e8)*sign
            C,S=ang[m]; C,S=C*amp,S*amp
            n=I(m)-I(1)/m
            xx,xy,z=xx+h*C,xy-h*S/m,z+r.sq()*p*C
            ux,uy,uz=ux+hy*C,uy-hy*S/m,uz+py*C
            vx,vz=vx-n*h*S,vz-m*p*S
            ax,ay,az=ax+hyy*C,ay-hyy*S/m,az+pyy*C
            bx,bz=bx-n*hy*S,bz-m*py*S
            gx,gy,gz=gx-(m*m-1)*h*C,gy-n*h*S,gz-m*m*p*C
        cx,cy,cz=vy*uz-vz*uy,vz*ux-vx*uz,vx*uy-vy*ux
        hh=r.sq()*(cx.sq()+cy.sq())
        NN=hh+cz.sq()
        if np.min(NN.l)<=0: raise ArithmeticError("rank")
        N=NN.sqrt()
        G11=ux.sq()+uy.sq()+(r*uz).sq()
        G12=ux*vx+uy*vy+r.sq()*uz*vz
        G22=vx.sq()+vy.sq()+(r*vz).sq()
        B11=cx*ax+cy*ay+cz*az
        B12=cx*bx+cy*by+cz*bz
        B22=cx*gx+cy*gy+cz*gz
        margin=min(margin,float(np.min(-B22.h)))
        lower=min(lower,float(np.min((B11*B22-B12.sq()).l)))
    return margin,lower

# Locate all plausible cuts by independent sampling before enclosing a whole strip.
word=[float(s),.6773437499999999,.69234375,-.62734375,2.5965625]
yy,raw=radial(word,4097)
idx=yy<3.
q,X,Y=posjet([[a[idx] for a in line] for line in raw],320,.78,float(e),.000035)
k0=invariants(X)[1][:,0]
ks=[];ns=[]
for S in (X+Y,X-Y):
    _,K,_,N=invariants(S)
    ks.append(K.min(axis=1))
    ns.append(np.sum(S[5]*N,axis=-1).max(axis=1))
y0=yy[idx]
good=(k0>0)&(np.minimum(*ks)>0)&(np.maximum.accumulate(np.maximum(*ns))<0)
def intervals(a):
    borders=np.nonzero(np.diff(np.r_[0,a.astype(int),0]))[0]
    return [[float(y0[j]),float(y0[k-1])] for j,k in zip(borders[::2],borders[1::2])]
regions=[intervals(k0>0),intervals(np.minimum(*ks)>0),intervals(np.maximum(*ns)<0),intervals(good)]
print("REGIONS",case,regions,flush=True)
candidates=[]
for lo,hi in regions[-1]:
    for f in [.42,.65,.25,.8,.12]:
        n=round(512*(lo*(1-f)+hi*f))
        if lo<n/512<hi and n not in candidates:candidates.append(n)
grids=[angles(i) for i in (96,384,1024,2048)]
def run(n):
    # Need potential B negative continuously all the way from the cut to the remote tail.
    maxB=-np.inf
    for j in range(n,4096):
        Bb=coeff(A(j).union(j+1)/512)[1]
        maxB=max(maxB,float(Bb.upper()))
        if not Bb<0:return {"passed":False,"why":"B","j":j}
    y=A(0);point=list(map(A,[1,0,1,0,0]))
    count=0;depth=0;low=np.inf
    def cell(y,step,init,lvl):
        nonlocal count,depth,low
        try:
            nxt,box=advance(y,step,init)
            data=physical(y+A(0).union(step),box)
            for grid in grids:
                m,_=query(data,grid)
                if m>0:
                    count+=1;depth=max(depth,lvl);low=min(low,m)
                    return nxt
        except ArithmeticError:pass
        if lvl>=11:raise ArithmeticError("unresolved y="+str(y))
        mid=cell(y,step/2,init,lvl+1)
        return cell(y+step/2,step/2,mid,lvl+1)
    try:
        for j in range(0,n,8):
            step=A(min(n-j,8))/512
            point=cell(y,step,point,0)
            y+=step
    except ArithmeticError as ex:
        return {"passed":False,"why":str(ex),"count":count}
    assert y==A(n)/512
    for grid in grids:
        m,k=query(physical(y,point),grid)
        if m>0 and k>0:
            return {"passed":True,"y":str(y),"negative_angle":low,"cut_det":k,"maxB":maxB,
                    "count":count,"depth":depth,"point":[str(z) for z in point]}
    return {"passed":False,"why":"cut determinant","count":count,"minimum":k}
items=[]
for n in candidates:
    out=run(n);items.append([n,out]);print("SPLIT",case,n,json.dumps(out),flush=True)
    if out["passed"] or "unresolved" in out.get("why",""):break
p=Path("gauss-homotopy.json")
p.write_text(json.dumps(dict(case=case,regions=regions,attempts=items))+"\n")
b=p.read_bytes();print("DIGEST",len(b),hashlib.sha256(b).hexdigest())
