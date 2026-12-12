"""Fit a positive radial coordinate and a longitude on the same attained physical Hu cap."""
import json
from pathlib import Path
import sys

import numpy as np
import r940_propagate_the_full_circle_metric_slope_windows_and_lift_one_smooth_registration_on_the_changed_hu_caps as angular

rad=angular.RADIAL
phase=np.arange(-11,12);center=len(phase)//2
shifts=np.arange(-2,3)*(rad[1]-rad[0])/4
no=len(shifts)//2
tau=2*np.pi


def take(item,ids,nu):
    z,c=item
    return z.reshape(6,-1,nu,3)[:,ids].reshape(6,-1,3),c[:,ids]


def direction_forms(E,F,G,EE,FF,GG,rv,bv):
    K=E-F*F/G;K0=EE-FF*FF/GG
    L=bv+F/G*rv-FF/GG
    trace=G/GG+(K*rv**2+G*L**2)/K0
    det=K*G*rv**2/(K0*GG)
    mx=.5*(trace+np.sqrt(np.maximum(0.,trace*trace-4*det)))
    mn=det/mx
    return np.maximum(mx-1,1-mn)


def six_jet_audit():
    rng=np.random.default_rng(371)
    T=rng.normal(size=(700,2,3));T0=rng.normal(size=(700,2,3))
    G=T@T.swapaxes(1,2)+.1*np.eye(2);g=T0@T0.swapaxes(1,2)+.1*np.eye(2)
    rr=.55+rng.random(len(T));bb=rng.normal(size=len(T))
    A=np.zeros_like(G);A[:,0,0]=rr;A[:,0,1]=bb;A[:,1,1]=1.
    w=np.linalg.inv(np.linalg.cholesky(g));new=w@A@G@A.swapaxes(1,2)@w.swapaxes(1,2)
    eig=np.linalg.eigvalsh(new);ref=np.max(abs(eig-1),axis=1)
    test=direction_forms(G[:,0,0],G[:,0,1],G[:,1,1],g[:,0,0],g[:,0,1],g[:,1,1],rr,bb)
    err=float(np.max(abs(test-ref)/(1+ref)))
    if err>2e-11:raise ArithmeticError(('independent full metric slopes',err))
    return err


def original_phase(r,t,orbit,info,pc):
    return angular.phase_at(r,t,orbit,np.array(info['time_knots']),pc[0],pc[1])


def fit_clock(bank,t,orbit,info,pc):
    n=64;rcoords=rad[:,None]+shifts[None,:]
    # Only the central state at each boundary is admissible. Exterior virtual
    # samples are clamped to the open collar and barred from the search.
    allowed=(rcoords>=rad[0])&(rcoords<=rad[-1])
    allowed[0]=False;allowed[0,no]=True;allowed[-1]=False;allowed[-1,no]=True
    radii=np.unique(np.r_[rad,rcoords[allowed]])
    raw=bank(radii,n,103,np.array([0.,t]));ids=angular.avg.true_indices(radii,rad)
    zero=np.zeros_like(rad);p=original_phase(rad,t,orbit,info,pc)
    initial=angular.field(*take(raw[0.],ids,n),rad,n,zero,zero,zero)
    target=angular.native_metrics(initial,len(rad),n)
    if np.min(target[0]*target[2]-target[1]**2)<=0:raise ArithmeticError('singular actual initial target')
    forms={}
    for k in range(len(shifts)):
        ix=np.flatnonzero(allowed[:,k]);rs=rcoords[ix,k];ii=angular.avg.true_indices(radii,rs)
        z=angular.field(*take(raw[t],ii,n),rs,n,p[0,ix],zero[ix],zero[ix])
        data=angular.native_metrics(z,len(rs),n)
        if np.min(data[0]*data[2]-data[1]**2)<=0:raise ArithmeticError('singular actual changed Hu cap')
        for j,i in enumerate(ix):
            forms[i,k]=[np.asarray([np.roll(v[j],-int(h)) for h in phase]) for v in data]
    costs=np.full((len(shifts),len(phase)),np.inf);costs[no,center]=0.;pre=[]
    dp=phase[None,:]-phase[:,None]
    for i,dr in enumerate(np.diff(rad)):
        next_cost=np.full_like(costs,np.inf);origins=np.zeros(costs.shape+(2,),int)
        for k in np.flatnonzero(allowed[i]):
            for kk in np.flatnonzero(allowed[i+1]):
                rv=1+(shifts[kk]-shifts[k])/dr
                if rv<.599999:continue
                b=dp[:,:,None]*tau/(64*dr);gate=0.
                for endpoint,rs,side in [(i,k,0),(i+1,kk,1)]:
                    data=[a[:,None,:] if side==0 else a[None,:,:] for a in forms[endpoint,rs]]
                    val=direction_forms(*data,*(z[endpoint] for z in target),rv,p[1,endpoint]+b)
                    gate=np.maximum(gate,val.max(axis=-1))
                lower=np.maximum(costs[k,:,None],gate)
                ids=np.argmin(lower,axis=0);v=lower[ids,np.arange(len(phase))]
                which=v<next_cost[kk]
                origins[kk,which,0]=k;origins[kk,which,1]=ids[which];next_cost[kk,which]=v[which]
        pre.append(origins);costs=next_cost
    if not np.isfinite(costs[no,center]):raise ArithmeticError('no positive radial path including identity')
    path=[(no,center)]
    for back in pre[::-1]:path.append(tuple(back[path[-1]]))
    path=path[::-1]
    return np.asarray([[shifts[i],phase[j]*tau/64] for i,j in path]),float(costs[no,center])


