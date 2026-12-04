"""Test previously unused tilted geodesics of one saved small-core input; never refit its world seed."""
import json
import sys
import time
import hashlib
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from r938_use_an_exact_noncircular_core_and_read_all_remaining_registered_meridian_frames import Core

TAU=2*np.pi

def norm(x):
    return np.linalg.norm(x,axis=-1)

def plain(v):
    if isinstance(v,dict):return {k:plain(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)):return [plain(x) for x in v]
    if isinstance(v,np.ndarray):return v.tolist()
    if isinstance(v,np.generic):return v.item()
    return v

def verify(path,row):
    with path.open('rb') as h:
        if path.stat().st_size!=row['bytes'] or hashlib.file_digest(h,'sha256').hexdigest()!=row['sha256']:
            raise ValueError('Changed paid input '+str(path))

class SavedPolarClock:
    def __init__(self,row):
        self.a,self.b,self.cut=map(lambda x:float(Fraction(x)),row['abc_exact'])
        self.co=np.asarray(row['finite_q_correction'])
        self.powers=np.arange(5,8)
        self.knots=np.array([np.sqrt(self.cut),1.])
    def jet(self,x):
        x=np.asarray(x);w=1-self.cut;y=np.maximum(0.,(x-self.cut)/w)
        q=self.a+self.b*x;d=x*0+self.b;dd=x*0
        for j,c in zip(self.powers,self.co,strict=True):
            q=q+c*y**j;d=d+c*j*y**(j-1)/w;dd=dd+c*j*(j-1)*y**(j-2)/w**2
        return q,d,dd
    def geometry(self,r):
        r=np.asarray(r);q,d,dd=self.jet(r*r);x=r*r
        return r/q,1-2*x*d/q,4*(q*(d+x*dd)-x*d*d)

class ClockRead:
    def __init__(self,g,order):
        self.g=g;self.r0=np.sqrt(g.cut);r=[];weights=[]
        x,w=np.polynomial.legendre.leggauss(order)
        for a,b in zip(g.knots[:-1],g.knots[1:]):
            r.extend((a+b)/2+(b-a)*x/2);weights.extend((b-a)*w/2)
        self.r=np.asarray(r);self.w=np.asarray(weights);self.q=g.jet(self.r**2)[0]
        self.p=self.r/self.q
        values=[float(g.geometry(np.array([a]))[0][0]) for a in g.knots]
        for a,b in zip(g.knots[:-1],g.knots[1:]):
            z=minimize_scalar(lambda r:r/float(g.jet(r*r)[0]),bounds=(a,b),method='bounded',
                options={'xatol':2e-13})
            values.append(float(z.fun))
        self.minimum_sampled_p=min(values);self.maximum_c=.99999*self.minimum_sampled_p
        if np.any(self.q<=0) or self.maximum_c<=0:raise ValueError('Invalid positive clock')
    def data(self,c):
        mu=np.sqrt(1-(c/self.p)**2)
        return (float(np.sum(self.w*c*self.q/(self.r*self.r*mu))),
                float(np.sum(self.w/(self.q*mu))))
    def solve(self,shift):
        target=abs(shift);top=self.data(self.maximum_c)[0]
        if top<=target:return dict(available=False,largest_angle=top,requested=target)
        c=brentq(lambda c:self.data(c)[0]-target,0.,self.maximum_c,xtol=3e-15,rtol=1e-14)
        c=np.copysign(c,shift);angle,length=self.data(c)
        return dict(available=True,c=float(c),arrival=angle,length=length,
            arrival_error=angle-shift,minimum_sampled_p=self.minimum_sampled_p)

def orthogonal_frame(T,e):
    original_T=T.copy();original_e=e.copy()
    e=e/norm(e)[:,None];T=T-np.sum(T*e,axis=-1)[:,None]*e;T=T/norm(T)[:,None]
    return T,e,dict(tangent=float(np.max(norm(T-original_T))),azimuth=float(np.max(norm(e-original_e))))

def loss(a,t,B):
    z=np.maximum(0.,a-B*t)
    return (a-np.sin(a)-z+np.sin(z))/B

