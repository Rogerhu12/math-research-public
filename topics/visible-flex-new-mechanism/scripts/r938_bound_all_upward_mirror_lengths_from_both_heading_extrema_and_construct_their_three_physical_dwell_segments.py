"""Bound the complete length range of upward mirror arcs, including arbitrary curvature reversals."""
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import hashlib
import json
import sys
import time
import numpy as np
from flint import arb, fmpq, ctx
from scipy.special import ellipeinc

ctx.prec=112
def ar(x):
    f=Fraction(str(x))
    return arb(fmpq(f.numerator,f.denominator))
def hull(a,b):
    return a.union(b)
def bounds(q):
    return (np.nextafter(float(q.lower()),-np.inf),np.nextafter(float(q.upper()),np.inf))
class I:
    def __init__(self,l,h=None):
        self.l=l;self.h=l if h is None else h
    @classmethod
    def ball(cls,v):return cls(*bounds(v))
    def __neg__(self):return I(-self.h,-self.l)
    def __add__(self,b):
        if not isinstance(b,I):b=I(b)
        return I(np.nextafter(self.l+b.l,-np.inf),np.nextafter(self.h+b.h,np.inf))
    __radd__=__add__
    def __sub__(self,b):return self+(-b)
    def __mul__(self,b):
        if not isinstance(b,I):b=I(b)
        m,n=np.broadcast_arrays(self.l*b.l,self.h*b.h)
        a=np.minimum(np.minimum(m,n),np.minimum(self.l*b.h,self.h*b.l))
        z=np.maximum(np.maximum(m,n),np.maximum(self.l*b.h,self.h*b.l))
        return I(np.nextafter(a,-np.inf),np.nextafter(z,np.inf))
    __rmul__=__mul__
    def norm_floor(self):return np.maximum(0,np.maximum(self.l,-self.h))

def waist():
    pi=arb.pi();b=ar('.37');R=ar('1.17')
    def q(x):
        if x<=ar('.09'):return arb(1)
        base=ar('.12')*x.cos()**128+ar('.004')*x.cos()**4
        if x>=ar('.12'):return base
        t=(x-ar('.09'))/ar('.03')
        step=1/(1+(1/t-1/(1-t)).exp())
        return 1+step*(base-1)
    # The transition endpoints are imposed as exact rationals. Interior calls use the indicated smooth piece.
    mass=arb(0);co=arb(0);si=arb(0)
    for l,h,n,mode in [(ar(0),ar('.09'),64,0),(ar('.09'),ar('.12'),320,1),(ar('.12'),pi/2,2048,2)]:
        prev=arb(1) if mode<2 else ar('.12')*l.cos()**128+ar('.004')*l.cos()**4
        for j in range(n):
            a=l+(h-l)*j/n;z=l+(h-l)*(j+1)/n
            if mode==0:nxt=arb(1)
            elif j+1==n and mode==1:nxt=ar('.12')*z.cos()**128+ar('.004')*z.cos()**4
            elif mode==2:nxt=ar('.12')*z.cos()**128+ar('.004')*z.cos()**4
            else:nxt=q(z)
            v=hull(nxt,prev)*(h-l)/n
            mass+=v;co+=v*hull(a,z).cos();si+=v*hull(a,z).sin();prev=nxt
    A=b+(R-b)*pi/2*co/mass;B=b+(R-b)*pi/2*si/mass
    pmax=R*(ar('.22')*ar('.30')).cosh();dv=ar('.22')*R*(ar('.22')*ar('.30')).sinh()
    vmin=R*ar('.22')**2*ar('.27')
    # True left axis uses a small local characteristic cone (normalized material width .08).
    # At its base |theta_waist|<=.08/(.37/1.17), so Q is below the following bound.
    delta=ar('.08')/(b/R)
    q0=ar('.12')*delta.sin()**128+ar('.004')*delta.sin()**4
    rr=b/R+(1-b/R)*q0/(2*mass/pi)
    local=1/(1/rr**2-dv**2).sqrt()
    if not (delta<pi/2-ar('.12') and local<ar('.32') and ar('.32')*ar('.066')<ar('.08')):raise ValueError('Long axis comparison cone')
    rrshort=b/R+(1-b/R)/(2*mass/pi)
    if not (ar('10.73')*ar('.066')<ar('.09')*rrshort):raise ValueError('Short axis outside circular domain')
    longturn=hull(b/R*vmin,local*dv)
    shortturn=hull(rrshort*vmin,(rrshort*dv).asin())
    inc0=R*ar('.22')**2*ar('.27')**2/2
    inc1=pmax-R
    dl=hull((ar('.32')*dv).cos()*b/R*inc0,local*inc1)
    ds=hull(rrshort*inc0,rrshort*inc1)
    # At the short mirror horizontal radial speed is exactly rho_star p'. At the long mirror use
    # sin(theta)>=theta cos(theta_max), theta>=b p'/R and theta<=local*p'.
    return [(A+dl,hull(ar('.30')*longturn.cos(),ar('.30')),longturn),
            (B+ds,hull(ar('.30')*shortturn.cos(),ar('.30')),shortturn)]

