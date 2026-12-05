"""Certify the complete annular material diffeomorphism for a saved nonzero physical companion."""
import argparse,hashlib,json
from pathlib import Path
from bisect import bisect_right
from fractions import Fraction as Q
import numpy as np
from c9e73f4a_material_interval import (I,iv,pair,items,hull,reduce_sum,power,rjet,
    ExactPieces,NotAKnot,gate,Trigonometry,sumjets,prodjets)
from c9e73f4a_mobile_embedding import inputs,Spline
from c9e73f4a_refined_packet import read,HARD,cubic
from c9e73f4a_transport_parent import reopen
from c9e73f4a_transport_solve import STATE,FROZEN,MATERIAL,Companion,fg
from c9e73f4a_true_core_joint import Shoulder
from c9e73f4a_repaired_audit import REPAIRED,CARRIER,META

def asq(a):return np.vectorize(Q,otypes=[object])(np.asarray(a))
def padded(x,count,left=0):
    n=x.lo.shape[-1];shape=x.lo.shape[:-1]+(count,)
    a=np.zeros(shape);b=a.copy();a[...,left:left+n]=x.lo;b[...,left:left+n]=x.hi
    return I(a,b)
def zerojet():return (I(0.),I(0.),I(0.))

class Radial:
    def __init__(self,state,z):
        self.q=q=list(map(Q,state['shape_knots']));n=len(q)-4;nm=state['shape_modes']+1
        g=np.array(state['shape_knots']);sc=np.minimum(1.,((g[4:]-g[:-4])[3:-3]/.035)**2)
        C=np.full((n,nm),Q(0),object);C[3:-3]=asq(sc)[:,None]*z[:-3].reshape(n-6,nm)
        self.F=ExactPieces.from_spline(Spline(q,C));h=Q(.0009);self.fix=[]
        self.cuts=list(q);fc=asq(state['patch_fourier'])
        for j,(center,ratio) in enumerate(zip((1/35,22/35,3/35),(4,16,6))):
            c,w=Q(center),Q(.0009*ratio);k=[c+x for x in (-w,-h,0,h,w)]
            def make(c,w):
                def segment(l,r):
                    def D(s):return cubic(l,r,c-s,Q(1,2))+cubic(l,r,c+s,Q(1,2))-cubic(l,r,c,1)
                    return D(h)-(h/w)**2*D(w)
                return segment
            self.fix.append((ExactPieces(k,make(c,w)),iv(z[-3+j]*fc[j])));self.cuts+=k
        self.edges=sorted(set(self.cuts))
    def jets(self,A,B,trig):
        if B<=self.q[0]:return zerojet()
        f,d=self.F.get(A,B);y=trig.eval(f,d,2*np.arange(f.lo.size),False)
        for fixed,ang in self.fix:
            if B<=fixed.edges[0] or A>=fixed.edges[-1]:continue
            p,dp=fixed.get(A,B)
            z=trig.eval(ang*p,ang*dp,2*np.arange(ang.lo.size),False)
            y=sumjets(y,z)
        return y

