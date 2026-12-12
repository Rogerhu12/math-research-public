"""Integrate ordered four-point moduli with true spherical physical-area weights and change the complete world."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.stats import qmc
from scipy.optimize import minimize

import r940_move_the_complete_physical_sphere_in_the_conformal_coordinates_fixed_by_its_three_actual_signed_witnesses as period
import r940_match_all_endpoint_pairs_by_their_intrinsic_intervals_and_move_the_endpoint_conformally as geom
chart=period.sphere_chart
old=period.old


def spinor(y):
    x,v,z=y.T
    return np.where((z>=0)[:,None],np.column_stack([1+z,x+1j*v]),np.column_stack([x-1j*v,1-z]))


def cross(a,b):
    return a[:,0]*b[:,1]-a[:,1]*b[:,0]


def ranked(y):
    a,b,c,d=[spinor(q) for q in y]
    rat=cross(d,a)*cross(b,c)/(cross(d,c)*cross(b,a))
    val=np.log(period.parity_lengths(rat))
    return np.hstack([np.clip(val-q,0,2) for q in (-3,-2,-1,0,1,2)])


def samples(seed,power):
    U=qmc.Sobol(8,scramble=True,seed=seed).random_base2(power).reshape(-1,4,2)
    z=2*U[:,:,0]-1;theta=2*np.pi*U[:,:,1]
    return np.stack([np.sqrt(1-z*z)*np.cos(theta),np.sqrt(1-z*z)*np.sin(theta),z],axis=2)


class PhysicalPoints:
    def __init__(self,model,t,angular,marks):
        self.rays=angular
        self.marks=marks
        n=angular.reshape(-1,3)
        X,J,N,A=geom.frame(model,t,n)
        self.X=X.reshape(angular.shape)
        self.dens=A.reshape(angular.shape[:2])
        self.mark_pos=geom.frame(model,t,marks)[0]
        self.angular=t


class Price:
    def __init__(self,model,points,level):
        n,faces=old.lat.loop.joint.sphere(level)[:2]
        X=geom.frame(model,points.angular,n)[0]
        yy,_,_,_,meta=chart.chart(n,faces,X,np.empty((len(n),0,3)))
        if meta[1] or abs(abs(meta[0])-1)>1e-6:raise ValueError(('chart fold',level,points.angular,meta))
        raw=points.rays.reshape(-1,3)
        y=np.vstack([chart.triangle_map(n,faces,yy,a)[0] for a in np.array_split(raw,1+len(raw)//1536)])
        y=y.reshape(points.rays.shape).transpose(1,0,2)
        ym=chart.triangle_map(n,faces,yy,points.marks)[0]
        self.marks=points.mark_pos
        self.zz=[ranked(y),ranked([np.broadcast_to(ym[0],y[0].shape),np.broadcast_to(ym[1],y[1].shape),y[2],y[3]])]
        self.points=points
        # The fourth-point value is independent of the chosen Mobius normalization.
        change=np.array([[1+.13j,.2-.19j],[.08+.14j,.9+.1j]])
        alt=ranked([period.mobius(change,q[:32])[0] for q in y])
        if np.max(abs(alt-self.zz[0][:32]))>2e-8:raise ValueError('cross ratio changed under a chart normalization')

    def value(self,b):
        vals=[];jacs=[]
        for q,test in zip([4,2],self.zz):
            X=self.points.X[:,-q:,:]
            dot=np.sum(X*X,axis=2)
            den=1+2*X@b+(b@b)*dot
            if den.min()<.05:raise ValueError('ambient pole')
            logw=np.sum(np.log(self.points.dens[:,-q:])-2*np.log(den),axis=1)
            w=np.exp(logw-logw.max());w/=w.sum()
            ld=-4*np.sum((X+dot[:,:,None]*b)/den[:,:,None],axis=1)
            m=w@test
            vals.extend(m);jacs.extend((test-m).T@(w[:,None]*ld))
        return np.array(vals),np.array(jacs)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    model=old.Actual(root,cfg)
    m=np.load(next(root.rglob('sparse-directed-two-step-marked-physical-witnesses.npz')))
    idx=[int(np.flatnonzero(m['indices']==v)[0]) for v in [3,189]]
    marks=old.lat.unit(m['material'][idx]);z=np.zeros(3)
    n,w=old.lat.loop.joint.quad(cfg['measure_order'])
    ts=[0.,1.];smooth=[geom.physical_sample(model,t,n,w) for t in ts]
    XY=[geom.frame(model,t,marks)[0] for t in ts]
    chord0=np.linalg.norm(XY[0][1]-XY[0][0]);goal=geom.geo(smooth[1],z)['M']
    mark_normal=geom.frame(model,1.,marks)[2]
    def signs(b,G):
        _,_,den,_=geom.transform(XY[1],mark_normal,b)
        return abs(chord0-G['s']*np.linalg.norm(XY[1][1]-XY[1][0])/np.sqrt(den.prod()))/2
    work=samples(cfg['work_seed'],cfg['work_power'])
    P=[Price(model,PhysicalPoints(model,t,work,marks),cfg['work_level']) for t in ts]
    I0=P[0].value(z)[0]
    def val(b):return P[1].value(b)[0]-I0
    def peak(b):return np.max(abs(val(b)))
    init=peak(z)
    def geom_rows(b):
        g=geom.geo(smooth[1],b)
        return np.array([signs(b,g)-2.129935,1-g['focus'],g['star']])
    check=np.array([.3,-.5,.7]);check/=np.linalg.norm(check)
    observed=(val(1e-5*check)-val(-1e-5*check))/(2e-5)
    error=np.max(abs(observed-P[1].value(z)[1]@check))
    assert error<3e-7
    def objective(v):return v[-1]
    def constraints(v):
        h=val(v[:3]);return np.r_[v[-1]-h,v[-1]+h,geom_rows(v[:3])]
    res=minimize(objective,np.r_[z,init],method='SLSQP',bounds=[(-.1,.1)]*3+[(0,None)],
                 constraints=[dict(type='ineq',fun=constraints),
                              dict(type='eq',fun=lambda v:geom.geo(smooth[1],v[:3])['M']-goal)],
                 options=dict(maxiter=32,ftol=1e-11))
    grad=np.array([(geom.geo(smooth[1],1e-5*e)['M']-geom.geo(smooth[1],-1e-5*e)['M'])/2e-5 for e in np.eye(3)])
    G=np.linalg.norm(grad);center=grad/max(G,1e-14)
    plane=old.lat.loop.core.frames(center[None,:])[0] if G>1e-8 else np.eye(3)[:,:2]
    candidates=[z,res.x[:3]];rad=[.002,.009,.025,.045]
    for r in rad:
        for a in 2*np.pi*np.arange(10)/10:
            b=r*(np.cos(a)*plane[:,0]+np.sin(a)*plane[:,1])
            if G>1e-8:b=geom.moments_root(smooth[1],b,center,goal)
            if b is not None:candidates.append(b)
    rows=[];best=np.zeros(3);best_peak=init
    for b in candidates:
        g=geom.geo(smooth[1],b)
        a=geom_rows(b)
        row=[*b,peak(b),signs(b,g),g['A'],g['M']-goal,g['focus'],g['star'],g['P']]
        rows.append(row)
        if np.min(a)>=0 and abs(row[6])<3e-8 and row[3]<best_peak:
            best=b.copy();best_peak=row[3]
    print('TRUE PHYSICAL AREA AND TWO-ANCHOR AND UNMARKED FOUR-POINT TESTS',init,best_peak,best,rows[0],error,flush=True)
    np.savez_compressed(out/'ordered-four-point-unmarked-spherical-area-and-conformal-moment-response.npz',b=best,candidates=rows,work_initial=I0)
    audit=[];geo_report=[]
    for seed in cfg['audit_seeds']:
        v=samples(seed,cfg['audit_power'])
        for t in [0.,.5,1.]:
            p=PhysicalPoints(model,t,v,marks)
            for lev in cfg['audit_levels']:
                q=Price(model,p,lev)
                for fraction in [0.,1.]:
                    b=t*fraction*best
                    avg,J=q.value(b)
                    audit.append([seed,t,lev,fraction,*avg,*J.ravel()])
                    print('INDEPENDENT FOUR-AREA AND TWO-AREA DRAW',seed,t,lev,fraction,
                          np.linalg.norm(avg),np.max(abs(J)),flush=True)
        np.savez_compressed(out/'ordered-four-point-unmarked-spherical-area-and-conformal-moment-response.npz',
                            b=best,candidates=rows,work_initial=I0,audit=audit)
    out_arr=np.asarray(audit)
    for lev in cfg['audit_levels']:
        base=out_arr[(out_arr[:,1]==0)&(out_arr[:,2]==lev)&(out_arr[:,3]==0),4:40]
        for frac in [0.,1.]:
            term=out_arr[(out_arr[:,1]==1)&(out_arr[:,2]==lev)&(out_arr[:,3]==frac),4:40]
            diff=term-base
            print('PHYSICAL ENDPOINT STATISTIC GAPS AND REPLICATE SPREAD',lev,frac,np.max(abs(diff.mean(axis=0)[:18])),
                  np.max(abs(diff.mean(axis=0)[18:])),np.max(np.ptp(diff,axis=0)),flush=True)
    for t in np.linspace(0.,1.,9):
        q=geom.physical_sample(model,t,n,w);v=geom.geo(q,float(t)*best)
        geo_report.append([t,v['s'],v['A'],v['M'],v['focus'],v['star'],v['P']])
    print('ACTUAL CONTINUOUS PHYSICAL FORMULA AT NINE CLOCKS',geo_report,flush=True)
    np.savez_compressed(out/'ordered-four-point-unmarked-spherical-area-and-conformal-moment-response.npz',
                        b=best,candidates=rows,work_initial=I0,audit=audit,geometry=geo_report)

if __name__=='__main__':main()