def cap(S,h,alpha,H):
    pi=arb.pi();n=128;w=alpha/h
    e=arb(0)
    for j in range(n):
        seg=alpha*hull(ar(j)/n,ar(j+1)/n)
        e+=(1-(h*seg.sin())**2).sqrt()*alpha/n
    return [(S*e,H-S*h*(1-alpha.cos()),-(h*alpha.sin()).acos()),
            (S*h*w.sin(),H-S*h*(1-w.cos()),w-pi/2)]

class Cells:
    def __init__(self,n):
        pi=arb.pi()
        grid=[hull(-pi/2+pi*j/n,-pi/2+pi*(j+1)/n) for j in range(n)]
        v=np.arange(n);self.n=n
        rows=v[:,None];cols=v[None,:]
        def tbl(a,ix):
            pairs=np.array([bounds(b) for b in a]);return I(pairs[:,0][ix],pairs[:,1][ix])
        self.m=tbl(grid,rows);self.M=tbl(grid,cols)
        self.fm=[tbl([-x.cos() for x in grid],rows),tbl([x.sin() for x in grid],rows)]
        self.fM=[tbl([-x.cos() for x in grid],cols),tbl([x.sin() for x in grid],cols)]
        cen=[hull(-pi/2+pi*j/(2*n),-pi/2+pi*(j+2)/(2*n)) for j in range(2*n-1)]
        self.tc=[tbl([x.sin() for x in cen],rows+cols),tbl([x.cos() for x in cen],rows+cols)]
        # w=(M-m)/2 on cells with M>=m. The last cell includes the endpoint pi/2.
        wc=[hull(pi*max(0,j-1)/(2*n),pi*min(n,j+1)/(2*n)).cos() for j in range(n)]
        self.cw=tbl(wc,np.maximum(cols-rows,0));self.order=rows<=cols
    def envelope(self,z0,z1,r):
        t0=z0[2];t1=z1[2];D=[I.ball(z1[j]-z0[j]) for j in range(2)]
        k=I.ball(r);a=I.ball(t0);b=I.ball(t1)
        shift=[I.ball(t1.cos()-t0.cos()),I.ball(t0.sin()-t1.sin())]
        res=[];most=0
        for sgn in [1,-1]:
            length=k*((self.M-self.m)*2+(a-b)*sgn)
            rem=[D[j]-k*((self.fM[j]-self.fm[j])*2+shift[j]*sgn) for j in range(2)]
            # Necessary direction and vertical inequalities of the residual positive measure.
            x,y=rem
            feasible=self.order & (self.m.l<=np.minimum(a.h,b.h)) & (self.M.h>=np.maximum(a.l,b.l))
            feasible&=(y.h>=0)&((x*(-self.fm[0])-y*self.fm[1]).h>=0)&((y*self.fM[1]+x*self.fM[0]).h>=0)
            ab=np.nextafter(np.maximum(0,np.nextafter(x.norm_floor()**2,-np.inf)+np.nextafter(y.norm_floor()**2,-np.inf)),-np.inf)
            norm=np.nextafter(np.sqrt(np.maximum(0,ab)),-np.inf)
            proj=x*self.tc[0]+y*self.tc[1]
            feasible&=proj.h>=0
            top=np.full(np.broadcast_shapes(self.m.l.shape,self.M.l.shape),np.inf)
            np.divide(proj.h,self.cw.l,out=top,where=self.cw.l>0)
            top=np.nextafter(top,np.inf)
            feasible&=top>=norm
            if feasible.any():
                bot=np.min(np.nextafter(length.l+norm,-np.inf)[feasible]);high=np.max(np.nextafter(length.h+top,np.inf)[feasible])
                res.append([float(bot),float(high)])
            most+=int(feasible.sum())
        if not res:return dict(cells=0,lower=None,upper=None)
        lo=min(a for a,b in res);hi=max(b for a,b in res)
        return dict(cells=most,lower=lo,upper=hi if np.isfinite(hi) else None)

