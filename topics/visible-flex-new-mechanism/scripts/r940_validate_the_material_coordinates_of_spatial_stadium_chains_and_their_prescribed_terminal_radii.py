"""Re-enclose each member of a saved endpoint-only spherical direction chain."""
from pathlib import Path
from math import comb
import json
import numpy as np
from flint import arb,ctx
import cap

ctx.prec=144
def a(x): return arb(x)
def dec(x): return arb(str(x))
ONE=a(1);R=dec(.996);B=dec(3.72);R0=dec(.955);d=dec(.18)
EPS=dec(.00001);delta=dec(.002);rho=dec(.795);scale=(a(1000001)/999999).sqrt()
mean=1+a(22)*comb(64,32)/(2**64)
per=2*arb.pi()*mean
b=a(87)/65
strong=ONE
for k in range(2,65,2):strong*=a(k)/(k+1)
strong=ONE+22*strong
coef=[a(44)*comb(64,32-i)/(2**64) for i in range(1,33)]
def dot(x,y):return sum(i*j for i,j in zip(x,y))
def norm(x):return posroot(sum(i*i for i in x))
def posroot(x):
    hi=x.upper();lo=x.lower()
    if hi<=0:return a(0)
    return (lo.sqrt() if lo>0 else a(0)).union(hi.sqrt())
def arc(chord):
    u=chord.upper()/(2*R0)
    if not u<1:return a(1000)
    return (2*R0*u.asin()).upper()
def circle(s,phase):
    s=s%float(cap.PERIOD)
    # Use stored material arclength as dyadic input; its intended rational turn differs at most 2e-13.
    sa=a(s)+arb('0 +/- 2e-13');ph=dec(phase)
    _,_,ct,st,*_=cap.circle(np.array([s]),phase)
    th=float(np.arctan2(st[0],ct[0])%(2*np.pi))
    if s<1e-8 and th>6:th-=2*np.pi
    if s>float(cap.PERIOD)-1.e-8 and th<.01:th+=2*np.pi
    t=a(th)
    cc=[v*(1-ph+ph*(-1)**(i+1)) for i,v in enumerate(coef)]
    measured=mean*t+sum(v*(2*(i+1)*t).sin()/(2*(i+1)) for i,v in enumerate(cc))
    err=abs(measured-sa).upper()
    t=(t-err).union(t+err)
    def si(k):return (k*t).sin()/k
    def mc(k):return (1-(k*t).cos())/k
    x=mean*t.sin()+sum(v*(si(2*i-1)+si(2*i+1))/2 for i,v in enumerate(cc,1))
    z=-(1-ph)*b-ph*strong+mean*(1-t.cos())+sum(v*(mc(1-2*i)+mc(1+2*i))/2 for i,v in enumerate(cc,1))
    return x,z,t.cos(),t.sin()

def mix(x,y,w):
    diff=x-y
    if diff>w:return x,ONE
    if diff<-w:return y,a(0)
    q=diff/w;q2=q*q
    val=w*(a(35)/128+a(35)/16*(q2/2-q2*q2/4+q2**3/10-q2**4/56))
    sl=a(35)/16*(q-q*q2+3*q*q2*q2/5-q*q2**3/7)
    value=(x+y+val)/2;weight=(1+sl)/2
    if not diff<w:value=value.union(x);weight=weight.union(ONE)
    if not diff>-w:value=value.union(y);weight=weight.union(a(0))
    return value,weight

