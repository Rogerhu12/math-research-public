#!/usr/bin/env python3
"""Exact-form interval Taylor evaluator for the complete Run158 shoulder.

This is a different arithmetic backend for the same original analytic field.
Every stored Cartesian coefficient participates. Finite polynomial model
remainders retain, rather than delete, all original high-degree terms.
"""
from __future__ import annotations
from collections import OrderedDict
from fractions import Fraction
import math
import numpy as np
from run158_certificate_arithmetic import (
    I,TM,Spec,RangeFailure,imatmul,idot,positive_sum_up,positive_product_up,
    up,as_i,iexp,rational_sin_cos,tsincos,tatan,tatan_small,tpower,
    tsqrt,tinv,texp,tdot,tcross,tmatmul,tdet2,
)

ORIGINAL_SOURCE_COMMIT="e60877cbff16c65cc24cad2903319a8ec06de575"
ORIGINAL_PYTHON_FILES={
 "run158_spindle_geometry.py":{"bytes":23003,"sha256":"ef57246d599a3d268fd21537b04c68ec1968d57bdcc209e5f061e5cbf03f2739"},
 "run158_spindle_solver.py":{"bytes":23548,"sha256":"185bd23d96919fcb20179b54f0b7d660c6f34f1663169a7ecddafab7a1c0a3e7"},
 "run158_spindle_audit.py":{"bytes":44142,"sha256":"3c57e844e9cf513e5a2408e48c2b23121328cf89c630edb0f9a305967243c1db"},
}
ELLIPTIC_TERMS=256
RADIUS=Fraction(13,50)
WORLD_RADIUS=Fraction(13,10)
GRAM_EPSILON=Fraction(1,1000000)

def ppad(p,n):
    lo=np.zeros(n);hi=lo.copy()
    lo[:len(p.lo)]=p.lo;hi[:len(p.hi)]=p.hi
    return I(lo,hi)

def padd(a,b):
    n=max(len(a.lo),len(b.lo))
    return ppad(a,n)+ppad(b,n)

def pscale(a,s):return a*as_i(s)

def pmul(a,b):
    lo=np.zeros(len(a.lo)+len(b.lo)-1);hi=lo.copy()
    for k in range(len(lo)):
        first=max(0,k-len(b.lo)+1);last=min(k,len(a.lo)-1)
        ii=np.arange(first,last+1);jj=k-ii
        z=idot(a[ii],b[jj]);lo[k]=z.lo;hi[k]=z.hi
    return I(lo,hi)

def pconst(x):
    z=as_i(x).scalar();return I(np.array([float(z.lo)]),np.array([float(z.hi)]))

def model_from_polynomial(spec,coeff,axis):
    lo=np.zeros(spec.n);hi=lo.copy()
    for k in range(min(spec.p+1,len(coeff.lo))):
        idx=tuple(k if j==axis else 0 for j in range(spec.d))
        at=spec.pos[idx];lo[at]=coeff.lo[k];hi[at]=coeff.hi[k]
    tail=0. if len(coeff.lo)<=spec.p+1 else float(positive_sum_up(coeff.magnitude()[spec.p+1:]))
    return TM(spec,I(lo,hi),I.symmetric(tail))

def _table(coefficients,p,full_bounds):
    n=len(coefficients);lo=np.zeros((n,p+1));hi=lo.copy()
    tail=np.zeros(n);poly=np.zeros(n)
    for j,c in enumerate(coefficients):
        m=min(p+1,len(c.lo));lo[j,:m]=c.lo[:m];hi[j,:m]=c.hi[:m]
        tail[j]=0. if len(c.lo)<=p+1 else positive_sum_up(c.magnitude()[p+1:])
        poly[j]=positive_sum_up(np.maximum(np.abs(lo[j]),np.abs(hi[j])))
    return {"coeff":I(lo,hi),"tail":tail,"poly":poly,
            "full":np.asarray(full_bounds,dtype=float)}

def _model_table(models,full_bounds):
    p=models[0].s.p
    co=[];tail=[];poly=[]
    for m in models:
        co.append(m.c);tail.append(float(m.e.magnitude()))
        poly.append(float(m.polynomial_range().magnitude()))
    lo=np.stack([v.lo for v in co]);hi=np.stack([v.hi for v in co])
    return {"coeff":I(lo,hi),"tail":np.asarray(tail),"poly":np.asarray(poly),
            "full":np.asarray(full_bounds,dtype=float)}