def one_candidate(z0,z1,r,N):
    m=np.linspace(-np.pi/2+.001,min(z0[2],z1[2]),N)[:,None]
    M=np.linspace(max(z0[2],z1[2]),np.pi/2-.001,N)[None,:]
    c=(m+M)/2;w=(M-m)/2
    stacks=[]
    for sign in [1,-1]:
        C=r*(2*(M-m)+sign*(z0[2]-z1[2]))
        rx=z1[0]-z0[0]-r*(2*(np.cos(m)-np.cos(M))+sign*(np.cos(z1[2])-np.cos(z0[2])))
        rz=z1[1]-z0[1]-r*(2*(np.sin(M)-np.sin(m))+sign*(np.sin(z0[2])-np.sin(z1[2])))
        lo=C+np.hypot(rx,rz);hi=C+(rx*np.sin(c)+rz*np.cos(c))/np.cos(w)
        ok=(hi>lo)&(rz>=0)&(rx*np.cos(m)>=rz*np.sin(m))&(rz*np.sin(M)>=rx*np.cos(M))
        if ok.any():
            full=lambda v:np.broadcast_to(v,ok.shape)[ok]
            stacks.append(np.column_stack([full(m),full(M),full(C),full(rx),full(rz),full(lo),full(hi),np.full(ok.sum(),sign)]))
    return np.concatenate(stacks) if stacks else np.zeros((0,8))

def build(z,z1,row,r,L):
    m,M,C,rx,rz,lo,hi,order=row;c=(m+M)/2;w=(M-m)/2;rest=L-C
    T=lambda a:np.array([np.sin(a),np.cos(a)])
    F=lambda a:np.array([-np.cos(a),np.sin(a)])
    base=np.array([rx,rz])/rest
    normal_component=base@T(c);cross_component=base@np.array([np.cos(c),-np.sin(c)])
    arc=c+np.arcsin(np.clip(cross_component,-1,1))
    fraction=(normal_component-np.cos(w))/(np.cos(arc-c)-np.cos(w))
    top=(1+cross_component/np.sin(w))/2
    mass=rest*np.array([(1-fraction)*(1-top),fraction,(1-fraction)*top])
    lowfirst=order>0;points=[np.array(z[:2])];pieces=[]
    def piece(a,b,stay=0):
        if stay:
            x=points[-1]+stay*T(a);length=stay
        else:
            x=points[-1]+r*np.sign(b-a)*(F(b)-F(a));length=r*abs(b-a)
        points.append(x);pieces.append([float(a),float(b),float(length)])
    ends=[m,arc,M] if lowfirst else [M,arc,m];weights=mass if lowfirst else mass[::-1]
    piece(z[2],ends[0])
    for j,a in enumerate(ends):
        piece(a,a,weights[j])
        if j<2:piece(a,ends[j+1])
    piece(ends[-1],z1[2])
    return dict(length=L,radius=r,extrema=[m,M],visit_order=int(order),pieces=pieces,points=np.array(points).tolist(),
                min_atom=float(mass.min()),end_error=float(np.linalg.norm(points[-1]-z1[:2])),length_error=abs(sum(v[2] for v in pieces)-L))

def actual(z,upper,r):
    rows=[one_candidate(z[i],upper[i],r,109) for i in range(2)]
    if min(map(len,rows))==0:return None
    commonlo=max(np.min(g[:,5]) for g in rows);commonhi=min(np.max(g[:,6]) for g in rows)
    if commonhi<=commonlo:return None
    best=None
    for length in np.linspace(commonlo, min(commonhi,commonlo+1),91):
        chosen=[];sides=[]
        for g in rows:
            slack=np.minimum(length-g[:,5],g[:,6]-length)
            ix=int(np.argmax(slack));chosen.append(g[ix]);sides.append(slack[ix])
        if min(sides)>1e-7 and (best is None or min(sides)>best[0]):best=(min(sides),length,chosen)
    if best is None:return None
    return [build(z[i],upper[i],best[2][i],r,best[1]) for i in range(2)]