def cap_point(alpha,s):
    x,z,ct,st=circle(s,0.)
    arc0=a(float(alpha))+arb('0 +/- 2e-15')
    co,si=arc0.cos(),arc0.sin()
    foot=[x-R*st,z+R*ct];sup=foot[0]*st-foot[1]*ct
    ray=[co*foot[0],B*si,co*foot[1]]
    fa=co*co;fb=(ray[0]**2+ray[1]**2)/B**2
    ell=(dec(.4)*ray[0]+ray[1]+dec(.2)*ray[2])/dec(3.77)
    mid=float(cap.scale_at(np.array([float(fa)]),np.array([float(fb)]),np.array([float(ell)]))[0])
    def levels(l):
        old,i=mix(l*l*fa,l*l*fb,EPS);val,o=mix(old,l*ell,delta)
        return val,i,o
    for mult in [1,10,100,1000,10000]:
        pad=dec(2e-13)*mult;lo=a(mid)-pad;hi=a(mid)+pad
        if levels(lo)[0]<1 and levels(hi)[0]>1:break
    else:raise ArithmeticError('failed to bracket the smooth convex intersection')
    l=lo.union(hi);_,i,o=levels(l);core=[l*t for t in ray]
    g1=[2*l*co/sup*st,a(0),-2*l*co/sup*ct]
    g2=[2*core[0]/B**2,2*core[1]/B**2,a(0)]
    g=[o*(i*p+(1-i)*q)+(1-o)*c/dec(3.77) for p,q,c in zip(g1,g2,[dec(.4),a(1),dec(.2)])]
    den=norm(g)
    return [p+R*q/den for p,q in zip(core,g)]

def jupper(y):
    # j is 1-Lipschitz and its values at these stations are exact.
    return min(dec(.453).upper(),*(abs(y-dec(t)).upper()+dec(v) for t,v in [(0,0),(.30,.30),(.98,.30),(1.22,.06),(1.34,0)]))
def bounds_return(y0,s0,y1,s1):
    ds=abs(s1-s0)
    ds=min(ds,abs(float(cap.PERIOD)-ds))
    ds=a(ds)+dec(3e-13);dy=a(abs(y0-y1))+dec(3e-13)
    total=a(0)
    for j in range(12):
        t0=y0+(y1-y0)*j/12;t1=y0+(y1-y0)*(j+1)/12
        mid=a((t0+t1)/2);jm=min(dec(.453),jupper(mid)+abs(t1-t0)/2+dec(2e-13))
        p=(d*jm).cosh();v=ONE if max(t0,t1)<.64-1.e-12 else ONE+rho*rho*jm*jm
        # |E_v| along e_y <= |m| |N.e_y| <= d*rho*j.
        cross=p*d*rho*jm*jm
        total+=(p*p*ds*ds+v*v*dy*dy+2*cross*ds*dy).sqrt()/12
    return total.upper()
def position(item):
    typ=item['type']
    if typ=='pole':
        x,z=map(a,item['xz']);return [x,(dec(4.716)**2-x*x).sqrt(),z],a(0)
    if typ=='cap':return cap_point(item['alpha'],item['s']),a(0)
    x,z,_,_=circle(item['s'],0.)
    y=a(item['y']);jm=jupper(y)
    return [x,y,z],rho*jm*jm/2
def chord(x,y):return norm([i-j for i,j in zip(x,y)])
def edgelen(A,B0,X,Y):
    jx,rx=X;jy,ry=Y
    v=arc(chord(jx,jy)+rx+ry)
    if A['type']=='return' and B0['type']=='return':
        return min(v,bounds_return(A['y'],A['s'],B0['y'],B0['s']))
    if B0['type']=='return':return edgelen(B0,A,Y,X)
    if A['type']=='return':
        ds=(B0.get('s',A['s'])-A['s']+cap.PERIOD/2)%cap.PERIOD-cap.PERIOD/2
        for f in (0,.25,.5,.75,1):
            ss=(A['s']+f*ds)%cap.PERIOD
            x,z,_,_=circle(ss,0.)
            v=min(v,(bounds_return(A['y'],A['s'],1.34,ss)+arc(chord([x,dec(1.34),z],jy))).upper())
    return v
def data_key(n,meta,ref):
    y,s,alpha,cs,tr,pp=ref
    nret=len(y)*len(s);ncap=len(alpha)*len(cs);ntr=len(tr['s'])
    if n<len(meta['reference_labels']):
        old=int(meta['reference_labels'][n])
        if old<nret:
            i,k=divmod(old,len(s));return dict(type='return',y=float(y[i]),s=float(s[k]),source=old)
        if old<nret+ncap:
            i,k=divmod(old-nret,len(cs));return dict(type='cap',alpha=float(alpha[i]),s=float(cs[k]),source=old)
        if old<nret+ncap+ntr:
            i=old-nret-ncap;return dict(type='cap',alpha=float(tr['alpha'][i]),s=float(tr['s'][i]),source=old)
        x,_,z=pp['jets'].reshape(-1,6,3)[old-nret-ncap-ntr,0]
        return dict(type='pole',xz=[float(x),float(z)],source=old)
    k=n-len(meta['reference_labels'])
    return dict(type='return',y=0.,s=float(k*cap.PERIOD/len(meta['waist_indices'])),source=-1)