def radial_tables(center,half,nr,p):
    """Full local polynomial coefficients, including all declared radial modes."""
    u=I.point(np.array([center,half]));one=pconst(1)
    x=padd(pscale(u,2),pconst(-1))
    zero=pconst(0)
    cheb=[one,x];dcheb=[zero,pconst(2)];ddcheb=[zero,zero]
    for j in range(2,nr+2):
        cheb.append(padd(pscale(pmul(x,cheb[-1]),2),pscale(cheb[-2],-1)))
        dcheb.append(padd(padd(pscale(cheb[-2],4),pscale(pmul(x,dcheb[-1]),2)),pscale(dcheb[-2],-1)))
        ddcheb.append(padd(padd(pscale(dcheb[-2],8),pscale(pmul(x,ddcheb[-1]),2)),pscale(ddcheb[-2],-1)))
    u2=pmul(u,u);u3=pmul(u2,u);om=padd(one,pscale(u,-1))
    plus=[[],[],[]];minus=[[],[],[]];boundsp=[[],[],[]];boundsm=[[],[],[]]
    for j in range(nr+1):
        ratio=I.rat(3+2*j*j,3+2*(j+1)**2)
        vs=[padd(arr[j],pscale(arr[j+1],-ratio)) for arr in (cheb,dcheb,ddcheb)]
        r0=pmul(u3,vs[0])
        r1=padd(pscale(pmul(u2,vs[0]),3),pmul(u3,vs[1]))
        r2=padd(padd(pscale(pmul(u,vs[0]),6),pscale(pmul(u2,vs[1]),6)),pmul(u3,vs[2]))
        rr=(r0,r1,r2)
        mm=(pmul(om,r0),padd(pmul(om,r1),pscale(r0,-1)),
            padd(pmul(om,r2),pscale(r1,-2)))
        v0=1+ratio
        v1=2*(I.rat(j*j)+ratio*I.rat((j+1)**2))
        v2=I.rat(4,3)*(I.rat(j*j*(j*j-1))+ratio*I.rat((j+1)**2*((j+1)**2-1)))
        bp=(v0,3*v0+v1,6*v0+6*v1+v2)
        bm=(bp[0],bp[1]+bp[0],bp[2]+2*bp[1])
        for k in range(3):
            plus[k].append(rr[k]);minus[k].append(mm[k])
            boundsp[k].append(float(bp[k].hi));boundsm[k].append(float(bm[k].hi))
    return {"P":[_table(a,p,b) for a,b in zip(plus,boundsp)],
            "M":[_table(a,p,b) for a,b in zip(minus,boundsm)],
            "P_full":plus,"M_full":minus,"u":u}

def time_table(center,half,nt,p):
    t=I.point(np.array([center,half]));x=padd(pscale(t,2),pconst(-1))
    cheb=[pconst(1),x]
    for j in range(2,nt):cheb.append(padd(pscale(pmul(x,cheb[-1]),2),pscale(cheb[-2],-1)))
    rows=[pconst(1)]
    for j in range(nt):rows.append(pscale(pmul(t,cheb[j]),I.rat(1,4096)))
    return _table(rows,p,[1.]+[float(Fraction(1,4096))]*nt),rows

