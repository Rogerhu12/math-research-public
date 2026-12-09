"""Balance the two signed normal radii after the actual conformal return.

The proposals use the normal cut-time shift along parallel surfaces.
Independent tests rebuild the moved points and normals and evaluate
every ordered finite secant directly.
"""
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import minimize_scalar
from shoot_actual_periods_and_project_contact import Base,Bank
from anchored_anisotropic_radius import old
from special_conformal_after_periods_and_area import Model,compiler,R
from constant_area_parallel_repair import report
from harm_world import Periods

class Parallel:
    def __init__(self,sec,model):
        self.sec=sec;self.f=model
        self.upper=np.maximum(model.k[:,1],model.ball[:,1])
        self.lower=np.minimum(model.k[:,0],model.ball[:,0])
        self.area=model.area.sum()
    def at(self,b):
        f=self.f
        par,w,gn,wt,gamma=f.raw(b);n=f.n
        M=gamma*(f.area@(f.H/w[:n]-gn[:n]/w[:n]**2))
        high=((w*self.upper+gn)/gamma).max();low=-((w*self.lower+gn)/gamma).min()
        v=(gamma/w)[:,None,None]*self.sec.T
        dv=self.sec.D-(gn/w)[:,None,None]*self.sec.T
        W=self.sec.st.Q
        a=W@v;h=W@dv
        AA=a@a.transpose(0,2,1);AH=a@h.transpose(0,2,1);HH=h@h.transpose(0,2,1)
        # Common orthogonal world factor drops from both tangents and normal derivatives.
        def cost(d,stats=False):
            scale=np.sqrt(self.area/(self.area+2*d*M))
            k=max(high/(1-d*high),low/(1+d*low))*R/scale
            G=(AA+d*(AH+AH.transpose(0,2,1))+d*d*HH)*scale**2
            half=(G[:,0,0]+G[:,1,1])/2
            spread=np.hypot((G[:,0,0]-G[:,1,1])/2,G[:,0,1])
            e=max(1.-(half-spread).min(),(half+spread).max()-1.)
            z=6*max(0.,k-.992)+.055*e+1.2*abs(scale*M/self.M0-1.)+.15*abs(d)
            return (z,e,k,scale,scale*M/self.M0-1) if stats else z
        # Equalizing the two signed cuts supplies a candidate even if a
        # nonsmooth spectral maximum occurs exactly there.
        bal=np.clip((1/high-1/low)/2,-.006,.006)
        grid=np.array([-.006,0.,.006,bal,minimize_scalar(cost,bounds=(-.006,.006),method='bounded',options={'xatol':4e-6}).x])
        d=min(grid,key=cost)
        return float(d),cost(d,True)
    def exact(self,b,d):
        f=self.f;n=f.n;sec=self.sec
        par,w,gn,wt,gamma=f.raw(b)
        X=(f.x-f.r2[:,None]*par)/w[:,None]
        N=sec.N-2*f.nx[:,None]*par-X*gn[:,None]
        M=gamma*(f.area@(f.H/w[:n]-gn[:n]/w[:n]**2))
        scale=np.sqrt(self.area/(self.area+2*d*M))
        Y=scale*(gamma*X+d*N)
        T=scale*((gamma-d*gn)[:,None,None]*sec.T/w[:,None,None]+d*sec.D)
        G=sec.st.Q@(T@T.transpose(0,2,1))@sec.st.Q.transpose(0,2,1)
        e=np.linalg.eigvalsh(G);err=max(1.-e[:,0].min(),e[:,1].max()-1.)
        kval=(w[:,None]*f.k+gn[:,None])/gamma
        kval=kval/(1.-d*kval)/scale
        secant=np.empty_like(kval)
        self.fun(len(Y),np.ascontiguousarray(Y),np.ascontiguousarray(N),secant)
        kh=np.max(abs(kval))*R;kb=np.max(abs(secant))*R
        ht=Periods(T[:n].reshape(*sec.st.sh,2,3)).H;rt=np.sqrt(np.linalg.det(ht))
        return np.array([err,kh,kb,scale*M/self.M0-1.,np.log(ht[0,0]/rt),ht[0,1]/rt,scale]),sec.q[[np.argmax(abs(kval))//2,np.argmax(abs(secant))//2]]

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);fun=compiler();base=Base(p)
    a=np.load(p/'first_world_and_common_tensor_on_the_released_equal_area_torus.npz')
    sh=np.load(p/'period_shooting_and_geometry_on_the_released_torus.npz')
    prev=np.load(p/'exactly_area_neutral_gauss_supports_after_the_two_period_return.npz')
    mob=np.load(p/'complete_special_conformal_torus_with_fixed_area_and_both_marked_periods.npz')
    yy=PchipInterpolator(sh['times'],sh['controls'],axis=0);ww=PchipInterpolator(prev['time'],prev['control'],axis=0)
    bb=PchipInterpolator(mob['times'],mob['beta'],axis=0);span=float(mob['global_control_span'])
    meta=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
    marks=np.array(meta['exact_material_labels']);nm=len(marks);extra=np.unique(prev['feet'][::5,1].reshape(-1,2),axis=0)
    def bank(sh,off):return Bank(base,sh,off,np.vstack((extra,marks)),float(a['common_scalar']),a['tensor'])
    def get(bank,t):
        y=yy(t);sec=old(bank.at(t),y,ww(t),prev['axes']);sec.incoming=y
        mod=Model(sec,fun,span,base,t,nm,sec.x[-nm:],meta['signed_measures'])
        z=Parallel(sec,mod);z.fun=fun
        return z
    raw=mob['prices'][:,1];rate=raw[:,1:3].max(axis=1)
    active=mob['held'][rate>.994]
    ts=np.unique(np.r_[mob['times'],active,mob['held'][np.argsort(-raw[:,0])[:19]]])
    work=bank((31,39),.794);rr=get(work,0.);M=rr.f.area@rr.f.H
    out=[];exc=[];xx=[]
    for t in ts:
        z=get(work,t);z.M0=M;b=bb(t)
        if t<=1/16 or t==1.:out.append(np.zeros(4));exc.append(False);xx.append(0);continue
        d,v=z.at(b);basecost=v[0];did=False
        # Reopen the conformal parameters only on the missed contacts or
        # high-error phases, where the post-parallel balance can alter the choice.
        if v[2]>.9945 or v[1]>.56:
            for size in (.026,.012):
                options=[(b,d,v)]
                for direction in np.r_[np.eye(3),-np.eye(3)]:
                    b1=np.clip(b+size*direction,-.18,.18);d1,v1=z.at(b1)
                    options.append((b1,d1,v1))
                b,d,v=min(options,key=lambda q:q[2][0])
            did=v[0]<basecost-1.e-6
        out.append(np.r_[b,d]);exc.append(did);xx.append(v[2])
    c=np.rint(np.asarray(out)*2**38)/2**38
    if np.any(abs(c[:,3])>.00600000001):raise ArithmeticError('parallel window')
    smooth=PchipInterpolator(ts,c,axis=0);fine=bank((47,57),.447);r0=get(fine,0.);Mfine=r0.f.area@r0.f.H
    ht=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2,(np.arange(157)+.714)/157]);rows=[];foot=[]
    for t in ht:
        z=get(fine,t);z.M0=Mfine;x=smooth(t);v,ft=z.exact(x[:3],x[3]);rows.append(v);foot.append(ft)
    rows=np.array(rows);h=abs(rows[:,4:6]-rows[0,4:6]).max(axis=0)
    result=dict(nodes=len(ts),held=len(ht),sites=len(fine.q),new_beta_corrections=int(sum(exc)),
         offset_range=[c[:,3].min(),c[:,3].max()],independent_max=abs(rows[:,:4]).max(axis=0).tolist(),
         marked_period_drift=h.tolist(),end_controls_exactly_zero=bool(not np.any(c[[0,-1]])),
         largest_work_cut_prediction=max(xx))
    print('post-conformal balanced parallel actual signed curvature and every pair',result,flush=True)
    np.savez_compressed(o/'balanced_signed_parallel_after_the_conformal_marked_period_return.npz',
                       times=ts,beta_and_d=c,held=ht,price=rows,feet=foot,active=exc)
    report(o,'balanced_final_parallel_with_actual_rebuilt_normals_ordered_secants_and_periods.json',result)
if __name__=='__main__':main()