def hardangle(k,l,m):
    def flat(k):
        ss=(k%m)*cap.PERIOD/m+.32
        x,z,_,_=circle(float(ss),.95);v=dec(.30) if k<m else a(0)
        P=[x,v,z];nn=norm(P)
        return [q/nn for q in P],(rho*v*v/(2*nn)).asin()
    x,ex=flat(k);y,ey=flat(l)
    return (dot(x,y).acos()-ex-ey).lower()

def main():
    out=Path('out');out.mkdir(exist_ok=True)
    af=np.load('reference/d180-phase0-whole-upper.npz')
    keep=np.r_[True,np.diff(af['y'])>1.e-7]&(af['y']>=.30-1.e-9)&(af['y']<=1.34+1.e-9)
    yy=af['y'][keep].copy();yy[0]=.3;yy[-1]=1.34;s=af['s'][np.arange(384)*(len(af['s'])//384)]
    cc=np.load('cap/cut-cap-0-rectangular.npz');tr=np.load('cap/cut-cap-0-actual-transitions.npz');pp=np.load('cap/cut-cap-0-pole.npz')
    ref=(yy,s,cc['alpha'],cc['s'],tr,pp)
    prices={}
    for p in sorted(Path('scalars').glob('*.npz')):
        with np.load(p) as dat:rad=(dat['radial_two_jet'] if 'radial_two_jet' in dat else dat['r'])[:,0]
        for width in ('0.055','0.095'):
            meta=np.load('graphs/true-blw-upper-paths-'+width+'.npz')
            route=np.load('angular/endpoint-directions-'+width+'-'+p.stem+'.npz')['material_route']
            hard=np.r_[meta['hard_indices'],meta['waist_indices']]
            ah,bh=[int(np.flatnonzero(hard==i)[0]) for i in (route[0],route[-1])]
            lo=hardangle(ah,bh,len(meta['hard_indices']))
            nodes=[data_key(int(i),meta,ref) for i in route]
            for k,item in enumerate(nodes):
                item['prescribed_radius']=float(rad[item['source']]) if item['source']>=0 else float(np.linalg.norm(meta['terminal_waist'][int(route[k])-len(meta['reference_labels'])]))
            (out/('material-stations-and-radii-'+p.stem+'-'+width+'.json')).write_text(json.dumps(nodes,indent=2))
            points=list(map(position,nodes));total=a(0);edges=[]
            for i,(A,B0) in enumerate(zip(nodes,nodes[1:])):
                L=edgelen(A,B0,points[i],points[i+1])
                ri=a(A['prescribed_radius']);rj=a(B0['prescribed_radius']);dr=dec(1e-5)
                rd=(abs(ri-rj)-2*dr).lower()
                if rd<0:rd=a(0)
                den=2*((ri-dr)*(rj-dr)).sqrt()
                ratio=posroot((scale*L)**2-rd*rd)/den
                ang=arb.pi() if not ratio.upper()<1 else 2*ratio.upper().asin()
                total+=ang
                edges.append(dict(physical_upper=float(L.upper()),angular_upper=float(ang.upper())))
            certified=(lo-total).lower()
            item=dict(terminal_directions_lower=float(lo),sum_angular_upper=float(total.upper()),signed_lower=float(certified),
                  strictly_excluded=bool(certified>0),nodes=nodes,edges=edges)
            prices[p.stem+'-'+width]=item
            print('VALIDATED_ENDPOINT_ONLY_REAL_ROUTE',p.stem,width,len(route),float(lo),float(total.upper()),float(certified),flush=True)
            (out/'exact-material-edges-and-prescribed-radii.json').write_text(json.dumps(prices,indent=2))
if __name__=='__main__':main()
