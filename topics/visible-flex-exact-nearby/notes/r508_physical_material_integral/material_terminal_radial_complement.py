"""Eliminated radial complement on a material cell, with all angular modes retained."""
import bisect
import math
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np
from material_terminal_lift_residual import Ball,EPS

def add(a,b,scale=1):
    return [(a[k] if k<len(a) else 0)+scale*(b[k] if k<len(b) else 0) for k in range(max(len(a),len(b)))]

def product(a,b):
    out=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out

def primitive(a):return [Q(0)]+[Q(x,k+1) for k,x in enumerate(a)]
def derivative(a):return [(k+1)*x for k,x in enumerate(a[1:])]
def integral(a):return sum(Q(x,k+1) for k,x in enumerate(a))
def leg(n):return [Q((-1)**(n-k)*math.comb(n,k)*math.comb(n+k,k)) for k in range(n+1)]

def magnitude(a,p):
    q=integral(product(a,a))-sum((2*k+1)*integral(product(a,leg(k)))**2 for k in range(p))
    if q<0:raise ArithmeticError('invalid exact projection')
    return math.nextafter(math.sqrt(float(q)),math.inf)*(1+4*EPS) if q else 0.

@lru_cache(None)
def radial_shapes(p):
    out=[]
    for k in range(p+1):
        u=[1,-1] if k==0 else [0,1] if k==1 else [x/Q(2*k-1) for x in add(leg(k),leg(k-2),-1)]
        du=derivative(u)
        cols=[]
        for a in ([1],[-1,2]):
            df=product(a,du);v=product(a,u)
            cols.append([magnitude(row,p) for row in (df,v,primitive(df),primitive(v))])
        out.append((magnitude(du,0),magnitude(u,0),cols))
    return out

def angular_bound(a,weights):
    return np.sum(a.mag()*weights,axis=-1)*(1+(weights.size+12)*EPS)+1e-146

def affine(cells,local):
    l,r=cells[0][0],cells[-1][1]
    left=cells[0][3];right=cells[-1][3]
    L=left[:,0]-left[:,1]+left[:,2]-left[:,3]
    R=right[:,0]+right[:,1]+right[:,2]+right[:,3]
    center=Ball((L+R)*.5);slope=Ball((R-L)*.5)
    # These two dyadic centers are arbitrary chosen approximants. Bound their
    # deviations from each stored polynomial over every closed common cell.
    j=np.arange(left.shape[-1]);w=np.where(j,2.,1.)
    size=np.stack([angular_bound(F,w) for F in (center,slope)])
    angle=np.stack([angular_bound(F,w*(3*j)) for F in (center,slope)])
    error=np.zeros(4);width=Ball(r)-l
    for a,b,e,s in cells:
        A=((Ball(a)-l)+(Ball(b)-r))/width;B=(Ball(b)-a)/width
        d0=Ball(s[:,0])-center-slope*A;d1=Ball(s[:,1])-slope*B
        d2=Ball(s[:,2]);d3=Ball(s[:,3])
        control=[d0-d1+d2-d3,d0-d1/3-d2/3+d3,d0+d1/3-d2/3-d3,d0+d1+d2+d3]
        mag=np.maximum.reduce([v.mag() for v in control])
        error=np.maximum(error,angular_bound(Ball(mag),w)+np.asarray(e[:4])+local(a,b))
    return size,angle,error*(1+10*EPS)+1e-140

def price(cells,local,d,p,m):
    if d<=0 or m<=0 or p<2:raise ValueError('positive complement estimate required')
    h=Ball(cells[-1][1])-cells[0][0];hi=h.mag();lo=float(h.c-h.r)
    om=3*m;t=hi/(2*p-1)*(1+4*EPS)
    amp,da,err=affine(cells,local)
    a=np.zeros((p+1,3));balance=np.zeros_like(a)
    for k,(der,val,cols) in enumerate(radial_shapes(p)):
        r,s,g=0.,0.,0.
        for i,(nd,ns,nr,nv) in enumerate(cols):
            D,S,G,V=amp[i]
            r+=nd*D/lo+nr*da[i,1]+hi*nv*V
            s+=(ns+nr)*S+hi*nv*da[i,2]
            g+=hi*nv*G
        r+=der/lo*(err[0]+t*om*err[1])+t*val*err[3]
        s+=val*(err[1]+t*om*err[2])
        a[k]=[r,s,g]
        balance[k]=a[k]*[1,om,om**2]/max(der,hi*om*val)
    a=(a+1e-140)*(1+80*EPS)
    # Any positive weights work. Normalize the saved binary64 choices with
    # explicit upper bound for their sum when applying Cauchy-Schwarz.
    balance=np.maximum(balance,1e-40)
    total=np.sum(balance)*(1+3*balance.size*EPS)
    out=(hi/d)*total*(a*a/balance)*(1+45*EPS)+1e-145
    return out,err


def write_grid(paths,local,path,threshold):
    import json
    import hashlib
    import struct
    from material_terminal_panel_grid import Inputs,grid
    data=Inputs(paths);g=grid();frequency=3*np.arange(355);squares=frequency**2
    aux=np.stack((np.ones_like(frequency),squares,squares**2)).astype(float)
    # Fixed p=6. The old full zero-end and projected-complement certificate
    # gives .09990270 on each entire original panel. Extending a subelement
    # complement by zero preserves its local polynomial orthogonalities.
    basis=radial_shapes(6);d=.0998
    maxlevel=0;worst=0.;counts={};blocks=0;absolute=np.zeros(4)
    def visit(l,r,level,f):
        nonlocal blocks,worst,maxlevel,absolute
        cells,_,_=data.clip(l,r)
        F,err=price(cells,local,d,6,354)
        h=r-l
        diagonal=np.array([der*der/h+h*val*val*squares for der,val,_ in basis])
        relative=float(np.max(F@aux/diagonal))
        if not np.isfinite(relative):raise ArithmeticError('nonfinite radial remainder')
        if relative>threshold:
            if level>=9:raise ArithmeticError('excessive refinement')
            c=(l+r)*.5
            visit(l,c,level+1,f);visit(c,r,level+1,f)
            return
        maxlevel=max(level,maxlevel);worst=max(worst,relative);absolute=np.maximum(absolute,err)
        counts[level]=counts.get(level,0)+1;blocks+=1
        f.write(struct.pack('<2d',l,r));f.write(np.ascontiguousarray(F,dtype='<f8').tobytes())
    with path.open('wb') as f:
        f.write(b'RADC0001')
        for i,(l,r) in enumerate(zip(g,g[1:])):
            visit(float(l),float(r),0,f)
            if (i+1)%450==0:print(json.dumps(dict(processed=i+1,accepted=blocks)),flush=True)
    with path.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(original=len(g)-1,leaves=blocks,maximumDepth=maxlevel,depthCounts=counts,
                diagnosticMaxDiagonalRatio=worst,uniformComplementCoercivity=d,
                maxTrueToAffine=absolute.tolist(),sha256=sha)

if __name__=='__main__':
    import argparse
    import json
    from pathlib import Path
    from material_terminal_form_change import local_table
    p=argparse.ArgumentParser()
    p.add_argument('--bank',action='append',required=True,type=Path)
    p.add_argument('--local',required=True,type=Path);p.add_argument('--out',required=True,type=Path)
    p.add_argument('--summary',required=True,type=Path);p.add_argument('--threshold',type=float,default=.018)
    args=p.parse_args()
    result=write_grid(args.bank,local_table(args.local),args.out,args.threshold)
    args.summary.write_text(json.dumps(result)+'\n');print(json.dumps(result))