class Native:
    def __init__(self,z,N):
        s,raw,mult,_,_,_=inputs(z.source,z.warm);d=read(z.state,z.state_sha);d0=read(z.anchor,STATE)
        self.L=Q(d['meridian_scale']);self.w=Q(d['collar_native']);self.H=Q(d['return_native'])
        if d['base']!=d0['base'] or d['warm']!=d0['warm'] or d['guide']!=MATERIAL:raise ValueError('different actual native world')
        m=read(z.carrier,CARRIER);meta=read(z.metadata,META);guide=read(z.guide,MATERIAL);froz=read(z.frozen,FROZEN)
        if (m['anchor'],m['frozen'],m['original_guide'],m['mix'])!=(STATE,FROZEN,MATERIAL,1.) or meta['material_transport_sha256']!=CARRIER:raise ValueError('different carrier')
        if not(d['patch_fourier']==d0['patch_fourier'] and d['shape_knots']==d0['shape_knots'] and d['shape_modes']==d0['shape_modes']):raise ValueError('different anchor basis')
        g,ch,c,_,_,_=reopen(z.source,z.warm,z.collar,z.state,z.state_sha,z.guide,z.harmonic)
        target=c[ch.nv+ch.nq:].tolist()
        if froz['coordinates_and_fixed_metric'][-len(target):]!=target:raise ValueError('different frozen metric')
        if guide['mobile'] or guide['core']!=0.:raise ValueError('unexpected guide convention')
        self.trig=tr=Trigonometry(N,128);self.N=N
        old=Shoulder(g.base,d0['shape_modes'],np.unique(d0['shape_knots']),d0['shape'])
        ch.transport=Companion(old,m['t'],m['coefficients']);ch.transport_mix=1.
        self.float_model=(g,ch,c)
        self.gu=NotAKnot(guide['radial_stations'],guide['spline_values']);self.comp=NotAKnot(m['t'],m['coefficients'])
        self.terminal=[]
        for j in (0,-1):
            x=self.gu.edges[j];v,vt=self.gu.get(x,x);self.terminal.append((v,vt,self.gu.M[j]))
        nw=self.gu.y.lo.shape[-1];self.k=2*np.arange(nw)
        for p in (ch.V.base.base,ch.Q.base.base):
            if not np.array_equal(p.t,d['material_knots']):raise ValueError('basis knot mismatch')
        def mat(p,v,n):
            # Freeze actual binary64 basis coefficients, then contract them as exact reals.
            C=asq(p.c)@asq(v).reshape(p.c.shape[1],n)
            return ExactPieces.from_spline(Spline(p.t,C))
        self.corr=[mat(ch.V.base.base,c[:ch.nv],len(ch.k)),mat(ch.Q.base.base,c[ch.nv:ch.nv+ch.nq],len(ch.k)-1)]
        self.trace=[]
        for j,h in enumerate(self.corr):
            v,vt=h.get(Q(0),Q(0));u=padded(vt if j==0 else v,nw,j)
            self.trace.append(u+self.terminal[0][1 if j==0 else 0][j])
        Z=asq(d['shape']);self.factor=Radial(d,Z);self.delta=Radial(d,Z-asq(d0['shape']))
        self.raw=ExactPieces.from_spline(raw);self.mult=ExactPieces.from_spline(mult)
        data=read(z.collar,HARD)['pieces'];self.pcs=[]
        for block in data:
            a,b=Q(block['left']),Q(block['right']);v=asq(block['coefficients']);self.pcs.append((a,b,iv(v[:,0])))
        if self.pcs[0][1]!=self.w or self.pcs[-1][1]!=self.H:raise ValueError('core boundary')
        first=asq(data[0]['coefficients'])[0];k=np.arange(first.shape[1]);j0=iv(np.zeros(len(k)))
        gy=tr.eval(iv(first[1]),j0,k,True)[2];gz=tr.eval(iv(first[2]),j0,k,False)[2]
        self.speed2=gy.square()+gz.square()
        if self.speed2.lo.min()<=0:raise ArithmeticError('waist speed gap')
        # Enclose the actual r=length/(2pi) directly again from density boxes.
        # The separately proved sharp narrow true-arc result is not needed here.
        speed=self.speed2.sqrt();r=reduce_sum(speed,0)*iv(Q(1,N));self.r=r
        self.arc_d=speed*r.inv()-1
        step=pair(Q(3141592653589793,10**15),Q(3141592653589794,10**15))*iv(Q(1,2*N))
        def integral(v):
            x=I(0.);out=[]
            for i in range(N):
                out.append(x+v[i]*I(0.,float(step.hi)));x=x+step*v[i]
            return out
        f=integral(self.arc_d);h=integral(-self.arc_d[::-1])[::-1]
        self.arc=I(np.maximum([v.lo for v in f],[v.lo for v in h]),np.minimum([v.hi for v in f],[v.hi for v in h]))
        if np.any(self.arc.lo>self.arc.hi):raise ArithmeticError('empty true arc enclosure')
        self.cuts=sorted(set([0,1,self.w,4*self.w,Q(.09),Q(.17),
            *self.gu.edges,*self.comp.edges,*self.corr[0].edges,*self.factor.edges,*self.raw.edges,*self.mult.edges,
            *[b for _,b,_ in self.pcs],*[v for h in (.18,.045,.0035) for v in (Q(h),1-Q(h))]]))
        self.cuts=list(map(Q,self.cuts))
    def guide(self,l,r):
        A,D=self.gu.get(l,r);ret=[]
        w=Q(.09);x=pair(l,r)
        if l>=w:chi=dt=I(0.)
        else:
            y=x*iv(1/w);b=1-y*y;chi=power(b,3);dt=-6*y*b*b*iv(1/w)
        gr,dg=gate(l,r,self.w,4*self.w);g=1-gr;dg=-dg
        for j in (0,1):
            a,d=A[j],D[j]
            for q,side,jets in ((Q(0),1,self.terminal[0]),(Q(1),-1,self.terminal[1])):
                e=x-iv(q)
                for n in ((0,1,2) if q==1 else ((0,2) if j==0 else (1,))):
                    width=Q((.18,.045,.0035)[n]);L,R=(l-q,r-q) if side==1 else (q-r,q-l)
                    c,dc=gate(L,R,Q(0),width);dc=dc*side
                    t=jets[n][j]*(.5 if n==2 else 1.);v=power(e,n)*t
                    a=a-c*v;d=d-dc*v
                    if n:d=d-c*(n*power(e,n-1))*t
            v,dtv=self.corr[j].get(l,r);a=a+padded(v,len(self.k),j);d=d+padded(dtv,len(self.k),j)
            if j==0:f,df=x*chi,chi+x*dt
            else:f,df=chi,dt
            p=a-f*self.trace[j];dp=d-df*self.trace[j]
            ret.append(self.trig.eval(g*p,dg*p+g*dp,self.k,bool(j)))
        return ret
    def X(self,l,r):
        if r<=self.H:
            a,b,p=next((a,b,p) for a,b,p in self.pcs if a<=l<=r<=b)
            v,d=rjet(p,a,b,l,r);return self.trig.eval(v,d,np.arange(v.lo.size),False)
        a,da=self.raw.get(l,r);b,db=self.mult.get(l,r)
        q=self.trig.eval(a[0],da[0],np.arange(a.lo.shape[1]),False)
        p=self.trig.eval(b,db,2*np.arange(b.lo.size),False)
        return prodjets(q,p)
    def fields(self,l,r):
        x=pair(l,r);v,q=self.guide(l,r);C,D=self.comp.get(l,r);delta=self.delta.jets(l,r,self.trig)
        for j,out in enumerate((v,q)):
            old=self.trig.eval(C[j],D[j],2*np.arange(C.lo.shape[1]),bool(j))
            z=sumjets(out,prodjets(old,delta))
            if j==0:v=z
            else:q=z
        w,d=gate(l,r,self.w,Q(.17));lat=x+v[0];theta=w*self.arc+q[0]
        vt=1+v[1];vu=v[2];qt=d*self.arc+q[1];qu=1+w*self.arc_d+q[2]
        if l<Q(.17):
            raw=self.X(l,r);f=self.factor.jets(l,r,self.trig);F=(1+f[0],f[1],f[2])
            X,Xt,Xu=prodjets(raw,F);s=iv(1/self.L)
            lat=lat+w*(X*s-x);vt=vt+d*(X*s-x)+w*(Xt*s-1);vu=vu+w*Xu*s
        return lat,vt,vu,theta,qt,qu
    def point_probe(self):
        g,ch,c=self.float_model;idx=np.unique(np.linspace(0,self.N-1,12).astype(int))
        u=(idx+.37)*np.pi/(2*self.N);excess=0.;cases=0
        for fraction in (.00000007,.000000309,.000000741,.000237,.0116,.0431,.08671,.09620454545454546,.1567,.2535,.5111,.8547,.9512,.9987):
            t=Q(fraction);values=self.fields(t,t);true=fg.Bank(g,ch,np.array([fraction]),u).fields(c)
            for j,(z,f) in enumerate(zip(values,true)):
                y=f-u if j==3 else f
                lo=np.broadcast_to(z.lo,(self.N,))[idx];hi=np.broadcast_to(z.hi,(self.N,))[idx]
                excess=max(excess,float(np.max(np.maximum(lo-y,y-hi))))
            cases+=len(idx)
        if excess>5.e-12:raise ArithmeticError(('native bank escapes the point enclosure',excess))
        return dict(native_stations=cases,fields_compared=6,maximum_roundoff_excess=excess)
    def evaluate(self,l,r):
        _,vt,vu,_,qt,qu=self.fields(l,r);det=vt*qu-vu*qt
        return [float(z.lo.min()) for z in (vt,qu,det)]
    def prove(self):
        mins=[np.inf]*3;leaves=count=deep=0
        def visit(l,r,depth):
            nonlocal count,leaves,deep
            count+=1;deep=max(deep,depth)
            values=self.evaluate(l,r)
            if not np.isfinite(values).all():raise ArithmeticError('nonfinite chart box')
            if min(values)>0:
                leaves+=1
                for i,v in enumerate(values):mins[i]=min(mins[i],v)
            elif depth<10:
                m=(l+r)/2;visit(l,m,depth+1);visit(m,r,depth+1)
            else:raise ArithmeticError(('unclosed chart at',str(l),str(r),values))
        for l,r in zip(self.cuts,self.cuts[1:]):visit(l,r,0)
        return dict(independent_probe=self.point_probe(),radial_parent_pieces=len(self.cuts)-1,angular=self.N,radial_boxes=count,radial_leaves=leaves,depth=deep,
                    lower_latitude_derivative=mins[0],lower_angle_derivative=mins[1],lower_jacobian=mins[2],
                    lower_waist_speed_squared=float(self.speed2.lo.min()),waist_radius_quadrature=[float(self.r.lo),float(self.r.hi)],
                    guide_second_residual_bound=self.gu.error,carrier_second_residual_bound=self.comp.error,
                    scipy_piece_jet_error_per_fourier_coefficient=dict(guide=self.gu.piece_error,carrier=self.comp.piece_error))
def options():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','warm','collar','state','anchor','frozen','guide','harmonic','carrier','metadata'):p.add_argument(k,type=Path)
    p.add_argument('--state-sha',default=REPAIRED);p.add_argument('--angular',type=int,default=256);return p.parse_args()
if __name__=='__main__':
    z=options();print(json.dumps(dict(state=z.state_sha,frozen=FROZEN,carrier=CARRIER,**Native(z,z.angular).prove())),flush=True)
