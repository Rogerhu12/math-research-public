"""Check a literal four-layer continuous bridge in geometric ray coordinates and refine all signed contacts."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

import r940_certify_the_actual_six_material_witnesses_of_the_fourth_spherical_shape_and_its_nine_layer_full_positive_clock as directed
import r940_register_the_entire_changed_spherical_movie_by_smooth_landmark_fields_and_positive_maps_fixing_the_three_true_marks as reg

sel=reg.select


class Bridge:
    def __init__(self,root,cfg):
        def get(name):return np.load(next(root.rglob(name)))
        self.model=sel.bank.old.Actual(root,cfg)
        self.first=get('physical-shortcut-and-chord-correction.npz')
        self.two=get('physical-corrections-of-both-ends-and-recomputed-initial-diameter.npz')
        self.peak=get('time-local-focal-repair-on-the-two-changed-three-mark-endpoints.npz')
        self.fourth=get('actual-reselected-three-intrinsic-sides-and-both-changed-fourth-layer-spherical-sections.npz')
        self.clock=get('genuine-positive-registration-of-the-entire-landmark-matched-spherical-movie.npz')
        p=self.fourth['profiles'];self.times=p[:,0];self.profiles=p;self.cache={}
        st=self.two;split=int(st['split']);self.two_factors=np.r_[self.peak['field_scales'][0]*np.ones(split),self.peak['field_scales'][1]*np.ones(len(st['coeff'])-split)]
        self.axes=self.model.model.axes
        self.degs=np.array([int(i**.5) for i in range(len(self.axes))])

    def base(self,t,q):
        E=reg.frames(q);C,sec=self.model.get(float(t));u=np.zeros(len(q));gp=np.zeros((len(q),2));A=np.zeros((len(q),2,2));eye=np.eye(2)
        for k in range(self.degs.max()+1):
            ids=self.degs==k;axis=self.axes[ids];c=C[ids];d=q@axis.T
            tang=np.einsum('nri,jr->nji',E,axis)
            co=np.eye(k+1)[k];v=np.polynomial.legendre.legval(d,co)
            dv=np.polynomial.legendre.legval(d,np.polynomial.legendre.legder(co))
            ddv=np.polynomial.legendre.legval(d,np.polynomial.legendre.legder(co,2))
            u+=v@c;gp+=np.einsum('nj,nji,j->ni',dv,tang,c,optimize=True)
            A+=((v-d*dv)@c)[:,None,None]*eye+np.einsum('nj,nji,njk,j->nik',ddv,tang,tang,c,optimize=True)
        length=np.sqrt(u*u+np.sum(gp*gp,axis=1))
        n=(u[:,None]*q+np.einsum('nri,ni->nr',E,gp))/length[:,None]
        T=E/u[:,None,None]-q[:,:,None]*gp[:,None,:]/u[:,None,None]**2
        metric=reg.transpose(T)@T;b=A/(u*length)[:,None,None]
        dn=T@np.linalg.solve(metric,b);T=sec.s*T+sec.d*dn
        G=reg.transpose(T)@T;B=reg.transpose(T)@dn;L=np.linalg.inv(np.linalg.cholesky(G))
        return sec.s*q/u[:,None]+sec.d*n,n,np.sqrt(np.linalg.det(G)),T@reg.transpose(L),L@B@reg.transpose(L)

    def stages(self,t):
        if t in self.cache:return self.cache[t]
        w=self.peak;f=self.fourth;g=self.first;h=self.two;sp=int(h['split']);sp2=int(f['split'])
        times=[(g,t*g['coeff']),
               (h,h['coeff']*(self.two_factors*np.r_[(1-t)*np.ones(sp),t*np.ones(len(h['coeff'])-sp)])[:,None]),
               (w,w['directions']*(w['scalars']*np.exp(-.5*((t-w['time_centers'])/float(w['time_width']))**2))[:,None]),
               (f,f['directions']*(f['scalars']*np.r_[(1-t)*np.ones(sp2),t*np.ones(len(f['scalars'])-sp2)])[:,None])]
        entries=[]
        for j,(z,c) in enumerate(times):
            col=(6,8,10,4)[j]
            sq=[np.interp(t,self.times,self.profiles[:,k]) for k in (col,col+1)]
            entries.append((z['centers'],float(z['width']),c,sq))
        self.cache[t]=entries
        return entries

    def sample(self,t,q):
        S=self.base(t,q)
        for centers,width,c,sq in self.stages(t):
            S=sel.peakfit.parallel_layer(S,sel.mover.WorldFields(S[0],centers,width),c,sq)
        return S

    def prices(self,t,q):
        S=self.sample(t,q);K=np.linalg.eigvalsh(S[4]);return np.column_stack([-K[:,0],K[:,1],-np.sum(S[0]*S[1],axis=1)])

    def exact_parameters(self):
        return self.model,self.first,self.two,self.peak,self.fourth,self.clock


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    # Complete the independent chart rounding transfer and refine the true initial width,
    # with the original exact base moment roots at both physical endpoints.
    directed.main()
    report=json.loads((out/'directed-six-true-marks-and-the-four-layer-closed-spherical-bridge.json').read_text())
    r=report['audits'][-1]['diameter_upper']/10
    geom=Bridge(root,cfg);q=sel.bank.old.lat.loop.joint.sphere(cfg['scan_level'])[0]
    # Independent comparison against the material-coordinate evaluator at both endpoints.
    world=reg.Physical(root,cfg,geom.fourth);diff=[]
    for t in (0.,1.):
        qmat=q[::128];ray=geom.model.model.site(t,qmat)[1]
        a=geom.sample(t,ray);b=world(t,qmat)
        diff.append(np.max(abs(a[0]-b)))
    if max(diff)>5e-7:raise ArithmeticError(('geometric ray reconstruction',diff))
    sections=[];hits=[[],[],[]];blocks=cfg['scan_times'];minsep=cfg['separation']
    for t in np.linspace(0.,1.,blocks):
        values=np.vstack([geom.prices(t,z) for z in np.array_split(q,max(1,int(np.ceil(len(q)/1300))))])
        sections.append(values.max(axis=0))
        for k in range(3):
            chosen=[]
            for j in np.argsort(-values[:,k]):
                if all(np.linalg.norm(q[j]-q[h])>minsep for h in chosen):
                    hits[k].append((values[j,k],float(t),q[j].copy()));chosen.append(j)
                if len(chosen)==cfg['per_time']:break
    peaks=[[],[],[]]
    for k in range(3):
        taken=[]
        for val,t,z in sorted(hits[k],key=lambda x:-x[0]):
            if any(abs(t-u)<cfg['time_separation'] and np.linalg.norm(z-v)<minsep for u,v in taken):continue
            taken.append((t,z));E=reg.frames(z[None])[0];j=min(len(geom.times)-2,int(t*(len(geom.times)-1)))
            def arg(v):return reg.unit((z+E@v[1:])[None])
            def neg(v):return -geom.prices(float(v[0]),arg(v))[0,k]
            for a,b in [(max(0.,t-cfg['time_separation']),min(1.,t+cfg['time_separation']))]:
                # Keep each outer-normalization derivative break as an explicit separate trial.
                breaks=[a]+[x for x in geom.times if a<x<b]+[b]
                for lo,hi in zip(breaks,breaks[1:]):
                    seed=np.array([np.clip(t,lo,hi),0.,0.])
                    result=minimize(neg,seed,method='L-BFGS-B',
                              bounds=[(lo,hi),(-.22,.22),(-.22,.22)],options={'ftol':1e-13,'gtol':1e-8,'maxiter':45})
                    if np.isfinite(result.fun):peaks[k].append([-float(result.fun),float(result.x[0]),*arg(result.x)[0]])
            if len(taken)>=cfg['starts']:break
    best=[max(x,key=lambda v:v[0]) for x in peaks]
    print('DIRECT INDEPENDENT RAW PHYSICAL RAY PEAKS',r,diff,best,
          'normalized signed curvature extrema',r*np.array([v[0] for v in best[:2]]),
          'physical support surplus',-best[2][0]-r,flush=True)
    np.savez_compressed(out/'tight-fourth-layer-initial-diameter-and-refined-focal-support-contacts.npz',radius=r,
                        time=np.linspace(0.,1.,blocks),scan=sections,
                        neg=np.array(peaks[0]),pos=np.array(peaks[1]),support=np.array(peaks[2]),
                        source_reconstruction=diff)
if __name__=='__main__':main()
