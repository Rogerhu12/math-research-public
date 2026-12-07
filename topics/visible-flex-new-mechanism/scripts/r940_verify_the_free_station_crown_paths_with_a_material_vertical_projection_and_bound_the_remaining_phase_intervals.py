"""Independent interval verifier for optimized actual crown polylines."""
import json,math
from pathlib import Path
from fractions import Fraction as F
from flint import arb
import numpy as np
import directed as d
import rangegate as rg
import highproof as p
q=p.q
def nearest_roof(obj,point):
    # Fallback always uses a true material point on the spherical rim.
    # The inward boundary is independent of the actual terminal geometry.
    j0,u0=min(roofs,key=lambda v:np.hypot(roofs[v][0]-float(point[0]),roofs[v][1]-float(point[1])))
    c,t=obj.loc(j0,u0);Q=d.inner(c,t);Y,N=d.roof(Q)
    return d.add(Y,d.scale(d.R,N)),['spherical-rim',j0,str(u0)]
def directed_path(obj,tag,x,y):
    pts=[];labels=[];mat=[];heights=[];roof=[];items=[];snap=[]
    for i,(s,a,b) in enumerate(zip(tag,x,y)):
        if s=='roof':
            qv=[F(float(a)),F(float(b))];ro,nn=d.roof([q(v) for v in qv])
            pt=d.add(ro,d.scale(d.R,nn));label=['roof',*map(str,qv)]
            roof.append(qv);items.append(i);ell=height=None
        else:
            j,u=obj.nearest_label(float(a));c,t=obj.loc(j,u);Q=d.inner(c,t);P,n=d.roof(Q)
            ell=sum(obj.lengths[:j],q(0))+q(u)*obj.lengths[j]
            if s=='wall':
                h=F(round(float(b)*10**8),10**8)
                if not q(h)<P[1]:h=F(max(0,rg.lo(P[1])-1),10**6)
                if not (q(h)>=0 and q(h)<P[1]):raise ArithmeticError('invalid true wall height')
                height=q(h);pt=[c[0],height,c[1]];label=['wall',j,str(u),str(h)]
            elif s=='fan':
                n0=[t[1],q(0),-t[0]];dot=sum(k*v for k,v in zip(n0,n));ph=dot.acos()
                f=F(round(np.clip(float(b)/d.nominal(ph),0,1)*10**8),10**8)
                ef=d.scale(1/ph.sin(),d.diff(n,d.scale(dot,n0)));theta=ph*q(f)
                pt=d.add(P,d.scale(d.R,d.add(d.scale(theta.cos(),n0),d.scale(theta.sin(),ef))))
                height=None;label=['fan',j,str(u),str(f)]
            else:raise ValueError(s)
        pts.append(pt);labels.append(label);mat.append(ell);heights.append(height)
    # Use an interval cover of Q with a distance bound, and an exact rational
    # winding polygon. If any selected polygon test is indecisive, replace only
    # that station by the exact spherical rim instead of assuming it is inside.
    for i,qv in zip(items,roof):
        if not roof_ok(qv):
            pts[i],labels[i]=nearest_roof(obj,qv);snap.append(i)
    vals=[]
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        ch=d.nonnegative_root(d.length2(d.diff(a,b)))+2*d.eps
        if not ch<2*d.rr:raise ArithmeticError(('BLW outside',i,str(ch)))
        vals.append(2*d.rr*(ch/(2*d.rr)).asin())
    return mat[0],mat[-1],heights[0],heights[-1],sum(vals),dict(labels=labels,snap=snap,
          coords=[[str(v) for v in X] for X in pts],edges=[str(v) for v in vals],roof=len(roof))
def mesh(obj):
    global nearby,poly,roofs
    nearby=[];poly=[];roofs={};unit=10**6;cr=q(F(1,10**7))
    for j,le in enumerate(obj.lengths):
        n=math.ceil(float(le.upper())/.009)+1
        for i in range(n):
            a=F(i,n);c,t=obj.loc(j,a);Q=d.inner(c,t);vx=[round(d.nominal(v)*unit) for v in Q]
            er=sum(abs(v-q(F(w,unit))).upper() for v,w in zip(Q,vx))
            if not er<q(F(1,2000)):raise ArithmeticError('wide meridian polygon')
            poly.append(vx)
            m=F(2*i+1,2*n);c,t=obj.loc(j,m);Q=d.inner(c,t);roofs[j,m]=[d.nominal(v) for v in Q]
            nearby.append([rg.lo(Q[0]),rg.hi(Q[0]),rg.lo(Q[1]),rg.hi(Q[1]),
                rg.hi((1+d.R)*le/q(2*n)+q(F(1,2000)))])
    nearby=np.array(nearby,dtype=np.int64)