def endpoint_projection(D,T0,T1,L,B,u,iterations):
    w=D/norm(D)[:,None];winner=None;all_peaks=[]
    for j in range(iterations+1):
        a=np.arccos(np.clip(np.sum(w*T0,axis=1),-1.,1.))
        b=np.arccos(np.clip(np.sum(w*T1,axis=1),-1.,1.))
        split=np.clip(.5+(a-b)/(2*B*L),0.,1.);t0=L*split;t1=L*(1-split)
        l0=loss(a,t0,B);l1=loss(b,t1,B)
        gap=np.sum(w*D,axis=1)-L+l0+l1;i=int(np.argmax(gap))
        row=dict(excess=float(gap[i]),label=int(i),angle=float(u[i]),support=w[i].tolist(),
            split=float(split[i]),left_angle=float(a[i]),right_angle=float(b[i]),
            left_turn_loss=float(l0[i]),right_turn_loss=float(l1[i]),direction_iteration=j,
            bare_projected_chord=float(np.dot(w[i],D[i])-L))
        all_peaks.append(row)
        if winner is None or row['excess']>winner['excess']:winner=row
        grad=D.copy()
        for ang,t,T in ((a,t0,T0),(b,t1,T1)):
            den=B*np.sin(ang);num=np.cos(np.maximum(0.,ang-B*t))-np.cos(ang)
            factor=np.divide(num,den,out=np.zeros_like(num),where=abs(den)>1e-10)
            grad-=factor[:,None]*T
        good=norm(grad)>1e-12
        w[good]=grad[good]/norm(grad[good])[:,None]
    return dict(B=B,winner=winner,directions_read=(iterations+1)*len(u),round_peaks=all_peaks,
        raw_chord_max=float(np.max(norm(D)-L)),
        endpoint_angle_excess=float(np.max(np.arccos(np.clip(np.sum(T0*T1,axis=1),-1,1))-B*L)))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());parent,coredata,out=map(Path,sys.argv[2:5])
    out.mkdir(exist_ok=True);started=time.perf_counter_ns()
    doc=dict(status='entered',new_clairaut_levels=[],old_pose_tests=0,old_geodesic_solves=0,
        old_world_fits=0,old_shoulder_PDE=0,old_trace_FFT=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-started
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        f=parent/cfg['shoulder_rim']['name'];verify(f,cfg['shoulder_rim'])
        with np.load(f,allow_pickle=False) as data:
            u=data['material_u'].copy();nine=data['full_shoulder_nine'].copy()
        if len(u)!=512 or nine.shape!=(3,3,512,3):raise ValueError('Wrong original shoulder trace dimensions')
        if np.max(abs(u-TAU*np.arange(512)/512))>4e-14:raise ValueError('Changed original angular registration')
        f=coredata/cfg['paid_core_summary']['name'];verify(f,cfg['paid_core_summary'])
        paid=json.loads(f.read_bytes())
        row=paid['new_metric_windows'][cfg['take_profile']]
        if row['profile']!=cfg['take_profile']:raise ValueError('Profile order changed')
        candidates=[v for v in paid['new_world_seeds'] if v['pose']['profile']==cfg['take_profile'] and v['actual']['valid']]
        chosen=min(candidates,key=lambda v:v['actual']['score'])
        pose=chosen['pose'];g=SavedPolarClock(row)
        core=Core(g,pose['H'],pose['h'],pose['psi'],pose['twist'])
        r0=float(np.sqrt(g.cut));p0=float(g.geometry(np.array([1.]))[0][0]);p1=float(g.geometry(np.array([r0]))[0][0])
        X0=nine[0,0];Ts0,e0,projection=orthogonal_frame(nine[1,0],nine[0,1]/p0)
        doc.update(saved_world_seed=chosen,fixed_metric=row,original_boundary_projection=projection,
            core_radius=r0,left_radius=p0,right_radius=p1,
            scope='These are the first nonzero tilted tests of this saved complete-core input. No old 480 core poses, meridian admission, spatial trial or shoulder development is repeated. The Gauss quadratures and double-precision end reads are diagnostics, not directed nonexistence certificates or existence proofs.')
        save()
        for n in cfg['quadrature_orders']:
            clock=ClockRead(g,n);level=dict(order=n,offsets=[])
            doc['new_clairaut_levels'].append(level);save()
            for steps in cfg['offsets']:
                shift=TAU*steps/len(u);data=clock.solve(shift)
                item=dict(offset=steps,clock=data);level['offsets'].append(item)
                if not data['available']:save();continue
                c,L=data['c'],data['length'];right_u=np.mod(u+shift,TAU)
                Z=core.physical(np.array([r0]),right_u)[:,0]
                Ts1,e1,pr=orthogonal_frame(Z[1],Z[2]/p1)
                T0=np.sqrt(1-(c/p0)**2)*Ts0+(c/p0)*e0
                T1=np.sqrt(1-(c/p1)**2)*Ts1+(c/p1)*e1
                item['right_boundary_projection']=pr
                item['budgets']=[endpoint_projection(Z[0]-X0,T0,T1,L,B,u,cfg['support_iterations'])
                    for B in (1/cfg['design_tube_radius'],5/pose['H'])]
                item['paired_original_index']=True
                save()
        doc['status']='first_saved_small_core_diagonals_measured'
    finally:
        save()
        print('SMALL_CORE_DIAGONAL_RESULT',json.dumps(plain({k:v for k,v in doc.items() if k!='new_clairaut_levels'}),allow_nan=False),flush=True)
        for row in doc['new_clairaut_levels']:
            print('SMALL_CORE_DIAGONAL_LEVEL',json.dumps(plain(row),allow_nan=False),flush=True)

if __name__=='__main__':main()
