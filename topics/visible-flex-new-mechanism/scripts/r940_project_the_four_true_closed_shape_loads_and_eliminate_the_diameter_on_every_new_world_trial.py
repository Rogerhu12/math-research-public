"""Recover the four measured pressures, project their convex hull, and eliminate the diameter on each actual trial."""
import itertools
import json
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog
from complete_frozen_world import CompoundedCarrier,read
from arclength_eighteenth import ArcAtlas,geometry_only
from curved_material_quadratic import ReciprocalDerivatives,angular_mesh,radial_mesh,make_rows
from curved_pressure_exchange import sample_metrics,margins,window,transform,reprice
from open_orbit_green import OrbitFields
from two_closed_physical_prices import geometry
from persistent_physical_steps import cluster
from whole_round_green import closed_test
from joined_material import member
import complete_geometry_proposal as old


class SavedAtlas(ArcAtlas):
    def __init__(self,model,ns,raw,labels):
        super().__init__(model,ns,None)
        self.raw=raw;self.stress_labels=labels;self.start=0;self.frames=[]
    def tensors(self,kind,x,t):
        ix=['waist','strip','side','outer_top','inner_top','pole'].index(kind)
        sl=slice(self.start,self.start+len(x));label=self.stress_labels[sl]
        if np.max(abs(label[:,0]-x))>1e-14 or np.max(abs(label[:,1]-t))>1e-14 or not np.all(label[:,2]==ix):
            raise ArithmeticError('recovered stress belongs to different material stations')
        W=self.raw[sl];self.start+=len(x)
        B=np.zeros((len(W),2,2))
        if kind in ('waist','strip'):
            B[:,0,0]=self.scale;B[:,1,1]=1.
        elif kind=='side':
            y,yx,yt=self.labels_inverse(x,t)
            B[:,0,0]=self.scale*yx;B[:,1,0]=self.scale*yt;B[:,1,1]=1.
        else:
            if kind=='pole':
                rho=self.radius*np.exp(-t);phi=x;rx=0.;rt=-rho;px=1.;pt=0.
            else:
                rho0,phi0,ds,dp=self.rim(x)
                if kind=='outer_top':
                    rho=(1-t)*rho0+t*self.rstar;rx=(1-t)*ds;rt=self.rstar-rho0
                    phi=phi0;px=dp;pt=0.
                else:
                    rho=(1-t)*self.rstar+t*self.radius;rx=0.;rt=self.radius-self.rstar
                    chi=t**3*(10-15*t+6*t*t);dchi=30*t*t*(1-t)**2
                    phi=phi0+chi*(x-phi0);px=(1-chi)*dp+chi;pt=dchi*(x-phi0)
            u=np.exp(1j*phi);a=u*(rx+1j*rho*px);b=u*(rt+1j*rho*pt)
            B[:,0,0]=a.real;B[:,0,1]=a.imag;B[:,1,0]=b.real;B[:,1,1]=b.imag
        self.frames.append(B);E=B@W[:,1:3];a,b=E[:,0],E[:,1];ar=np.linalg.norm(np.cross(a,b),axis=1)
        A=np.empty_like(B);A[:,0,0]=np.einsum('ni,ni->n',b,b)/ar;A[:,1,1]=np.einsum('ni,ni->n',a,a)/ar
        A[:,0,1]=A[:,1,0]=-np.einsum('ni,ni->n',a,b)/ar
        return A,ar,[0.,0.,0.]
    def labels_inverse(self,x,t):
        return super().labels(x,t)


def common_direction(weights,W,scale,active,mu):
    # Riesz metric on the dimensionless coefficients. Keep the true geometry conditions in the trial.
    D=weights[:,:-1]*scale[None,:]
    R=np.eye(len(scale))
    if mu:
        S=D/np.maximum(active,.00015)[:,None]
        R+=mu*(S.T@S)/len(S)
    B=W*scale[None,:]
    RinvBt=cho_solve(cho_factor(R),B.T)
    H=B@RinvBt
    best=None
    for m in range(1,5):
        for sub in itertools.combinations(range(4),m):
            ids=np.array(sub);G=H[np.ix_(ids,ids)]
            eq=np.block([[G,np.ones((m,1))],[np.ones((1,m)),np.zeros((1,1))]])
            v=np.linalg.lstsq(eq,np.r_[np.zeros(m),1.],rcond=1e-14)[0][:m]
            if np.min(v)<-1e-9:continue
            a=np.zeros(4);a[ids]=np.maximum(v,0.)
            if a.sum()<.99:continue
            a/=a.sum();g=H@a;val=float(a@g)
            if best is None or val<best[0]:best=(val,a)
    if best is None:raise ArithmeticError('four-simplex projection')
    val,a=best;c=-scale*(RinvBt@a);slopes=W@c
    if val<1e-24 or np.max(slopes)>=-.99*val:return None,dict(square=val,alpha=a.tolist(),slopes=slopes.tolist())
    return c,dict(square=val,alpha=a.tolist(),slopes=slopes.tolist())


