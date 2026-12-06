"""All-phase, old/new point/normal inequalities plus material straight-path prices."""
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
import shoulder

ctx.prec=128
A=arb
def v(x):return A(str(x))
S=v(3.2); k=v(.99); P=(k*S).tanh(); M=1/(k*S).cosh()
L=v(1.08); delta=v(.004); xm=v(3.27); qm=v(.00341)
wmin=(1-P*P*qm*qm).sqrt()
ang=v(.02).acos()
def unit(i,n): return A(2*i+1,1)/(2*n)
def pos(x):
    if not x.is_finite():raise ArithmeticError("nonfinite scalar")
    return max(A(0),x.lower())
def lower(absbox): return pos(abs(absbox))
def rng(lo,hi): return lo.union(hi)
def base(z,la,bb):
    w=k*z
    sh=w.sinh();den=(1+(bb*sh)**2).sqrt()
    return (bb*(bb*sh).asinh()+la*(la*sh/den).atan())/k,la*w.cosh().log()/k
def smoothstep_old(x,la,bb,side,tail):
    if tail:
        X,Z=base(S,la,bb)
        p=P.union((k*(S+v(.02))).tanh())
        pp=la*p
        cc0=(1+(bb*(k*S).sinh())**2).sqrt()/(k*S).cosh()
        cc1=(1+(bb*(k*(S+v(.02))).sinh())**2).sqrt()/(k*(S+v(.02))).cosh()
        cc=cc0.union(cc1)
        X=X+(x-S)*cc;Z=Z+(x-S)*pp
    else:
        X,Z=base(x,la,bb); pp=la*(k*x).tanh()
        cc=(1+(bb*(k*x).sinh())**2).sqrt()/(k*x).cosh()
    return side*X,Z,side*pp,cc

PAIRS=[(0,0,2),(1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2)]
def check(box,side,bounds,tail,far):
    f=[unit(i,1<<depth) for i,depth in box]
    a=ang*f[0];la=a.cos();bb=a.sin()
    if not la>v(.0199):return None
    m=((bb/la)**2+M**2).sqrt()
    t=L*f[1];xx=bounds[0]+(bounds[1]-bounds[0])*f[2]
    X,Z,pp,cc=smoothstep_old(xx,la,bb,side,tail)
    T=la*P
    C=(1+(bb*(k*S).sinh())**2).sqrt()/(k*S).cosh()
    X0,Z0,_,_=smoothstep_old(xm,la,bb,1,True)
    ka=v(.98)*M/m
    angle=ka*t
    sinc=1-(angle**2).abs_upper()/24
    if not sinc>0:return None
    sinc=sinc.union(A(1))
    cc0=C*(angle/2).cos()-T*(angle/2).sin()
    ss0=T*(angle/2).cos()+C*(angle/2).sin()
    err=(ka*delta*t/2).abs_upper()
    err=A(0,err)
    centerx=X0+t*sinc*cc0+err
    centerz=Z0+t*sinc*ss0+err
    angle=angle-rng(A(0),ka*delta/2)
    cr=C*angle.cos()-T*angle.sin()
    sr=T*angle.cos()+C*angle.sin()
    if not la.lower()>qm:return None
    bm=(1-(qm/la.lower())**2).sqrt()
    zoff=rng(A(0),qm/la)
    trans=rng(A(0),m*qm)
    bf=bm.union(A(1))
    rows=[]
    if far:
        for i,j,r in PAIRS:
            dx=centerx-(trans+i*bf)*sr-(X-j*bf*pp)
            dz=centerz+(trans+i*bf)*cr-(Z+zoff+j*bf*cc)
            gap=(lower(dx)**2+lower(dz)**2).sqrt()-r
            if not gap>v(.04):return None
            rows.append(gap.lower())
    material_span=xm+t-side*xx
    maxspan=material_span.abs_upper()
    min_dy=pos(A.pi()**2/v(1.007)-maxspan**2)
    if not min_dy>4:
        dx=centerx-trans*sr-X
        dz=centerz+trans*cr-Z-zoff
        gl=(lower(dx)**2+lower(dz)**2+bm**2*min_dy).sqrt()-2
        if not gl>v(.04):return None
        rows.append(gl.lower())
    return min(rows) if rows else A(5)

def part(side,x0,x1,tail,far):
    stack=[[(0,0),(0,0),(0,0)]]
    count=0;mass=0;worst=A(10);depth=0
    while stack:
        box=stack.pop()
        try:
            h=check(box,side,(v(x0),v(x1)),tail,far)
        except ArithmeticError:
            h=None
        lv=sum(row[1] for row in box)
        if h is not None:
            count+=1;mass+=1<<(42-lv)
            worst=min(worst,h);depth=max(depth,lv)
        else:
            if lv>=42:raise RuntimeError((side,x0,x1,box))
            idx=lv%3;i,b=box[idx]
            for j in range(2):
                cp=box.copy();cp[idx]=(2*i+j,b+1);stack.append(cp)
    assert mass==1<<42
    return dict(side=side,xlo=x0,xhi=x1,leaves=count,max_total_depth=depth,
                whole_region_mass=1,margin=str(worst))

def main():
    out=Path("result");out.mkdir(exist_ok=True)
    pieces=[(-1,.55,3.2,False,True),(-1,3.2,3.3,True,True),
            (-1,0,.55,False,False),(1,0,3.2,False,False),(1,3.2,3.27,True,False)]
    proof=[]
    for domain in pieces:
        rr=part(*domain);proof.append(rr);print("ENTIRE",rr,flush=True)
    s=np.r_[np.linspace(0,.004,11),np.linspace(.005,1.08,95)][:,None]
    y=np.linspace(-1,1,161)
    checks={}
    for phase in [1.,.8,.6,.4,.2,.1,.05,.02]:
        J,N=shoulder.jets(s,y,phase)
        orig,on=shoulder.seam_from_cartesian(y,phase)
        err=max(np.max(abs(orig-J[0])),np.max(abs(on-N[0])))
        G=J[...,1:3,:]@np.swapaxes(J[...,1:3,:],-1,-2)
        if phase==1: init=G.copy()
        diff=np.max(np.abs(np.linalg.solve(init,G)-np.eye(2)))
        if max(diff,err)>1e-10:raise ValueError((phase,err,diff))
        checks[str(phase)]=[float(diff),float(err)]
        np.savez_compressed(out/("whole-shoulder-"+str(phase)+".npz"),s=s,y=y,jets=J,out=N)
    (out/"certificate.json").write_text(json.dumps({"proof":proof,"jets":checks},indent=2))
    print("FIELDS",checks,flush=True)
if __name__=="__main__":main()