def angular_tables(center,half,chart,nm,p):
    s=Spec(p,1);z=TM.var(s,0,center,half)
    delta=2*tatan_small((z-center)/(1+center*z))
    cc=Fraction.from_float(float(center))
    basec=I.rat((1-cc*cc).numerator,(1-cc*cc).denominator)/I.rat((1+cc*cc).numerator,(1+cc*cc).denominator)
    bases=I.rat((2*cc).numerator,(2*cc).denominator)/I.rat((1+cc*cc).numerator,(1+cc*cc).denominator)
    cp=I.point(1);sp=I.point(0);cos=[];sin=[]
    for n in range(2*nm+1):
        if n:
            cp,sp=cp*basec-sp*bases,sp*basec+cp*bases
        rotation=(chart*n)%4
        c0,s0=((cp,sp),(-sp,cp),(-cp,-sp),(sp,-cp))[rotation]
        sd,cd=tsincos(n*delta)
        cos.append(c0*cd-s0*sd);sin.append(s0*cd+c0*sd)
    def rows(which,ns,derivative):
        result=[]
        for n in ns:
            if derivative==0:result.append((cos if which=="cos" else sin)[n])
            elif derivative==1:result.append((-n*sin[n]) if which=="cos" else (n*cos[n]))
            else:result.append(-n*n*(cos if which=="cos" else sin)[n])
        return _model_table(result,[float(n**derivative) if derivative or n else 1. for n in ns])
    even=list(range(0,2*nm+1,2));odd=list(range(1,2*nm,2))
    return {"even_cos":[rows("cos",even,j) for j in range(3)],
            "odd_cos":[rows("cos",odd,j) for j in range(3)],
            "odd_sin":[rows("sin",odd,j) for j in range(3)]}

def weighted_sum(coeff,rv,av,tv):
    """A complete nonnegative three-factor sum, including every original term."""
    c=I.point(np.abs(coeff))
    nr,nm,nt=c.lo.shape
    z=imatmul(c.reshape(nr*nm,nt),I.point(np.asarray(tv)[:,None])).reshape(nr,nm)
    z=imatmul(z,I.point(np.asarray(av)[:,None])).reshape(nr)
    return float(idot(z,I.point(np.asarray(rv))).hi)

def separated_model(coeff,rt,at,tt,spec):
    nr,nm,nk=coeff.shape;p1=spec.p+1
    v=imatmul(I.point(coeff).reshape(nr*nm,nk),tt["coeff"]).reshape(nr,nm,p1)
    v=imatmul(v.transpose(0,2,1).reshape(nr*p1,nm),at["coeff"]).reshape(nr,p1,p1)
    v=imatmul(v.transpose(1,2,0).reshape(p1*p1,nr),rt["coeff"]).reshape(p1,p1,p1).transpose(2,1,0)
    lo=np.zeros(spec.n);hi=lo.copy();kept=np.zeros((p1,p1,p1),dtype=bool)
    for k,a in enumerate(spec.idx):
        lo[k]=v.lo[a];hi[k]=v.hi[a];kept[a]=True
    omitted=float(positive_sum_up(v.magnitude()[~kept]))
    e1=weighted_sum(coeff,rt["tail"],at["full"],tt["full"])
    e2=weighted_sum(coeff,rt["poly"],at["tail"],tt["full"])
    e3=weighted_sum(coeff,rt["poly"],at["poly"],tt["tail"])
    error=float(positive_sum_up(np.array([omitted,e1,e2,e3])))
    return TM(spec,I(lo,hi),I.symmetric(error))

def jc(v):
    return [v]+[TM.const(v.s,0.) for _ in range(8)]

def jadd(a,b):return [x+y for x,y in zip(a,b)]
def jscale(a,b):return [x*b for x in a]

def jmul(a,b):
    out=[]
    for i in range(3):
        for j in range(3):
            out.append(sum((a[3*k+l]*b[3*(i-k)+j-l]
                            for k in range(i+1) for l in range(j+1)),TM.const(a[0].s,0.)))
    return out

def jcompose(a,coef):
    h=list(a);h[0]=TM.const(a[0].s,0.)
    power=jc(TM.const(a[0].s,1.));out=jc(coef[0])
    for n in range(1,5):
        power=jmul(power,h);out=jadd(out,jscale(power,coef[n]))
    return out

def jpower(a,p):
    p=Fraction(p);co=[];choose=Fraction(1)
    for n in range(5):
        if n:choose*=Fraction(p-(n-1),n)
        co.append(tpower(a[0],p-n)*choose)
    return jcompose(a,co)

def jsincos(a):
    ss,cc=tsincos(a[0])
    return (jcompose(a,[(ss,cc,-ss,-cc)[n%4]/math.factorial(n) for n in range(5)]),
            jcompose(a,[(cc,-ss,-cc,ss)[n%4]/math.factorial(n) for n in range(5)]))

def jatan(a):
    z=a[0];den=1+z*z;g=[]
    for n in range(4):
        g.append(1/den if n==0 else -(2*z*g[n-1]+(g[n-2] if n>=2 else 0))/den)
    return jcompose(a,[tatan(z)]+[g[n-1]/n for n in range(1,5)])