def width_direction(A,b,W,scale,radii,trust):
    n=W.shape[1];ad=A[:,-1]
    geom=np.column_stack((A[:,:-1],-A[:,:-1],ad,abs(ad),np.zeros(len(A))))
    costs=np.column_stack((W,-W,np.zeros(4),np.zeros(4),-np.ones(4)))
    total=np.r_[1+1/radii,1+1/radii,0.,0.,0.][None,:]
    box=[(0.,float(.04*x)) for x in scale]*2+[(-.07,.07),(-.10,.05),(-.25,-.00002)]
    result=linprog(np.r_[np.zeros(2*n+1),-1.,.13],A_ub=np.vstack((geom,costs,total)),
                  b_ub=np.r_[b,np.zeros(4),trust],bounds=box,method='highs')
    if not result.success:return None,dict(message=result.message)
    return result.x[:n]-result.x[n:2*n],dict(design_d_delta=float(result.x[-3]),
               design_clearance=float(result.x[-2]),design_worst_relative=float(result.x[-1]))

def local_indices(z,g,d):
    mar=margins(g,d);keep=[]
    for k in range(3):
        ids=np.argsort(mar[:,k])[:min(1800,len(mar))]
        keep.extend(cluster(z,ids,mar[ids,k],30,.05))
    return np.unique(keep)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root,cfg['parent_member'])) as f:base={k:f[k] for k in f.files}
    model=CompoundedCarrier(base,base);L=float(model.base.L)
    model.base.waist.inverse_k=ReciprocalDerivatives(model.base.waist)
    for j in range(1,5):
        q=read(root,cfg['end_archive'],f'accepted-single-model-three-screen-step-{j:02d}.npz')
        model.orbits.append((OrbitFields(q['centers'],q['radii'],q['components']),q['c']))
    d=float(q['d']);sa=cfg['stress_archive']
    before=json.loads(member(root/str(sa),'actual-four-curved-and-linear-price-step-history.json').read_text())
    print('RETAINED_PREVIOUS_ATTEMPTS',json.dumps(before),flush=True)
    k=read(root,sa,'eighteenth-four-physical-prices-and-common-world-basis.npz')
    bank=OrbitFields(k['centers'],k['radii'],k['components']);W=k['normalized_work'];cost=k['prices']
    scale=np.minimum(1.,(bank.radii/.50)**2)
    z=[read(root,cfg['end_archive'],f'single-frozen-sphere-most-recent-closed-state-{j}.npz') for j in range(2)]
    def add(W):
        z.append(dict(W6=W,V=W[:,0],L=L))
    add(read(root,cfg['end_archive'],'last-shifted-physical-guard-and-contact-stations.npz',['W6'])['W6'])
    levels=[]
    for j,nx in enumerate(cfg['angular_intervals']):
        v=read(root,sa,f'restored-eighteenth-chart-physical-stress-{j}.npz',['raw','labels','J'])
        if abs(float(v['J'])-cost[2+j])>1e-12:raise ArithmeticError('stored curved price')
        atlas=SavedAtlas(model,cfg['speed_coefficients'],v['raw'],v['labels'])
        rows,n,waist,tail,_=make_rows(atlas,angular_mesh(atlas.P,nx),radial_mesh(j>0),3)
        if atlas.start!=len(v['raw']):raise ArithmeticError('incomplete saved actual curve')
        levels.append(dict(rows=rows,n=n,waist=waist,tail=tail,frames=atlas.frames))
        add(v['raw']);del v,atlas
    for j in range(2):
        raw=read(root,cfg['old_stress_archive'],f'actual-curved-material-sphere-world-stress-{j}.npz',['physical_raw_six'])['physical_raw_six']
        for b,c in model.orbits[-4:]:raw=transform(raw,b,L,c)
        add(raw)
    for adaptive in (False,True):
        data=[]
        class Copy:
            def add(self,name,x,t,W,base):data.append(W)
        a=ArcAtlas(model,cfg['speed_coefficients'],Copy());a.adapt=adaptive
        geometry_only(a,angular_mesh(a.P,cfg['angular_intervals'][1]),radial_mesh(True),4)
        add(np.concatenate(data));del a,data
    extra=read(root,cfg['extrema_archive'],'refined-interior-side-world-and-normal-contacts-of-the-current-physical-sphere.npz',['W6','d'])
    if abs(float(extra['d'])-d)>1e-10:raise ArithmeticError('continuous-foot search was on another state')
    add(extra['W6'])
    gs=[sample_metrics(v['W6']) for v in z];lo,hi=window(gs)
    d0=float(np.clip(d,lo+.08*(hi-lo),hi-.08*(hi-lo))) if lo<hi else (lo+hi)/2
    ids=[local_indices(v,g,d0) for v,g in zip(z,gs)]
    cons=[geometry(v,g[0],i,bank,d0) for v,g,i in zip(z,gs,ids)]
    A=np.vstack([a for a,b in cons]);bud=np.concatenate([b for a,b in cons])
    history=[dict(root_window=[lo,hi],d0=d0,physical_counts=[len(v['W6']) for v in z])]
    def save(): (out/'four-global-pressure-Riesz-diameter-exchange.json').write_text(json.dumps(history,indent=2))
    save();print('COMMON_EXACT_EPIGRAPH_BASE',lo,hi,d0,len(bud),flush=True)
    modes=([-1.] if lo>=hi else [])+cfg['regularizers']+([] if lo>=hi else [-1.])
    for mi,mu in enumerate(modes):
        if mu<0:c,cert=width_direction(A,bud,W,scale,bank.radii,cfg['trust'])
        else:c,cert=common_direction(A,W,scale,bud,mu)
        if c is None:history.append(dict(mu=mu,cert=cert));save();continue
        amount=np.sum(abs(c)*(1+1/bank.radii))
        if not amount>1e-12:continue
        if mu>=0:c*=cfg['trust']/amount
        slopes=W@c
        np.savez_compressed(out/f'actual-four-pressure-Riesz-candidate-{mi}.npz',centers=bank.centers,
                            radii=bank.radii,components=bank.components,c=c,four_derivatives=slopes,mu=mu)
        history.append(dict(mu=mu,cert=cert,actual_relative_slopes=slopes.tolist()));save()
        print('COMMON_FOUR_PRESSURE_DIRECTION',mi,json.dumps(history[-1]),flush=True)
        D=[transform(v['W6'],bank,L,c)-v['W6'] for v in z]
        # The poor previous merit never forces rejection at a larger scale before checking all smaller true trials.
        for alpha in [2.**(-j) for j in range(23)]:
            SS=[sample_metrics(v['W6'][i]+alpha*O[i]) for v,O,i in zip(z,D,ids)]
            p0,p1=window(SS)
            rec=dict(mi=mi,alpha=alpha,working_window=[p0,p1]);history.append(rec)
            if p0>p1-2e-11:continue
            trial=[v['W6']+alpha*O for v,O in zip(z,D)]
            gs1=[sample_metrics(q) for q in trial]
            low,up=window(gs1);low=max(low,9.091);up=min(up,9.58)
            rec['full_window']=[low,up]
            if low>=up-2e-11:continue
            dg=float(np.clip(d0,low+.08*(up-low),up-.08*(up-low)))
            curved=[reprice(l,q) for l,q in zip(levels,trial[3:5])]
            rec['curved_costs']=curved;save()
            if max(np.array(curved)/cost[2:])>=1-5e-10:continue
            pcs=[]
            for j in range(2):
                inputs=old.new_objectives(z[j],trial[j])
                value,*_=closed_test(dict(z[j],**inputs),cfg['rows'][j],8.,cfg['aliases'][j],True)
                pcs.append(float(value))
            rec['all_costs']=pcs+curved
            print('FULL_DIAMETER_PRICED_FOUR_COSTS',alpha,dg,json.dumps(rec),flush=True)
            if max(np.array(pcs)/cost[:2])>=1-5e-10:continue
            rec['accepted']=True;save();nz=abs(c)>0
            np.savez_compressed(out/'accepted-recovered-Riesz-four-price-nineteenth-world-map.npz',
                                centers=bank.centers[nz],radii=bank.radii[nz],components=bank.components[nz],
                                c=alpha*c[nz],d=dg,oldJ=cost,newJ=pcs+curved)
            print('ACCEPTED_FOUR_RIESZ_NINETEENTH_WORLD_SHAPE',mi,alpha,dg,cost.tolist(),pcs+curved,flush=True);return
        save()
    print('NO_ACCEPTED_TEN_SET_FOUR_PRESSURE_RIESZ_STEP',len(history),flush=True)


if __name__=='__main__':
    main()