def roof_ok(qv):
    x,z=[q(t) for t in qv];xl,xh,zl,zh=rg.lo(x),rg.hi(x),rg.lo(z),rg.hi(z);M=nearby
    a=np.maximum(0,np.maximum(xl-M[:,1],M[:,0]-xh));b=np.maximum(0,np.maximum(zl-M[:,3],M[:,2]-zh))
    if np.any(a*a+b*b<=M[:,4]**2):return False
    x,z=[t*10**6 for t in qv];wind=0
    for a,b in zip(poly,poly[1:]+poly[:1]):
        cross=(b[0]-a[0])*(z-a[1])-(b[1]-a[1])*(x-a[0])
        if a[1]<=z<b[1] and cross>0:wind+=1
        if b[1]<=z<a[1] and cross<0:wind-=1
    return abs(wind)==1
def hinge(height):
    xi=d.nonnegative_root(q(F(999999,1000001)))
    rt=(2*(d.S+d.R)-2*d.eps)/10
    ell=height-q(F(3,10));a=q(F(1,4))
    bl=xi*(ell-d.eps);bu=ell/(1-d.eps/d.rr)/xi
    c=xi*(a+ell-d.eps)
    sh=d.nonnegative_root((((a+bu)/rt).cosh()-(c/rt).cosh())/(2*(a/rt).sinh()*(bl/rt).sinh()))
    ang=2*sh.asin()
    if ang+bu/rt<arb.pi()/2:e=rt*(ang.cos()-(ang+bu/rt).cos())
    else:e=rt*ang.cos()+(bu-rt*(arb.pi()/2-ang)).max(q(0))
    if not e.is_finite():raise ArithmeticError('invalid hinge')
    return e
def main():
    out=Path('out');out.mkdir(exist_ok=True);M=d.Longitude(F(261125,262144));mesh(M)
    Z=np.load('newpaths.npz');paths={};xi=d.nonnegative_root(q(F(999999,1000001)))
    for stem in ('fit0','fit1','fit2','fit3'):
        A,B,h,k,P,data=directed_path(M,Z[stem+'_labels'],Z[stem+'_meridian_or_roof_x'],Z[stem+'_height_angle_or_roof_z'])
        e1,e2=hinge(h),hinge(k);cost=P/xi+e1+e2
        paths[stem]=A,B,cost
        (out/f'{stem}-exact-material-route.json').write_text(json.dumps(dict(**data,A=str(A),B=str(B),h=str(h),k=str(k),
                        path=str(P),horizontal_uncertainties=[str(e1),str(e2)],full_price=str(cost)),indent=2))
        print('TRUE_FREELY_CHOSEN_SHOULDER_WITNESS',stem,str(A),str(B),str(h),str(k),str(P),str(cost),len(data['snap']),flush=True)
    phase=[F(163,200),F(817,1000),F(41,50),F(33,40),F(83,100),F(21,25),F(17,20),F(43,50),F(7,8)]
    fixed={};selected=[]
    for lam in phase:
        term=d.Longitude(lam);vals={st:rg.lo(p.position_price(term,A,B)-cost) for st,(A,B,cost) in paths.items()}
        fixed[str(lam)]=vals;print('DIRECTED_OPTIMIZED_CROWN_FIXED_PHASE',str(lam),json.dumps(vals),flush=True)
        if max(vals.values())>0:selected.append(lam)
    (out/'all-fixed-phases.json').write_text(json.dumps(fixed,indent=2))
    leaves=[]
    def cover(a,b):
        try:
            term=d.Longitude(d.bnd(q(a),q(b)));vals={}
            for st,(A,B,cost) in paths.items():
                v=p.position_price(term,A,B)-cost
                if v.is_finite():vals[st]=rg.lo(v)
            if vals and max(vals.values())>0:
                st=max(vals,key=vals.get);leaves.append([str(a),str(b),st,int(vals[st])]);return True
        except (ValueError,ZeroDivisionError,OverflowError):pass
        if b-a<F(1,200000):return False
        m=(a+b)/2
        return cover(a,m) and cover(m,b)
    spans=[]
    for a,b in zip(phase,phase[1:]):
        if a not in selected or b not in selected:break
        spans.append([str(a),str(b),cover(a,b)])
    (out/'continuous-phase-certificate.json').write_text(json.dumps(dict(spans=spans,leaves=leaves),indent=2))
    print('DIRECTED_OPTIMIZED_CROWN_PHASE_INTERVALS',json.dumps(dict(spans=spans,count=len(leaves),mingap=min((v[3] for v in leaves),default=None))),flush=True)
if __name__=='__main__':main()
