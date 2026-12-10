"""Enclose the ruling angular rotation components on the unchanged true stronger Beta mouth."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from flint import arb,ctx
ctx.prec=160

def hull(l,h):
    return arb(float((l+h)/2),float((h-l)/2+1e-12*(1+abs(l)+abs(h))))
def pair(v):
    return [float(v.lower())-1e-11,float(v.upper())+1e-11]
def whole(path):
    data=np.load(path)
    lo,hi=data['lower'],data['upper']
    beta=arb(3)/5;ell=arb(9)/25;end=ell+arb(1)/131072
    # J'/J on a ramp with 0<=J''<=d^2J.
    tau=arb.union(beta*(beta*ell).sinh()/(beta*end).cosh(),beta*(beta*end).sinh()/(beta*ell).cosh())
    C=hull(float(np.mean(lo[:,18]))-1e-8,float(np.mean(hi[:,18]))+1e-8)/(2*arb.pi())
    q=C*tau;rows=[]
    for i,(l,h) in enumerate(zip(lo,hi)):
        Y,N,T,V=[[hull(l[k],h[k]) for k in range(j,j+3)] for j in (0,3,6,9)]
        sc=hull(l[12],h[12]);k=1/hull(l[13],h[13]);O=[C*k*(V[j]-sc*T[j])-q*N[j] for j in range(3)]
        X=[y+arb(296)/1000*n for y,n in zip(Y,N)]
        rows.append(dict(i=i,X=[pair(z) for z in X],N=[pair(z) for z in N],omega=[pair(z) for z in O]))
    summary={}
    for axis in (0,1):
        visible=[a for a in rows if a['X'][axis][1]>0]
        positive=[a for a in rows if a['X'][axis][0]>0]
        # To use the half-disk principle check every cell meeting the positive half.
        key='xy'[axis];sign=[v['omega'][axis] for v in visible]
        summary[key]=dict(minimum_lower=min(v[0] for v in sign),maximum_upper=max(v[1] for v in sign),cells=len(visible),
            negative_witness=min(positive,key=lambda a:a['omega'][axis][1]),positive_witness=max(positive,key=lambda a:a['omega'][axis][0]),
            minority_sign_count=sum(z[1]<0 for z in sign) if axis==1 else sum(z[0]>0 for z in sign))
    longaxis=[a for a in rows if a['N'][1][0]<=0<=a['N'][1][1] and a['N'][0][0]>.5]
    a=hull(min(v['X'][0][0] for v in longaxis),max(v['X'][0][1] for v in longaxis))
    z=hull(min(v['X'][2][0] for v in longaxis),max(v['X'][2][1] for v in longaxis))
    beta0=hull(*data['axis_limits'][0][:2]);num=(a-C)*beta0.cos();den=q+beta0.sin()
    summary['height']=dict(long_x=pair(a),long_level=pair(z),long_latitude=pair(beta0),radius=pair(C),inward_slope=pair(q),
        numerator=pair(num),denominator=pair(den),conditional_rise=pair(num/den) if den>0 else None,maximum_D=.8845/.3)
    return summary,rows

def finite(path):
    z=np.load(path);phi=z['phi'];J=float(z['J'].ravel()[-1]);Jp=float(z['Jprime'].ravel()[-1])
    C=J*np.mean(z['du_dphi']);q=C*Jp/J
    O=C*(z['k'][:,None]*z['V']-z['m'][:,None]*z['T'])-q*z['N'];X=z['X']
    return dict(half_y_min=float(O[X[:,1]>1e-8,1].min()),half_y_max=float(O[X[:,1]>1e-8,1].max()),half_x_min=float(O[X[:,0]>1e-8,0].min()),
         half_x_max=float(O[X[:,0]>1e-8,0].max()),radius=C,derivative=q)
if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True);folder=Path(sys.argv[3]);f=[]
    for key in ('true','finite'):
        p=next(folder.rglob(cfg[key][0]));assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg[key][1];f.append(p)
    rec,rows=whole(f[0]);rec['finite']=finite(f[1])
    (out/'whole-terminal-angular-rotation-component-intervals.json').write_text(json.dumps(dict(summary=rec,rows=rows)))
    print(json.dumps(rec),flush=True)