def upoly_mul(a,b,n):
    return [sum((a[k]*b[j-k] for k in range(j+1)),TM.const(a[0].s,0.)) for j in range(n+1)]

def upoly_power(a,p,n):
    p=Fraction(p);base=a[0];h=list(a);h[0]=TM.const(base.s,0.)
    power=[TM.const(base.s,1.)]+[TM.const(base.s,0.) for _ in range(n)]
    out=[TM.const(base.s,0.) for _ in range(n+1)];choose=Fraction(1)
    for k in range(n+1):
        if k:
            power=upoly_mul(power,h,n);choose*=Fraction(p-(k-1),k)
        scale=tpower(base,p-k)*choose
        out=[x+scale*y for x,y in zip(out,power)]
    return out

def jellipe(z,a):
    v=z[0];zero=TM.const(v.s,0.);aa=a*a
    # Exact recurrence for the rational polynomials d_n(a^2) in R1253 (30).
    ds=[TM.const(v.s,1.),(1-aa)/2]
    for n in range(1,ELLIPTIC_TERMS):
        ds.append(((2*n+1)+(2*n-1)*aa)*ds[-1]/(2*(n+1))
                  -aa*ds[-2]*Fraction(n-1,n+1))
    value=ds[-1]/(2*ELLIPTIC_TERMS+1)
    vv=v*v
    for n in range(ELLIPTIC_TERMS-1,-1,-1):value=value*vv+ds[n]/(2*n+1)
    value=value*v
    zbound=Fraction(457,500)
    tail=zbound**(2*ELLIPTIC_TERMS+3)/((2*ELLIPTIC_TERMS+3)*(1-zbound*zbound))
    value.e=value.e+I.symmetric(float(I.rat(tail.numerator,tail.denominator).hi))
    ep=[1-aa*v*v,-2*aa*v,-aa,zero]
    dp=[1-v*v,-2*v,TM.const(v.s,-1.),zero]
    gg=upoly_mul(upoly_power(ep,Fraction(1,2),3),
                 upoly_power(dp,Fraction(-1,2),3),3)
    return jcompose(z,[value]+[gg[n-1]/n for n in range(1,5)])

def core_anchor(spec,zcenter,zhalf,tcenter,thalf,chart):
    z=TM.var(spec,1,zcenter,zhalf);t=TM.var(spec,2,tcenter,thalf)
    a=TM.const(spec,I.rat(27,40))+t*Fraction(1,4096)
    cq=(1-z*z)/(1+z*z);sq=2*z/(1+z*z)
    cq,sq=((cq,sq),(-sq,cq),(-cq,-sq),(sq,-cq))[chart%4]
    sr,cr=rational_sin_cos(23,20)
    sn=jc(TM.const(spec,sr));cs=jc(TM.const(spec,cr))
    sn[3]=TM.const(spec,cr);sn[6]=TM.const(spec,-sr/2)
    cs[3]=TM.const(spec,-sr);cs[6]=TM.const(spec,-cr/2)
    qs=jc(sq);qc=jc(cq);qs[1]=cq;qs[2]=-sq/2;qc[1]=-sq;qc[2]=-cq/2
    zz=jmul(sn,qs);yy=jmul(sn,qc)
    dd=jpower(jadd(jc(TM.const(spec,1.)),jscale(jmul(zz,zz),-1.)),Fraction(1,2))
    phi=jatan(jmul(yy,jpower(cs,-1)))
    angle=jscale(phi,1/a)
    sina,cosa=jsincos(angle)
    xx=jscale(jmul(dd,cosa),-a)
    yy=jscale(jmul(dd,sina),a)
    zz=jscale(jellipe(zz,a),-1)
    return {(i,j):[arr[3*i+j]*math.factorial(i)*math.factorial(j) for arr in (xx,yy,zz)]
            for i in range(3) for j in range(3)}

def aworld(v):return [-v[0],v[2],-v[1]]

