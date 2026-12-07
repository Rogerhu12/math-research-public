"""Whole positive-side collar of the R556 solution, with full projected mass and all angles."""
from pathlib import Path
import json,math,sys
import numpy as np
from r508_material_scalar import Ball,Scalar,AngleField,root_table,dot_matrix,ballstack
from projected_root_third import T,Pair,determinant,bp
def mag(x):return float(np.max(x.mag()))
def low(x):return float(np.min(np.nextafter(x.c-x.r,-np.inf)))
def inflate(x):return float(np.nextafter(x*(1+3e-13)+1e-16,np.inf))
def sym(x):return Ball(0.,inflate(x))
class ThirdAngle(AngleField):
    def __init__(self,z,N):
        c,s=root_table(N);k=np.arange(z.jets.shape[1]);idx=(k[:,None]*np.arange(N)[None,:])%N
        rad=3.141592653589794/N
        self.cos=Ball(c.c,c.r+rad*(1+1e-12));self.sin=Ball(s.c,s.r+rad*(1+1e-12))
        self.third=Ball(k[:,None]**3)*Ball(s.c[idx],s.r[idx]+np.minimum(2.,k[:,None]*rad)*(1+1e-12)+1e-18)
        super().__init__(z,N,arcs=True)
    def project(self,x):
        f,g,h=(dot_matrix(x,m) for m in self.basis);j=self.J;j2=self.JJ
        a=Ball(.43);B=2*a/(1-a*a);j3=-3*B*(self.cos*j*j+self.sin*j2)
        return (f,g*j,h*j*j+g*j2,dot_matrix(x,self.third)*j*j*j+3*h*j*j2+g*j3)
def fields(af,row,i,side):
    a,b=row['time'];interval=bp([a,b]);z=af.Z;t=z.times[i]
    if not t<=a<b<=z.times[i+1]:raise ValueError('crossed a scalar interval')
    h=Ball(z.times[i+1])-Ball(t);dt=T([interval-Ball(t),1.]);x=dt*h.recip()
    def val(cs):
        r=T([cs[-1],0.])
        for w in cs[-2::-1]:r=r*x+w
        return r
    out=[]
    for j,cs in enumerate(af.base(i)):
        par=[cs.at(2+k) for k in range(6)]
        v=(val([y/((k+1)*(k+2)) for k,y in enumerate(par)])*dt+cs.at(1))*dt+cs.at(0)
        p=val([y/(k+1) for k,y in enumerate(par)])*dt+cs.at(1)
        if side:
            L=Ball(6.)-Ball(5.05);ca,cb=af.bubbles[j].at(0),af.bubbles[j].at(1)
            v=v+(dt+(Ball(t)-6.))*(L*ca/140)+(L*L)*(ca/280-cb/2520);p=p+L*ca/140
        out.append((v,p,val(par)))
    return out