def main():
    start=time.perf_counter_ns();cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    left=waist();S,h=ar('.94'),ar('.47')
    native=cfg['native'];frozen=np.column_stack((native['ends'],np.asarray(native['theta'])-np.pi/2))
    doc=dict(true_left=[[[float(a),float(b)] for a,b in map(bounds,row)] for row in left],families=[],actual_pairs=[])
    def emit(kind,row):print('ALL_UPWARD_MIRROR_ARCS',kind,json.dumps(row,allow_nan=False),flush=True)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        p=out/'next.json';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save();emit('true_left',doc['true_left'])
    cells=Cells(cfg['cells']);eps=ar('0.000001')
    scale=(left[0][0]**2+left[0][1]**2).sqrt()/5
    for name,r in [('requested',ar('.339')),('diameter_lower',ar(cfg['diameter_radius']))]:
        if name=='diameter_lower' and not (scale>r):raise ValueError('Diameter lower bound on the true shoulder does not cover this radius')
        for flip in [False,True]:
            for lo,hi,hlo,hhi in cfg['hard_boxes']:
                a=hull(ar(lo),ar(hi));H=hull(ar(hlo),ar(hhi));ends=cap(S,h,a,H)
                # Every true cap point has Z=H-Sh+Sh*cos(eta)*cos(psi), |eta|<=alpha, |psi|<=alpha/h.
                # Its first coordinate is at most S*alpha, or S*h after swapping the physical horizontal axes.
                cap_zmin=H-S*h+S*h*a.cos()*(a/h).cos()
                delta_x=left[0][0]-(S*h if flip else S*a)
                delta_z=cap_zmin-left[0][1]
                if not (delta_x>0 and delta_z>0):raise ValueError('Hard rim distance projection not separated')
                far=(delta_x**2+delta_z**2).sqrt()
                if flip:ends=ends[::-1]
                arcs=[cells.envelope(left[i],ends[i],r) for i in range(2)]
                contradictions=[]
                for i,j in [(0,1),(1,0)]:
                    z,y=arcs[i],arcs[j]
                    if z['lower'] is not None and y['upper'] is not None:
                        q=arb(fmpq(*float(z['lower']).as_integer_ratio()))/arb(fmpq(*float(y['upper']).as_integer_ratio()))
                        if q>((1+eps)/(1-eps)).sqrt():contradictions.append(dict(long=i,short=j,squared_metric_error_lower=bounds((q*q-1)/(q*q+1))[0]))
                free=[]
                for ix,arc in enumerate(arcs):
                    if arc['upper'] is not None:
                        q=far/arb(fmpq(*arc['upper'].as_integer_ratio()))
                        if q>((1+eps)/(1-eps)).sqrt():free.append(dict(crossing_axis=ix,squared_metric_error_lower=bounds((q*q-1)/(q*q+1))[0]))
                case=dict(radius=name,flip=flip,cut_interval=[lo,hi],height_interval=[hlo,hhi],lengths=arcs,all_upward_pairs_excluded=bool(contradictions or any(v['cells']==0 for v in arcs)),witnesses=contradictions,
                    furthest_rim_to_other_rim_lower=bounds(far)[0],any_registration_witnesses=free)
                doc['families'].append(case);emit('box',case)
    for a,H in cfg['designs']:
        for flip in [False,True]:
            al=float(a);high=float(H);s=.94;q=.47
            target=np.array([[s*ellipeinc(al,q*q),high-s*q*(1-np.cos(al)),-np.arccos(q*np.sin(al))],[s*q*np.sin(al/q),high-s*q*(1-np.cos(al/q)),al/q-np.pi/2]])
            if flip:target=target[::-1]
            pair=actual(frozen,target,cfg['construction_radius'])
            row=dict(cut=al,height=high,flip=flip,found=pair is not None)
            if pair:
                obj=out/f'actual-two-reversing-mirrors-{len(doc["actual_pairs"]):02}.json';obj.write_text(json.dumps(pair,allow_nan=False)+'\n')
                row.update(length=pair[0]['length'],minimum_dwell=min(x['min_atom'] for x in pair),closure=max(x['end_error'] for x in pair),file=obj.name,sha256=hashlib.sha256(obj.read_bytes()).hexdigest())
            doc['actual_pairs'].append(row);emit('actual',row)
    doc['status']='complete';save()

if __name__=='__main__':main()
