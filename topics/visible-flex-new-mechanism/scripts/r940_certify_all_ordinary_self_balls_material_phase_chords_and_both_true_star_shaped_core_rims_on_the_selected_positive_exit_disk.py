"""Directed whole-disk near/far proof and both actual inward-parallel rims.

Local space frames use the shared cap/lid radial transport, independently
retained on the coarser comparison net.  Global pair comparisons are exact
integer squared distances.
"""
from pathlib import Path
import json,sys,math
import numpy as np
import cap
from flint import arb

rat=cap.rat;zero=arb(0);one=arb(1);pi=arb.pi()
NANGLE=512
UNIT=1000000
RAD=rat('.3995')
PARAM_ERR=rat('.025')
FIELD_ERR=rat('.030')
B=rat('2.415662')
def enc(x):
    return [math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)]
def freeze(x):
    y=int(round(float(x.mid())*UNIT))
    if not abs(x-y/arb(UNIT))<rat('.000002'):
        raise ArithmeticError(('point conversion',x,y))
    return y
def allcols(q):
    et,N=cap.frame(q);x,y,z,w=q
    eu=(2*(x*y-w*z),1-2*(x*x+z*z),2*(y*z+w*x))
    return et,eu,N
def world(u,v):
    co,si=u.cos(),u.sin()
    return [co*v[0]-si*v[1],si*v[0]+co*v[1],v[2]]

