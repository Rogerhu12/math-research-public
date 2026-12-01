"""Directed cell bounds for the physical height and radius images of active R436 outer charts."""
import argparse
import functools
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

def mod(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
F=mod('3f95_strong_waist_rich_revolution_gram')
M=mod('3f95_strong_waist_rich_curved_rotational_discriminant')
S,T,I,C=F.S,F.T,F.I,F.C
M.C=C;M.S=S;M.T=T;M.I=I
R=mod('3f95_strong_waist_rich_projective_graph_family')
dot=S.dot
def co(q):return C.rat(Q(q))
def hull(a,b):return I(np.minimum(a.l,b.l),np.maximum(a.h,b.h))
def clamp(a,l,h):return I(np.clip(a.l,l,h),np.clip(a.h,l,h))
def masked(a,on,possible):
    return I(np.where(on,a.l,np.where(possible,np.minimum(a.l,0),0)),np.where(on,a.h,np.where(possible,np.maximum(a.h,0),0)))

class Jet:
    # All vector components use a Cartesian basis held fixed at the point of evaluation.
    def __init__(self,q):self.q=q
    @staticmethod
    def fixed(v):
        v=v if isinstance(v,I) else I(v)
        return Jet((v,I(0),I(0),I(0),I(0),I(0)))
    def __add__(self,b):
        if not isinstance(b,Jet):b=Jet.fixed(b)
        return Jet(tuple(a+z for a,z in zip(self.q,b.q)))
    __radd__=__add__
    def __neg__(self):return Jet(tuple(-a for a in self.q))
    def __sub__(self,b):return self+(-b)
    def __mul__(self,b):
        if not isinstance(b,Jet):return Jet(tuple(a*b for a in self.q))
        a,r,t,rr,rt,tt=self.q;b,s,u,ss,su,uu=b.q
        return Jet((a*b,r*b+a*s,t*b+a*u,rr*b+2*r*s+a*ss,rt*b+r*u+t*s+a*su,tt*b+2*t*u+a*uu))
    __rmul__=__mul__
    def compose(self,b,d,dd):
        _,r,t,rr,rt,tt=self.q
        return Jet((b,d*r,d*t,dd*r.square()+d*rr,dd*r*t+d*rt,dd*t.square()+d*tt))
    def inv(self):
        a=self.q[0];v=I(1)/a
        return self.compose(v,-v.square(),2*v*v.square())
    def sqrt(self):
        v=self.q[0].sqrt();d=I(.5)/v
        return self.compose(v,d,-d/(2*self.q[0]))

def heval(poly,x):
    y=I(0)
    for a in reversed(poly):y=y*x+a
    return y

def derive(a):return [i*b for i,b in enumerate(a) if i]
def polyjet(j,poly,lo,hi):
    z=j.q[0];x=clamp(z,lo,hi);on=(z.l>=lo)&(z.h<=hi);possible=(z.l<=hi)&(z.h>=lo)
    return j.compose(heval(poly,x),masked(heval(derive(poly),x),on,possible),masked(heval(derive(derive(poly)),x),on,possible))

def step(j,l,h):
    return polyjet((j-l)*(I(1)/(h-l)),[0,0,0,10,-15,6],0.,1.)

def compact(j,center,width,amp):
    # Even pair comprises two disjoint compactly supported ordinary polynomials.
    acc=Jet.fixed(0)
    for sign in (1,-1):
        z=(j*sign-center)*(I(1)/width)
        a=z.q[0];possible=(a.l<1)&(a.h>-1)
        if not np.any(possible):continue
        # The polynomial is zero at ±1; value intervals on outside boxes therefore include zero.
        t=clamp(a,-1.,1.);base=I(1)-t.square()
        base=I(np.maximum(base.l,0),np.maximum(base.h,0))
        b3=S.powi(base,3);b4=b3*base
        sure=(a.l>=-1)&(a.h<=1)
        acc=acc+z.compose(b4*base,masked(-10*t*b4,sure,possible),masked(10*b3*(9*t.square()-1),sure,possible))*(-amp)
    return acc

def affine_blend(p,q,t0,t1):
    out=[Q(0)]*(max(len(p),len(q))+1)
    for i in range(len(out)-1):
        a=p[i] if i<len(p) else Q(0);b=q[i] if i<len(q) else Q(0)
        out[i]+=a+(b-a)*t0;out[i+1]+=(b-a)*t1
    return out

class Spline:
    def __init__(self,raw,side):
        c=np.pad(raw['c'][side],((3,3),(0,0)))
        self.k=list(map(int,raw['ks']))
        self.edges=np.linspace(float(raw['left']),float(raw['right']),int(raw['spans'])+1)
        knots=[Q(float(x)) for x in np.r_[[self.edges[0]]*5,self.edges,[self.edges[-1]]*5]]
        self.rows=[]
        for i,(a,b) in enumerate(zip(knots[5:-6],knots[6:-5])):
            # Represent every de Boor control as a rational polynomial of t=(rho-mid)/width in [-1/2,1/2].
            p=[[[Q(float(v))] for v in row] for row in c[i:i+6]]
            for level in range(1,6):
                for k in range(5,level-1,-1):
                    left=i+k;den=knots[left+6-level]-knots[left]
                    t0=((a+b)/2-knots[left])/den;t1=(b-a)/den
                    p[k]=[affine_blend(v,w,t0,t1) for v,w in zip(p[k-1],p[k])]
            self.rows.append([[[co(v/(b-a)**d) for v in poly] for d,poly in enumerate((q,derive(q),derive(derive(q))))] for q in p[5]])
    def values(self,r):
        rl,rh=np.broadcast_arrays(r.l,r.h)
        res=np.full((len(self.k),3,2)+rl.shape,np.inf)
        res[:,:,1]=-np.inf
        ext=(rl<=self.edges[0])|(rh>=self.edges[-1])
        res[:,:,:,ext]=0.
        for i,(a,b) in enumerate(zip(self.edges,self.edges[1:])):
            use=(rl<=b)&(rh>=a)
            if not use.any():continue
            w=I(b)-I(a)
            t=(I(np.maximum(rl[use],a),np.minimum(rh[use],b))-I(a))/w-.5
            for k,polys in enumerate(self.rows[i]):
                for d,coeff in enumerate(polys):
                    val=heval(coeff,t);res[k,d,0][use]=np.minimum(res[k,d,0][use],val.l);res[k,d,1][use]=np.maximum(res[k,d,1][use],val.h)
        if not np.isfinite(res).all():raise ValueError('uncovered radial height evaluation')
        return [[I(a[0],a[1]) for a in p] for p in res]

def transform(spl,ray,phys,extra,upper,angle,cut=False,correction=False):
    cn,sn,ct,st=angle;ep=co(S.eps)
    r,rv,rvv,z,zv,zvv,B,Bv,Bvv,H,Hv,Hvv=phys
    rows=[(r-3*ep*B*cn,ep*B*sn,z+ep*H*cn),(rv-3*ep*Bv*cn,ep*Bv*sn,zv+ep*Hv*cn),(8*ep*B*sn,r,-3*ep*H*sn),
          (rvv-3*ep*Bvv*cn,ep*Bvv*sn,zvv+ep*Hvv*cn),(8*ep*Bv*sn,rv,-3*ep*Hv*sn),(24*ep*B*cn-r,8*ep*B*sn,-9*ep*H*cn)]
    x,y,z=[Jet(tuple(a[k]+b[k] for a,b in zip(rows,extra))) for k in range(3)]
    vertical=Jet.fixed(0)
    rho=(x*x+y*y).sqrt();ri=rho.inv()
    h=spl[not upper]
    if np.any((rho.q[0].l<h.edges[-1])&(rho.q[0].h>h.edges[0])):
        if np.any(z.q[0].l<=.5) if upper else np.any(z.q[0].h>=-.5):
            raise ValueError('height split is not separated from the relevant sheet on this cell')
        terms=h.values(rho.q[0]);e=(x*ct-y*st)*ri;f=(x*st+y*ct)*ri
        a=Jet.fixed(1);b=Jet.fixed(0);powers=[(a,b)]
        for k in range(max(map(abs,h.k))):
            a,b=a*e-b*f,a*f+b*e;powers.append((a,b))
        for k,vals in zip(h.k,terms):vertical=vertical+rho.compose(*vals)*powers[abs(k)][int(k<0)]
        z=z+vertical
    center,width,amp,left,right=map(I,ray)
    s=z*ri
    q=compact(s,center,width,amp)
    delta=Jet.fixed(0)
    if max(abs(q.q[0].l).max(),abs(q.q[0].h).max())>0:
        ell=rho*step(rho,left,right)*q
        delta=-ell*(1+ell).inv()
    if correction:return x*delta,y*delta,vertical+z*delta
    x=x+x*delta;y=y+y*delta;z=z+z*delta
    if cut:return x,y,z
    P,V,U,A,B,D=list(zip(x.q,y.q,z.q))
    n=S.cross(U,V) if upper else S.cross(V,U)
    l,m,nn=[S.dot(n,t) for t in (A,B,D)]
    det=l*nn-m.square()
    return nn.l,(det.l)

def main():
    p=argparse.ArgumentParser()
    for k in ('position','reference','overlay','height','ray','report'):p.add_argument(k,type=Path)
    p.add_argument('--rad',type=int,default=512);p.add_argument('--angles',type=int,nargs='+',default=[256,512,1024])
    p.add_argument('--arc',type=int,default=8192);p.add_argument('--range',nargs=2,default=['0','1'])
    o=p.parse_args()
    actual=R.load_family(o.position,o.reference,o.overlay,o.height,o.ray)
    T.Arc=functools.lru_cache(maxsize=1)(T.Arc)
    f=F.Family(o.position,o.reference,o.overlay,o.arc);metric=M.Metric(o.reference,o.arc)
    with np.load(o.height,allow_pickle=False) as z:spl=[Spline(z,j) for j in (0,1)]
    with np.load(o.ray,allow_pickle=False) as z:ray=z['coefficients']
    a,b=map(Q,o.range)
    if not 0<=a<b<=1:raise ValueError('range outside both physical walls')
    pts=sorted(x for x in {a,b,S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4),*(Q(i,o.rad) for i in range(o.rad+1))} if a<=x<=b)
    rows=[(upper,half,l,r) for upper in (True,False) for half in (0,1) for l,r in zip(pts,pts[1:])]
    paid=Q(0);best=None;history=[]
    for n in o.angles:
        nxt=[];neg=0;full=0
        for half in (0,1):
            theta=[S.D.trig_table(n,k,w)*((-1)**(k*half)) for k,w in ((3,True),(3,False),(1,True),(1,False))]
            tab=[T.angle_table(n,z.ks,half,0) for z in (f.orig,f.corr)]
            for upper in (True,False):
                for early in (True,False):
                    ss=[(l,r) for u,h,l,r in rows if (u,h,r<=S.d)==(upper,half,early)]
                    for i in range(0,len(ss),4):
                        sub=ss[i:i+4]
                        _,cur,_,_=metric.evaluate(upper,sub)
                        active=[]
                        for k,(l,r) in enumerate(sub):
                            if cur.h[k,0]<=0:paid+=r-l;neg+=1
                            else:active.append((l,r))
                        if not active:continue
                        ph=C.parts(metric.root,active,upper,False,early)
                        extra=f.jet(active,ph,upper,False,*tab)
                        nn,det=transform(spl,ray,ph,extra,upper,theta)
                        for k,(l,r) in enumerate(active):
                            v=[float(np.min(nn[k])),float(np.min(det[k]))]
                            if min(v)>0:
                                full+=1;paid+=r-l
                                best=v if best is None else [min(x,y) for x,y in zip(best,v)]
                            else:nxt.extend([(upper,half,l,(l+r)/2),(upper,half,(l+r)/2,r)])
        if paid+sum((r-l for _,_,l,r in nxt),Q(0))!=4*(b-a):raise ValueError('lost active cells')
        history.append(dict(angles=n,rows=len(rows),nonpositive_target=neg,signed=full,remaining=len(nxt),paid=str(paid),bounds=best))
        print(json.dumps(history[-1]),flush=True)
        rows=nxt
        if not rows:break
    result=dict(physical=actual.physical,target=actual.original.metric_id,source=F.sha(__file__),whole=not rows,range=[str(a),str(b)],history=history,
        unresolved=[[u,h,str(l),str(r)] for u,h,l,r in rows])
    o.report.write_text(json.dumps(result))
if __name__=='__main__':main()
