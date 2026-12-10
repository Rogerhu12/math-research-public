"""Fit a single spatially integrable correction across the entire attained cap interval."""
from pathlib import Path
import sys
import json
import numpy as np
from r940_continue_the_sixth_short_cap_movie_with_integrable_world_fields_guided_by_the_two_endpoint_orthonormal_tangent_frames import Family,FinalPair,Chart,Lattice,TAU,guard,direction
from r940_bound_the_true_waist_time_acceleration_and_the_interpolation_error_between_saved_time_extrema import waist_bounds,secant_envelope

class Joined(Family):
    def __init__(self,root,world,chart,known,ys,us,ts,m):
        super().__init__(root,world,chart,known,ys,us,ts,m)
        f,=root.rglob('actual-two-time-cap-fields.json');self.old=json.loads(f.read_text());self.end_priority=1.
        self.older_poles=np.zeros((2,2,3));self.older=[]
        if self.old['best'] is not None:
            q,=root.rglob('selected-two-time-frame-guided-cap-fields.npz');d=np.load(q);P=self.P if int(d['m'])==self.P.m else Lattice(self,world.d,int(d['m']))
            if not np.array_equal(P.centers,d['centers']):raise ValueError('changed prior world coordinates')
            self.older=[(P.a@row).reshape(-1,6,3) for row in d['coeff']]
            if P is not self.P:raise ValueError('different pole spline')
            self.older_poles=np.asarray([self.pole_basis@v for v in d['coeff']])
        self.base=[self.at(t) for t in self.s]
    def temporal_weights(self,t):return t,4*t*(1-t)
    def peak_weight(self,t):return 1+(self.end_priority-1)*t**6
    def target_stretch(self,t,S):return np.eye(2)
    def at(self,t,ids=None):
        X=super().at(t,ids)
        if not getattr(self,'older',None):return X
        a,b=self.older if ids is None else [q[ids] for q in self.older]
        return X+4*t*(1-t)*(a+(2*t-1)*b)
    def pole(self,C,t):
        return super().pole(C,t)+4*t*(1-t)*(self.older_poles[0]+(2*t-1)*self.older_poles[1])

def metrics(rows):return max(x['peak'] for x in rows),rows[-1]['peak'],guard(rows)
def allowed(new,old,foc=.994):
    a,b=new,old
    return a[0]<=max(foc,b[0])+1e-8 and a[1]>=min(.26,b[1])-1e-8 and a[2]<=max(1.00001,b[2])+1e-8 and a[3]>=min(.99999,b[3])-1e-8

def envelope(M,C,time_bounds):
    # The waist constants are directed. Endpoint world evaluations here remain floating samples.
    ids=np.arange(0,len(M.y),4);A=M.left[ids,1:3];L=np.linalg.inv(np.linalg.cholesky(A@A.swapaxes(1,2)))
    matnorm=lambda x:np.linalg.svd(x,compute_uv=False)[:,0]
    add=M.increments(C);y=M.y[ids];a,r,_,_=M.w;g=(1-y)*(1+y+y*y);chy=9*y*y*g*g/a[ids];ch=g**3/r[ids]
    extra=M.previous[ids,1:3]+add[1][ids,1:3];odd=np.zeros_like(extra)
    if M.older:extra+=M.older[0][ids,1:3];odd=M.older[1][ids,1:3]
    fixed=8*matnorm(L@extra);variable=24*matnorm(L@odd);k=matnorm(L);cache={}
    def point(t):
        if t not in cache:
            J=M.at(t)[ids,1:3]+M.varying([q[ids,1:3] for q in add],t);cache[t]=L@J
        return cache[t]
    results=[]
    for size in (8,16,32,64):
        ev=0.;upper=0.
        for j in range(size):
            t=j/size;u=(j+1)/size;idx0=(j*len(time_bounds))//size
            idx1=((j+1)*len(time_bounds)+size-1)//size;P,V=time_bounds[idx0:idx1].max(axis=0)
            M2=k*np.hypot(chy*P,ch*V)+fixed+max(abs(2*t-1),abs(2*u-1))*variable
            lo=point(t);hi=point(u);cap=secant_envelope(lo,hi,M2,1/size);upper=max(upper,float(cap.max()))
            ev=max(ev,float(abs(np.linalg.eigvalsh(lo@lo.swapaxes(1,2))-1).max()),float(abs(np.linalg.eigvalsh(hi@hi.swapaxes(1,2))-1).max()))
        results.append((size,ev,upper))
    return results

