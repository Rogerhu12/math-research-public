"""Use the stored material controls and chosen dyadic points for the eight-point orbit and unmarked diameter. No PDE, shape fitting or previous sample-cloud regeneration."""
from bisect import bisect_right
from fractions import Fraction
import json
from pathlib import Path

import numpy as np
from flint import arb, ctx

ctx.prec=180
p=5
modes=(0,2,4,6,8,10,12)


def A(v):
    f=Fraction(v)
    return arb(f.numerator)/f.denominator


def lo(v):
    return float(np.nextafter(float(v.lower()),-np.inf))


def hi(v):
    return float(np.nextafter(float(v.upper()),np.inf))


def complete_controls(knots,c):
    n=len(knots)-p-1
    fields=[]
    offset=0
    for m in modes:
        for _ in range(3 if m else 2):
            fields.append([A(float(v)) for v in c[offset:offset+n]])
            offset+=n
    if offset!=len(c):
        raise ValueError('coefficient layout')
    return np.array(fields,dtype=object).T


def blossom(K,C,j,args):
    d=[C[j-p+i] for i in range(p+1)]
    for r,u in enumerate(args,1):
        for k in range(p,r-1,-1):
            i=j-p+k
            a=A((u-K[i])/(K[i+p+1-r]-K[i]))
            d[k]=d[k-1]+(d[k]-d[k-1])*a
    return d[-1]


def unpack(c,t,w):
    k=0;out=[]
    for n in modes:
        if n:
            a=c[k]*w**(n-1);b=c[k+1]*w**(n+1)
            out.append((a+b,b-a,c[k+2]*t*w**n));k+=3
        else:
            out.append((w*c[k],arb(0),t*c[k+1]));k+=2
    return out


def combine(modal,trigs):
    u=v=h=arb(0)
    for i,(a,b,c) in enumerate(modal):
        co,si=trigs[i]
        u+=co*a;v+=si*b;h+=co*c
    return u,v,h


def split(points):
    a=[points[0]];b=[points[-1]]
    while len(points)>1:
        points=[(v+w)/2 for v,w in zip(points,points[1:])]
        a.append(points[0]);b.append(points[-1])
    return a,b[::-1]


def hull(values):
    q=values[0]
    for v in values[1:]:
        q=q.union(v)
    return q


def global_upper(K,C):
    bins=48
    aa=[(arb.pi()*k/(2*bins)).union(arb.pi()*(k+1)/(2*bins)) for k in range(bins)]
    trig=[[((a*n).cos(),(a*n).sin()) for n in modes] for a in aa]
    upper=0.;arg=None
    for j in range(p,len(K)-p-1):
        l,r=K[j:j+2]
        if l==r: continue
        row=[blossom(K,C,j,[l]*(p-i)+[r]*i) for i in range(p+1)]
        parts=[row]
        for _ in range(2):parts=[w for bez in parts for w in split(bez)]
        for k,bez in enumerate(parts):
            a,b=l+(r-l)*k/4,l+(r-l)*(k+1)/4
            t=A(a).sqrt().union(A(b).sqrt())
            w=A(1-b).sqrt().union(A(1-a).sqrt())
            modal=unpack([hull(vals) for vals in zip(*bez)],t,w)
            for m,tr in enumerate(trig):
                u,v,z=combine(modal,tr)
                q=hi(abs(u**2+v**2+z**2).sqrt())
                if q>upper:
                    upper=q;arg=[float(a),float(b),m,bins]
    return upper,arg


def witness(t0,az,K,C,cfg):
    y=t0*t0
    j=min(len(K)-p-2,bisect_right(K,y)-1)
    a=A(az);t=A(t0);w=A(1-y).sqrt()
    c=blossom(K,C,j,[y]*p)
    u,v,h=combine(unpack(c,t,w),[((a*n).cos(),(a*n).sin()) for n in modes])
    # Literal decimal parameters and their nearest binary64 values both lie in
    # these brackets. The witness levels avoid the polynomial splice.
    def param(key):
        v=float(cfg[key])
        return A(float(np.nextafter(v,-np.inf))).union(A(float(np.nextafter(v,np.inf))))
    x,tau,lam=map(param,('seam','tau','aspect'))
    center=(1+(lam*tau)**2)*x
    S=tau*(1+(1+(lam*tau)**2)*x*x).sqrt()
    top=center+lam*S;z=t*top
    if z < x-param('width'):
        R=tau*(1+z*z).sqrt()
        if cfg.get('mu',0.):
            mu=param('mu');length=x-param('width')
            R+=tau*mu*z*z*(1-(z/length)**2)**4
    elif z > x+param('width'):
        R=abs(S*S-((z-center)/lam)**2).sqrt()
    else:return None
    X=[R*a.cos(),R*a.sin(),z]
    Y=[(R+u)*a.cos()-v*a.sin(),(R+u)*a.sin()+v*a.cos(),z+h]
    marked=abs(sum((abs(xx)-abs(yy))**2 for xx,yy in zip(X,Y))).sqrt()
    radius=abs(sum(yy**2 for yy in Y)).sqrt()
    return lo(marked),lo(radius),[str(t0),str(az)]


def run(cfg,out):
    out.mkdir(exist_ok=True);rows=[]
    q0=cfg['certified_D0_upper']
    for filename in cfg['members']:
        with np.load(filename) as data:
            knots=list(map(lambda k:Fraction(float(k)),data['knots']))
            C=complete_controls(knots,data['coef'])
            q=data['q'];az=data['phi'];old=data['W'][0]
        tau=cfg['tau'];lam=cfg['aspect'];s=cfg['seam']
        center=(1+(lam*tau)**2)*s;S=tau*np.sqrt(1+(1+(lam*tau)**2)*s*s)
        z=(center+lam*S)*np.sin(q)
        cap=z>s+cfg['width']
        R=np.where(cap,np.sqrt(np.maximum(0.,S*S-((z-center)/lam)**2)),tau*np.sqrt(1+z*z))
        xx=np.stack(np.broadcast_arrays(R[:,None]*np.cos(az),R[:,None]*np.sin(az),z[:,None]),axis=-1)
        scores=[np.linalg.norm(abs(xx)-abs(old),axis=-1),np.linalg.norm(old,axis=-1)]
        ids=set()
        for score in scores:
            score[abs(z-s)<=cfg['width']+.002]=-np.inf
            ix=np.argpartition(score.ravel(),-28)[-28:]
            ids.update(zip(*np.unravel_index(ix,score.shape)))
        cert=[]
        for i,j in ids:
            r=witness(Fraction(float(np.sin(q[i]))),Fraction(float(az[j])),knots,C,cfg)
            if r is not None:cert.append(r)
        marked=max(cert,key=lambda v:v[0]);diam=max(cert,key=lambda v:v[1])
        # Use a proven upper on D0 and the antipodal mate in the actual target.
        gap=lo(A(diam[1])-A(q0)/2)
        upper,arg=global_upper(knots,C)
        rows.append(dict(file=filename,marked_lower=marked[0],marked_upper=upper,
            worst_upper_box=arg,marked_witness=marked[2],radius_lower=diam[1],
            Hausdorff_lower=gap,radius_witness=diam[2],points=len(cert)))
        print('RIGID_INVARIANT_BOTH',json.dumps(rows[-1]),flush=True)
    (out/'certified-rows.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__=='__main__':
    import sys
    run(json.loads(Path(sys.argv[1]).read_bytes()),Path(sys.argv[2]))