def profile(r,t,tc,states,gain):
    i=np.clip(np.searchsorted(tc,t,side='right')-1,0,len(tc)-2)
    a=(t-tc[i])/(tc[i+1]-tc[i]);a=a*a*(3-2*a)
    c=gain*((1-a)*states[i]+a*states[i+1])
    j=np.clip(np.searchsorted(rad,r,side='right')-1,0,len(rad)-2)
    d=rad[j+1]-rad[j]
    x=np.clip((r-rad[j])/d,0,1);delta=c[j+1]-c[j]
    w=x**3*(10-15*x+6*x*x);wp=30*x*x*(1-x)**2/d;wpp=60*x*(1-x)*(1-2*x)/d**2
    v=c[j]+w[:,None]*delta;vp=wp[:,None]*delta;vpp=wpp[:,None]*delta
    # Min derivative of the every-knot C2 interpolation is exact on a cell.
    floor=1.+min(0.,float(np.min(np.diff(c[:,0])/np.diff(rad)))*15/8)
    if floor<=0. or np.max(abs(c[[0,-1]]))>1e-13:raise ArithmeticError('not a positive clamped material disk')
    return r+v[:,0],1+vp[:,0],vpp[:,0],v[:,1],vp[:,1],vpp[:,1],floor


def pullback(item,rs,nu,angle,dp,dd,rate,acc):
    # All values on the physical disk are evaluated at the proposed *true*
    # radii and angles. No radial interpolation of the physical position.
    z=angular.field(*item,rs,nu,angle,np.zeros_like(rs),np.zeros_like(rs)).reshape(6,-1,nu,3)
    yr,ya,yrr,yra,yaa=z[1:].copy()
    d=rate[:,None,None];e=dp[:,None,None]
    z[1]=d*yr+e*ya
    z[3]=d*d*yrr+2*d*e*yra+e*e*yaa+acc[:,None,None]*yr+dd[:,None,None]*ya
    z[4]=d*yra+e*yaa
    return z.reshape(6,-1,3)


def leaf_observations(z,r,nu):
    # Scalar invariants for general orientation-preserving changes of longitude.
    # Both boundaries of the selected annulus are kept fixed as leaves.
    from scipy.integrate import cumulative_trapezoid
    E,F,G=angular.native_metrics(z,len(r),nu)
    ok=(r>=rad[0])&(r<=rad[-1]);site=r[ok]
    speed=np.sqrt(G[ok]);J=np.sqrt((E*G-F**2)[ok])
    length=tau*np.mean(speed,axis=1);area=tau*np.mean(J,axis=1)
    mass=np.r_[0.,cumulative_trapezoid(area,site)];v=mass/mass[-1]
    affinity=tau*np.mean(np.sqrt(speed*J),axis=1)/np.sqrt(length*area)
    w=J/speed;stretch=w.max(axis=1)/w.min(axis=1)
    q=np.linspace(0.,1.,41)
    return dict(annular_area=float(mass[-1]),fraction=q.tolist(),length=np.interp(q,v,length).tolist(),
                affinity=np.interp(q,v,affinity).tolist(),transverse_ratio=np.interp(q,v,stretch).tolist())