def hermite_models(spec,center,half):
    # Coefficients of the six original Hermite polynomials in x=u/2.
    co=([1,0,0,-10,15,-6],[0,1,0,-6,8,-3],
        [0,0,Fraction(1,2),Fraction(-3,2),Fraction(3,2),Fraction(-1,2)],
        [0,0,0,10,-15,6],[0,0,0,-4,7,-3],
        [0,0,0,Fraction(1,2),-1,Fraction(1,2)])
    xx=I.point(np.array([center/2,half/2]))
    powers=[pconst(1)]
    for _ in range(5):powers.append(pmul(powers[-1],xx))
    rows=[]
    for derivative in range(3):
        row=[]
        for cc in co:
            poly=pconst(0)
            for k in range(derivative,6):
                factor=Fraction(cc[k])*Fraction(math.factorial(k),math.factorial(k-derivative))*Fraction(1,2**derivative)
                poly=padd(poly,pscale(powers[k-derivative],factor))
            row.append(model_from_polynomial(spec,poly,0))
        rows.append(row)
    return rows

def _cache_get(cache,key,builder,limit):
    if key in cache:
        item=cache.pop(key);cache[key]=item;return item
    item=builder();cache[key]=item
    while len(cache)>limit:cache.popitem(last=False)
    return item

def _phase_term(coeff,time):
    nr,nm,nk=coeff.shape
    poly=imatmul(I.point(coeff).reshape(nr*nm,nk),time["coeff"]).reshape(nr,nm,-1)
    absolute=I.point(np.abs(coeff)).reshape(nr*nm,nk)
    full=imatmul(absolute,I.point(time["full"][:,None])).reshape(nr,nm)
    tail=imatmul(absolute,I.point(time["tail"][:,None])).reshape(nr,nm)
    return {"poly":poly,"absolute_full":full,"absolute_tail":tail}

def _angular_term(phase,angular):
    nr,nm,pt=phase["poly"].lo.shape
    poly=imatmul(phase["poly"].transpose(0,2,1).reshape(nr*pt,nm),
                 angular["coeff"]).reshape(nr,pt,-1)
    return {"poly":poly,
            "full":imatmul(phase["absolute_full"],I.point(angular["full"][:,None])).reshape(nr),
            "angular_tail":imatmul(phase["absolute_full"],I.point(angular["tail"][:,None])).reshape(nr),
            "time_tail":imatmul(phase["absolute_tail"],I.point(angular["poly"][:,None])).reshape(nr)}

def _finish_radial(angular,radial,spec):
    nr,pt,pz=angular["poly"].lo.shape
    p1=spec.p+1
    v=imatmul(angular["poly"].transpose(1,2,0).reshape(pt*pz,nr),
               radial["coeff"]).reshape(pt,pz,p1).transpose(2,1,0)
    lo=np.zeros(spec.n);hi=lo.copy();kept=np.zeros((p1,p1,p1),dtype=bool)
    for k,a in enumerate(spec.idx):
        lo[k]=v.lo[a];hi[k]=v.hi[a];kept[a]=True
    omitted=float(positive_sum_up(v.magnitude()[~kept]))
    e1=idot(I.point(radial["tail"]),angular["full"])
    e2=idot(I.point(radial["poly"]),angular["angular_tail"])
    e3=idot(I.point(radial["poly"]),angular["time_tail"])
    error=float(positive_sum_up(np.array([omitted,float(e1.hi),float(e2.hi),float(e3.hi)])))
    return TM(spec,I(lo,hi),I.symmetric(error))