def calculate(af,row,i,side,inputjet):
    base=fields(af,row,i,side)
    (v,p,q),(a,pa,qa),(aa,paa,_),(aaa,_,_)=base
    u=T(list(map(bp,row['u'])));k=T(list(map(bp,row['k'])));wr=bp(row['w']);w=T([wr,wr*u.a[0]])
    F,C,W=determinant(v,p,a,q,aa,pa,w,u,k)
    zv,zpn,zan,zX,zM,zC=inputjet
    wu=mag(wr);uu=mag(u.a[0]); zp=inflate(wu*zpn);za=inflate(wu*zan)
    zpp=inflate(wu*wu*zX+uu*zp);zpa=inflate(wu*wu*zM+uu*za);zaa=inflate(wu*wu*zC+uu*zp)
    qv,qp,qpp,q3=2.85e-12,3.54e-11,3.07e-9,.000141
    def pair(t,b,d):return Pair(t,T([sym(b),sym(d)]))
    v1=pair(v,zv+qv,zp+qp);p1=pair(p,zp+qp,zpp+qpp);a1=pair(a,za+9*qv,zpa+9*qp)
    q1=pair(q,zpp+qpp,q3);aa1=pair(aa,zaa+81*qv,9*zpa+81*qp);pa1=pair(pa,zpa+9*qp,9*(zpp+qpp))
    du=T(list(map(bp,row['du'])));u1=Pair(u,du);k1=Pair(k,T(list(map(bp,row['dk']))))
    dw=sym(wu*row['dlogw']*(1+1e-8));w1=Pair(w,T([dw,dw*(u.a[0]+du.a[0])+wr*du.a[0]]))
    f,c,wj=determinant(v1,p1,a1,q1,aa1,pa1,w1,u1,k1)
    def total(x):return x.a+x.b
    W1=total(wj);wb=total(w1);C1=total(c);J=wb*wb/(W1*W1.sqrt())
    mass=(-C1/(W1*W1.sqrt())).a[0];masslo=low(mass)
    if masslo<=.09:raise ValueError('lost projected mass')
    # The signed base F_t is evaluated inside each complete time-angle box.
    force=J.a[0]*(F.a[1]+f.b.a[1])+J.a[1]*(sym(1.885e-9)+f.b.a[0])
    vx=v+T([sym(qv),sym(qp)]);px=p+T([sym(qp),sym(qpp)])
    ax=a+T([sym(9*qv),sym(9*qp)]);aax=aa+T([sym(81*qv),sym(81*qp)])
    Wx=2*vx-(px*px+ax*ax)/(w*w);Cx=(aax+u*px)/(w*w)-1
    # Bound the full frozen multiplier ratio and derivative for any 0<=chi<=1.
    # On this whole end collar chi=1. The bound also covers the unmultiplied choice.
    ratio=Cx/C
    fact=w*w*Wx.sqrt()/(4*vx*vx)
    bare=2*mag(fact.a[1])+2.237*mag(fact.a[0])
    ext=inflate(max(1,mag(ratio.a[0]))*bare+2*mag(fact.a[0])*mag(ratio.a[1]))
    z3=inflate(math.sqrt(7.)*(mag(force)+2.136e-9*ext)/masslo)
    # Rates along the actual positive drift are computed with all entries at the same angle.
    U=total(u1);K=total(k1);v0,p0,a0,Q0,aa0,pa0=(total(el) for el in (v1,p1,a1,q1,aa1,pa1))
    b=-C1.a[0];ws=wb.a[0]*wb.a[0]
    drift=(pa0.a[0]-U.a[0]*a0.a[0])/(ws*b)
    def adv(var,angular,extra=0.):return T([var.a[0],var.a[1]+sym(extra)+drift*angular])
    vv=adv(v0,a0.a[0]);pp=adv(p0,pa0.a[0]);ee=adv(a0,aa0.a[0])
    qq=adv(Q0,qa.a[0]+sym(9*(zpp+qpp)),z3)
    hh=adv(aa0,aaa.a[0]+sym(9*(zaa+81*qv)));ii=adv(pa0,paa.a[0]+sym(9*(zpa+9*qp)))
    X=(qq-U*pp)/(wb*wb)-1;M=(ii-U*ee)/(wb*wb);B=1-(hh+U*pp)/(wb*wb)
    WW=2*vv-(pp*pp+ee*ee)/(wb*wb);det=-X*B-M*M;tmp=pp*det/(WW*B)
    G=-U-2*tmp;H=-U*X/B-tmp+pp*K/(wb*wb*B)
    A=G+H;D=G-H
    return [masslo,z3,mag(F.a[1]),ext,mag(A.a[0]),mag(A.a[1]+A.a[0]*A.a[0]),mag(D.a[0]),mag(D.a[1]+D.a[0]*D.a[0])]
def run():
    path=Path(sys.argv[1]);metric=json.loads(Path(sys.argv[2]).read_text());N=int(sys.argv[4]) if len(sys.argv)>4 else 512
    af=ThirdAngle(Scalar(path/'meta.json',path/'jets.bin'),N)
    zs=[[1.338835e-8,1.314385e-7,2.146525e-8,4.693967e-6,7.897903e-7,1.656483e-7],
        [1.338835e-8,9.276409e-8,1.364750e-8,1.587656e-6,3.571917e-7,8.672370e-8]]
    summaries=[]
    for side,rows in enumerate(metric):
        root=[4.671418214845623,6.230920331077979][side];shift=[3e-11,5e-10][side]
        acc=[[] for _ in range(3)]
        for row in rows:
            a,b=row['time'];i=int(np.searchsorted(af.Z.times,(a+b)/2)-1)
            val=calculate(af,row,i,side,zs[side])
            for j,length in enumerate([.001,.003,.006]):
                if (side and a<=root+length+shift) or (not side and b>=root-length-shift):acc[j].append(val)
        def aggregate(values):
            t=np.array(values);return dict(cells=len(t),massLower=float(t[:,0].min()),thirdUpper=float(t[:,1].max()),
             baseFtauUpper=float(t[:,2].max()),auxiliaryPrimeUpper=float(t[:,3].max()),
             absArate=float(t[:,4].max()),absAsecondOverA=float(t[:,5].max()),absDrate=float(t[:,6].max()),absDsecondOverD=float(t[:,7].max()))
        summaries.append([aggregate(x) for x in acc])
    Path(sys.argv[3]).write_text(json.dumps(dict(angleBoxes=N,distances=[.001,.003,.006],sides=summaries),indent=2)+'\n')
if __name__=='__main__':run()
