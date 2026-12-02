"""Physical derivatives of the freely varying inner Taylor 2-jet, with exact accepted parameters kept in rational form."""
import json
from fractions import Fraction as Q
import numpy as np
from scipy.interpolate import BPoly
from macro_axis_port import make

SCALES=(Q(1,1000),Q(1,10000),Q(1,10000),Q(1,10**8))
NAMES=('lambda','axis-four','axis-six','height')

def words(port,odd,even):
    rows=[]
    for level in port:
        row=[]
        for terms,mm in zip(level,(odd,odd,np.r_[0,even])):
            values={j:Q(v) for j,v in terms};row.extend(values.get(int(k),Q(0)) for k in mm)
        rows.append(row)
    return rows

def axes(doc,meta,odd,even,step):
    p0={int(k):Q(v) for k,v in doc['parameters'].items()};lam=Q(doc['lambda_ratio'])
    old=words(doc['port'],odd,even);dz0=Q(meta['inner_height_shift'])
    move=[Q(float(v))*scale for v,scale in zip(step,SCALES,strict=True)]
    p={**p0,2:p0.get(2,Q(0))+move[1],3:p0.get(3,Q(0))+move[2]}
    _,new=make(p,int(doc['order']),lam+move[0]);rows=words(new['port'],odd,even)
    old[0][2*len(odd)]+=dz0;rows[0][2*len(odd)]+=dz0+move[3]
    return new,dz0+move[3],np.array([[float(y-x) for x,y in zip(v,w)] for v,w in zip(old,rows)])

def basis(grad,r,ends,b,order):
    zeros=np.zeros_like(grad);result=np.zeros((len(r),grad.shape[1]))
    for i,h in enumerate(ends):
        coeff=zeros.copy();coeff[i]=grad[i];B=BPoly.from_derivatives([b,h],[coeff,zeros]);sel=(r>=b)&(r<h)
        result[sel]+=B(r[sel],order)
    return result

def trig(th,odd,even,d):
    out=[]
    for c,fr in enumerate((odd,odd,np.r_[0,even])):
        fn=np.sin if c==1 else np.cos
        out.append(fn(th[:,None]*fr+np.pi*d/2)*np.asarray(fr,dtype=float)**d)
    return out

def physical_tangents(doc,meta,odd,even,r,th,eps=1e-8):
    b=float(Q(doc['radius']));ends=np.array([float.fromhex(h) for h in meta['initialization_ends_hex']])
    om=[trig(th,odd,even,j) for j in (0,1)];off=np.r_[0,np.cumsum([len(odd),len(odd),1+len(even)])];dr=[];dt=[]
    h=1/64
    for j in range(4):
        step=np.zeros(4);step[j]=h
        lam=Q(doc['lambda_ratio']);left=-h;right=h
        if j==0 and lam-Q(h)*SCALES[0]<Q(4,5):left=0.
        if j==0 and lam+Q(h)*SCALES[0]>Q(19,20):right=0.
        low=axes(doc,meta,odd,even,step*(left/h))[2];high=axes(doc,meta,odd,even,step*(right/h))[2]
        g=(high-low)/((right-left)*eps);vr=basis(g,r,ends,b,1);vt=basis(g,r,ends,b,0)
        dr.append(np.stack([om[0][c]@vr[:,off[c]:off[c+1]].T for c in range(3)],axis=-1))
        dt.append(np.stack([om[1][c]@vt[:,off[c]:off[c+1]].T for c in range(3)],axis=-1))
    return np.stack(dr,axis=2),np.stack(dt,axis=2)