class World:
    """One actual fixed coefficient vector; caches never cross this identity."""
    def __init__(self,stage,fields,degree):
        self.stage=stage;self.fields={k:np.asarray(v,dtype=np.float64).copy() for k,v in fields.items()}
        if stage.name!="F3":raise RangeFailure("this declared certificate consumes the original complete F3 only")
        expected={"metric":(26,),"center":(stage.nt+1,),
                  "world_x":(stage.nr+1,stage.nm+1,stage.nt+1),
                  "world_plus":(stage.nr+1,stage.nm,stage.nt+1),
                  "world_minus":(stage.nr+1,stage.nm,stage.nt+1)}
        if set(self.fields)!=set(expected) or any(self.fields[k].shape!=v for k,v in expected.items()):
            raise RangeFailure("original complete Cartesian layout differs")
        if not all(np.all(np.isfinite(v)) for v in self.fields.values()):
            raise RangeFailure("nonfinite coefficient input")
        self.s=Spec(degree,3)
        self.sr,self.cr=rational_sin_cos(23,20)
        self.W=iexp(I.point(float(self.fields["metric"][0])))
        self.iW=self.W.reciprocal()
        self.radial_cache=OrderedDict();self.time_cache=OrderedDict()
        self.angular_cache=OrderedDict();self.anchor_cache=OrderedDict()
        self.phase_cache=OrderedDict();self.term_cache=OrderedDict()
        x=self.fields["world_x"];plus=self.fields["world_plus"];minus=self.fields["world_minus"]
        m=np.arange(stage.nm+1)[None,:,None]
        sign=np.array([1. if j%2==0 else -1. for j in range(stage.nm)])[None,:,None]
        self.terms={
            "xP":np.where(m%2==1,x,0.),"xM":np.where(m%2==0,x,0.),
            "yP":plus,"yM":minus,"zP":-sign*plus,"zM":sign*minus}
    def _times(self,t0,t1):
        key=(t0,t1)
        def make():
            table,polys=time_table((t0+t1)/2,(t1-t0)/2,self.stage.nt,self.s.p)
            cp=pconst(0)
            for coefficient,poly in zip(self.fields["center"],polys):
                cp=padd(cp,pscale(poly,I.point(coefficient)))
            return table,model_from_polynomial(self.s,cp,2)
        return _cache_get(self.time_cache,key,make,16)
    def _radial(self,u0,u1):
        return _cache_get(self.radial_cache,(u0,u1),
            lambda:radial_tables((u0+u1)/2,(u1-u0)/2,max(self.stage.nr,24),self.s.p),24)
    def _angular(self,z0,z1,chart):
        return _cache_get(self.angular_cache,(z0,z1,chart),
            lambda:angular_tables((z0+z1)/2,(z1-z0)/2,chart,self.stage.nm,self.s.p),32)
    def _anchors(self,z0,z1,t0,t1,chart):
        key=(z0,z1,t0,t1,chart)
        def make():
            lower=core_anchor(self.s,(z0+z1)/2,(z1-z0)/2,(t0+t1)/2,(t1-t0)/2,chart)
            other=core_anchor(self.s,(z0+z1)/2,(z1-z0)/2,(t0+t1)/2,(t1-t0)/2,(chart-1)%4)
            return lower,{k:aworld(v) for k,v in other.items()}
        return _cache_get(self.anchor_cache,key,make,16)
    def _term(self,role,derivative,box,angular,time):
        u0,u1,z0,z1,t0,t1,chart=box
        pk=(role,t0,t1)
        phase=_cache_get(self.phase_cache,pk,lambda:_phase_term(self.terms[role],time),36)
        which="even_cos" if role[0]=="x" else ("odd_cos" if role[0]=="y" else "odd_sin")
        ak=(role,derivative,z0,z1,t0,t1,chart)
        return _cache_get(self.term_cache,ak,lambda:_angular_term(phase,angular[which][derivative]),96)
    def metric(self,box,radial):
        u0,u1=box[:2];u=TM.var(self.s,0,(u0+u1)/2,(u1-u0)/2)
        a1=self.W*self.cr/self.sr
        a2=-(self.W*self.W)/(2*self.sr*self.sr)
        exponent=a1*u+a2*u*u-(a1+2*a2)*(u**4-u**3)
        for j in range(25):
            exponent=exponent+I.point(self.fields["metric"][j+1])*model_from_polynomial(self.s,radial["P_full"][0][j],0)
        f=self.sr*texp(exponent)
        invf=self.sr.reciprocal()*texp(-exponent)
        return f,invf
    def jets(self,box):
        u0,u1,z0,z1,t0,t1,chart=box
        radial=self._radial(u0,u1);time,center=self._times(t0,t1)
        angular=self._angular(z0,z1,chart)
        low,high=self._anchors(z0,z1,t0,t1,chart)
        hs=hermite_models(self.s,(u0+u1)/2,(u1-u0)/2)
        anchors=[]
        for j in range(3):
            l=list(low[0,j]);h=list(high[0,j])
            if j==0:l[0]=l[0]-center;h[0]=h[0]+center
            anchors.append((l,[2*self.W*v for v in low[1,j]],
                            [4*self.W*self.W*v for v in low[2,j]],h,
                            [-2*self.W*v for v in high[1,j]],
                            [4*self.W*self.W*v for v in high[2,j]]))
        names={(0,0):"F",(1,0):"Fu",(0,1):"Fq",
               (2,0):"Fuu",(1,1):"Fuq",(0,2):"Fqq"}
        out={}
        for (i,j),name in names.items():
            vec=[sum((hs[i][k]*anchors[j][k][axis] for k in range(6)),TM.const(self.s,0.))
                 for axis in range(3)]
            for axis,prefix in enumerate(("x","y","z")):
                for kind in ("P","M"):
                    term=self._term(prefix+kind,j,box,angular,time)
                    vec[axis]=vec[axis]+_finish_radial(term,radial[kind][i],self.s)
            out[name]=vec
        f,invf=self.metric(box,radial)
        out.update({"f":f,"invf":invf,"center":center})
        return out
    def predicates(self,box):
        z=self.jets(box)
        F=z["F"];U=[v*self.iW for v in z["Fu"]];V=[v*z["invf"] for v in z["Fq"]]
        W2=self.iW*self.iW
        B00=[v*W2 for v in z["Fuu"]]
        B01=[v*self.iW*z["invf"] for v in z["Fuq"]]
        B11=[v*z["invf"]*z["invf"] for v in z["Fqq"]]
        n=tcross(U,V)
        g00=tdot(U,U);g01=tdot(U,V);g11=tdot(V,V)
        G=[[g00,g01],[g01,g11]]
        Delta=tdot(n,n);H=tdot(F,n)
        b00=tdot(n,B00);b01=tdot(n,B01);b11=tdot(n,B11)
        B=[[b00,b01],[b01,b11]]
        adj=[[g11,-g01],[-g01,g00]]
        bb=tmatmul(tmatmul(B,adj),B)
        C=[[Delta*Delta*G[i][j]-RADIUS*RADIUS*bb[i][j] for j in range(2)] for i in range(2)]
        E=[[g00-1,g01],[g01,g11-1]]
        predicates={
            "center_lower":(z["center"]-Fraction(19,200),False),
            "center_upper":(Fraction(21,50)-z["center"],False),
            "world_radius_squared":(WORLD_RADIUS*WORLD_RADIUS-tdot(F,F),False),
            "actual_area_squared":(Delta,True),
            "support_orientation":(H,True),
            "support_radius_squared":(H*H-RADIUS*RADIUS*Delta,True),
            "focal_first_minor":(C[0][0],True),
            "focal_determinant":(tdet2(C),True)}
        for label,sign in (("metric_plus",1),("metric_minus",-1)):
            mm=[[(1 if i==j else 0)+sign*E[i][j]/GRAM_EPSILON for j in range(2)] for i in range(2)]
            predicates[label+"_00"]=(mm[0][0],False)
            predicates[label+"_11"]=(mm[1][1],False)
            predicates[label+"_det"]=(tdet2(mm),False)
        result={};positive=True;negative=[]
        for name,(model,strict) in predicates.items():
            iv=model.range()
            accepted=bool(iv.lo>0) if strict else bool(iv.lo>=0)
            disproved=bool(iv.hi<=0) if strict else bool(iv.hi<0)
            result[name]={"interval":iv.to_json(),"strict":strict,
                          "proved_positive":accepted,"proved_negative":disproved}
            positive=positive and accepted
            if disproved:negative.append(name)
        gram=[E[0][0].range(),E[0][1].range(),E[1][1].range()]
        row0=positive_sum_up(np.array([float(gram[0].magnitude()),float(gram[1].magnitude())]))
        row1=positive_sum_up(np.array([float(gram[2].magnitude()),float(gram[1].magnitude())]))
        return {"all_predicates_proved":positive,"negative_predicates":negative,
                "predicate_enclosures":result,
                "relative_three_gram_intervals":[v.to_json() for v in gram],
                "relative_spectral_error_upper":float(max(row0,row1)),
                "world_component_intervals":[v.range().to_json() for v in F],
                "same_original_full_field":True,
                "core_scope":"R1253 applies when the proved whole-time center predicates hold.",
                "box":list(box),"local_model_degree":self.s.p}