def main(root,out):
    out.mkdir(exist_ok=True);f,=root.rglob('actual-distributed-global-two-cap-fields.npz');world=FinalPair(root,f);f,=root.rglob('actual-regular-complete-material-disk-on-the-selected-cap-worlds.npz');q=np.load(f)['chart'];m=Chart()
    a,=root.rglob('actual-short-cap-movie.json');b,=root.rglob('actual-two-time-cap-fields.json');z=json.loads(b.read_text());base=json.loads(a.read_text())
    ts=np.unique(np.r_[np.linspace(0,1,9),[v[1] for v in base['time_exchange']],[v[1] for v in z['extrema']]])
    ys=np.unique(np.r_[0.,(np.arange(85)+.497)/85,np.arange(32,512,6)/512,1-2.5e-7]);us=TAU*(np.arange(101)+.517)/101
    M=Joined(root,world,m,q,ys,us,ts,4);C=np.zeros((2,len(M.P.centers),3));rows,E,F=M.scan(C,True)
    print('SELECTED PARENT AT CHANGED WORK STATIONS',metrics(rows),flush=True);history=[];stack=[];ex=[];trust=.0015
    for j in range(12):
        if j in (0,6):
            more=M.exchange(C);ex.extend(more)
            if more:rows,E,F=M.scan(C,True)
        group,last,before=metrics(rows);M.end_priority=max(1.,group/max(last,1.e-12));d=direction(M,C,E,F,trust);accept=False
        if d is not None:
            for k in range(9):
                v=C+2.**-k*d;rr,ee,ff=M.scan(v,False);all_peak=max(z['peak'] for z in rr)
                if all_peak>group-2e-7 or rr[-1]['peak']>last-8e-8 or max(max(z['focal']) for z in rr)>max(.993,before[0])+1e-9:continue
                rr,ee,ff=M.scan(v,True);pk,ph,g=metrics(rr)
                if not allowed(g,before):continue
                C,rows,E,F=v,rr,ee,ff;stack.append(C.copy());history.append((j,k,pk,ph,g));accept=True;print('TERMINAL AND INTERIOR STEP',history[-1],flush=True);break
        trust=np.clip(trust*(1.14 if accept else .47),.00002,.0024)
    yy=np.unique(np.r_[0.,(np.arange(123)+.713)/123,np.arange(512)[::4]/512,1-1.8e-7]);uu=TAU*(np.arange(131)+.719)/131
    full=Joined(root,world,m,q,yy,uu,np.unique(np.r_[np.linspace(0,1,17),M.s]),4);zero=np.zeros_like(C)
    parent,_,_=full.scan(zero,True);peak,tip,bg=metrics(parent);best=None;held=[];selected=zero.copy();final=parent
    expected=max(x['peak'] for x in z['final'])
    if peak<expected-2e-7:raise ValueError(('genuine intermediate parent',peak,expected))
    for j,D in enumerate(stack):
        rr,_,_=full.scan(D,True);p,t,g=metrics(rr);held.append((j,p,t,g))
        if p<peak and t<tip and allowed(g,bg,.995):
            peak,tip,selected,best,final=p,t,D,j,rr
            np.savez_compressed(out/'terminal-and-interior-fixed-metric-field.npz',coeff=D,m=4,centers=full.P.centers,D0=world.D)
    W=waist_bounds(root);time=envelope(full,selected,W)
    data=dict(base=metrics(parent),best=best,held=held,work=history,extrema=ex,final=final,waist_second_derivative=W.tolist(),finite_spatial_time_bounds=time)
    (out/'actual-moving-terminal-full-short-movie.json').write_text(json.dumps(data));print('SELECTED MOVING TERMINAL',json.dumps(data),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