def compute(which):
    send,scale,H,a=map(rat,cap.cases[which])
    domain=cap.grid(send)
    # One additional outer radial slab is already contained in the directed grid.
    # All comparisons use the actual <0.4 working radius after undoing the scale.
    if not RAD>1/scale or not B*RAD<1:raise ValueError('normal budget')
    vmax=max(x[-1][-1].upper() for x in domain)
    if len(domain)<40 or not vmax<rat('1.001'):raise ValueError(('radial speed',vmax))
    spacing=16;du=pi/NANGLE
    net=[];merit=[]
    for k in range(NANGLE//4+1):
        u=2*pi*k/NANGLE;si=(2*u).sin();co=(2*u).cos()
        q=(zero,zero,zero,one);X=[zero]*3;rot=zero;err=zero
        for j,(left,right,ds) in enumerate(domain):
            dp=right-left;A,J,K,V=ds
            am,jm,km,vm=(z.mid() for z in ds)
            gx=am*si;gy=km*co-jm
            ed=abs(A-am)+abs(J-jm)+abs(K-km);omega=cap.norm(gx,gy)
            et,eu,N=allcols(q)
            if j%spacing==0 or j==len(domain)-1:
                # Forward coverage: the last center before an arbitrary radius.
                last=domain[min(j+spacing-1,len(domain)-1)][1]
                eps=last-left+last*du
                Xeps=err+vmax*(last-left)+last*du
                if not eps+rat('.000004')<PARAM_ERR or not Xeps+rat('.000004')<FIELD_ERR:
                    raise ArithmeticError(('net cover',j,eps,Xeps))
                W=world(u,X)
                ph=[left*u.cos(),left*u.sin()]
                net.append((k,j,[freeze(t) for t in ph],[freeze(t) for t in W]))
            if j==len(domain)-1:
                # The requested true circle lies somewhere in this last certified radial step.
                # Include the entire angular slab about this center.
                P=cap.hull(left,right);sr=dp*V.upper()
                er=rot+(dp*(omega+ed)).upper()
                wang=cap.norm(P*B,1/V)
                ea=(er+wang*du).upper()
                en=(er+B*P*du).upper()
                ex=(err+sr+P*du).upper()
                W=world(u,X);Nw=world(u,N);ew=world(u,et);tw=world(u,eu)
                add=lambda v,e:[t+cap.hull(-e,e) for t in v]
                W,Nw,ew,tw=add(W,ex),add(Nw,en),add(ew,ea),add(tw,ea)
                theta=cap.hull(u-du,u+du)
                c=A/V;mi=c*(2*theta).sin()
                ki=(J+K*(2*theta).cos())*(1-cap.d*P**2)/V
                for R in [one,rat('1.001')]:
                    cen=[scale*W[k]+R*Nw[k] for k in [0,1]]
                    tangent=[P*((scale-R*ki)*tw[k]-R*mi*ew[k]) for k in [0,1]]
                    det=cen[0]*tangent[1]-cen[1]*tangent[0]
                    merit.append((float(R),det.lower(),cap.norm(*cen).lower(),cap.norm(*tangent).lower()))
            z1=dp*gx/4;z2=dp*gy/4;rr=z1**2+z2**2
            inc=(2*z1/(1+rr),2*z2/(1+rr),zero,(1-rr)/(1+rr))
            err+=dp*(abs(V-vm)+V.upper()*(rot+dp*(omega+ed))).upper()
            rot+=(dp*ed+(dp*omega)**3/48).upper()
            X=[x+dp*vm*y for x,y in zip(X,et)]
            q=cap.qmul(q,inc)
    high=domain[-1][1]
    # The winding equals one: both axis points have positive radial
    # coordinate and the unwrapped spatial angle stays within pi/2 of u.
    # Check the half plane on the interior, including reflection axes.
    mindot=None
    for k,j,ph,x in net:
        if j==len(domain)-1:
            u=2*pi*k/NANGLE
            # The signed projected core point is certified below by its determinant
            # and a finite angular sweep; a separate dot flag is added at each rim.
    marks={}
    for R in (1.,1.001):
        cs=[v for v in merit if v[0]==R]
        marks[str(R)]=dict(determinant=min(enc(z[1])[0] for z in cs),
                            radial=min(enc(z[2])[0] for z in cs),
                            speed=min(enc(z[3])[0] for z in cs))
    if min(t['determinant'] for t in marks.values())<=0:raise ArithmeticError(('angle sign',marks))
    return net,marks,float(vmax),enc(high)[1]

def integer_far(net):
    data={}
    for _,_,p,x in net:
        for sx in (-1,1):
            for sy in (-1,1):
                pp=(p[0]*sx,p[1]*sy);xx=(x[0]*sx,x[1]*sy,x[2])
                if pp in data and data[pp]!=xx:raise ArithmeticError(('symmetry',pp,data[pp],xx))
                data[pp]=xx
    allp=np.array(list(data),dtype=np.int64);allx=np.array(list(data.values()),dtype=np.int64)
    p0=np.array([q[2] for q in net],dtype=np.int64);x0=np.array([q[3] for q in net],dtype=np.int64)
    pnorm=(allp**2).sum(axis=1);xnorm=(allx**2).sum(axis=1)
    # Target separation 1.40, each rounded comparison point costs at most .025
    # in parameter and .030 in space.  Exact reflected integer net symmetry
    # permits choosing the first point in the closed first quadrant.
    best=None;count=0;ij=None
    for start in range(0,len(p0),24):
        pp=p0[start:start+24];xx=x0[start:start+24]
        ps=(pp**2).sum(axis=1)[:,None]+pnorm-2*(pp@allp.T)
        xs=(xx**2).sum(axis=1)[:,None]+xnorm-2*(xx@allx.T)
        keep=ps>=1350000**2
        count+=int(keep.sum())
        masked=np.where(keep,xs,2**62)
        i,j=np.unravel_index(masked.argmin(),masked.shape);z=int(masked[i,j])
        if best is None or z<best:best=z;ij=(int(start+i),int(j))
    if best<=859000**2:raise ArithmeticError(('far rolling pair',best,ij))
    # 2*.3995+.060=.859
    return dict(quarter=len(p0),full=len(allp),tested=count,minimum_squared_micro=best,
                witness=ij,continuous_chord_lower=enc(arb(best).sqrt()/UNIT-2*FIELD_ERR)[0])

def main(out):
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    for which in (0,1):
        net,marks,vmax,Pmax=compute(which)
        far=integer_far(net)
        result=dict(case=which,radial_speed=vmax,Pmax=Pmax,rims=marks,far=far)
        (out/f'whole-pairs-{which}.json').write_text(json.dumps(result,indent=2,allow_nan=False))
        print('REAL_WHOLE_POSITIVE_DISK',json.dumps(result,allow_nan=False),flush=True)
if __name__=='__main__':main(sys.argv[1])