def save(path,obj):
    p=path.with_suffix('.partial');p.write_text(json.dumps(obj,separators=(',',':')));p.replace(path)


def run(c,parent,make,geom,saved):
    bank,orbit,old=angular.construction(c,parent,make)
    source=next(parent.rglob('attained-hu-full-latitude-schur-windows-and-lifted-registered-worlds.json'))
    info=json.loads(source.read_text());best=min(info['independent'],key=lambda j:angular.avg.merit(j['sections']))
    tc=np.array(info['time_knots']);phi=np.array([np.zeros(len(rad))]+[u['phase'] for u in info['lattice']])
    pc=(phi,best['gain']);tab=[np.zeros((len(rad),2))]
    out=c['out']/'true-radial-and-longitude-states-of-the-changed-complete-hu-caps.json'
    obj=dict(independent_eigenvalue_gate=six_jet_audit(),original_phase_gain=best['gain'],time_knots=tc.tolist(),radial_knots=rad.tolist(),lattice=[],independent=[])
    for t in tc[1:]:
        states,e=fit_clock(bank,float(t),orbit,info,pc);tab.append(states)
        obj['lattice'].append(dict(t=float(t),states=states.tolist(),maximum_endpoint_spectral_error=e));save(out,obj)
    tab=np.asarray(tab);gains=(0.,.4,.75,1.);steps=abs(orbit[0])*3
    hot=[max(best['sections'],key=lambda x:x[k])['t'] for k in ('gram','focal','ordinary','opposite','rim')]
    tt=np.unique(np.rint(steps*np.r_[tc,np.linspace(0.,1.,11),hot]).astype(int))/steps
    nu=192;r=np.unique(np.r_[rad,.5*(rad[:-1]+rad[1:]),np.linspace(.00163,1.0592,105),
                               saved,np.asarray(c['Plate'].SPANS).ravel(),(.019,.085,1.041,1.053)])
    r=r[(r>.001)&(r<1.05995)];zero=np.zeros_like(r)
    for gain in gains:obj['independent'].append(dict(gain=gain,sections=[],radial_derivative_lower=1.))
    for t in tt:
        p=original_phase(r,t,orbit,info,pc)
        allp=[profile(r,t,tc,tab,g) for g in gains]
        sr=np.unique(np.concatenate([r]+[v[0] for v in allp]))
        raw=bank(sr,nu,153,np.unique([0.,t]))
        ref=angular.field(*take(raw[0.],angular.avg.true_indices(sr,r),nu),r,nu,zero,zero,zero)
        for row,params in zip(obj['independent'],allp):
            rs,d,dd,b,db,ddb,floor=params
            z=pullback(take(raw[t],angular.avg.true_indices(sr,rs),nu),rs,nu,p[0]+b,p[1]+db,p[2]+ddb,d,dd)
            val=angular.aligned.inspect(z,ref,r,nu,c['flag'],c['tube'],t==1.)
            val['t']=float(t)
            if t in (0.,1.) and row['gain']==0.:obj['initial_leaf_profile' if t==0. else 'terminal_leaf_profile']=leaf_observations(z,r,nu)
            row['sections'].append(val);row['radial_derivative_lower']=min(row['radial_derivative_lower'],floor)
        save(out,obj)
    for row in obj['independent']:
        print('COMPLETE POSITIVE MATERIAL RADIUS AND PHASE ON THE SAME REAL HU CAP',row['gain'],row['radial_derivative_lower'],
              angular.aligned.angular.peaks(row['sections']),row['sections'][-1]['signed'],flush=True)
    return obj


if __name__=='__main__':
    base=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return angular.aligned.disks.actual.run(c,base,continuation=run)
    angular.aligned.disks.actual.world.main(sys.argv[1:-1],experiment=start)
