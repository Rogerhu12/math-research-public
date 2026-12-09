"""Joint finite physical section and material translation selection.

A single positive scalar density can simultaneously serve all selected
states on the finite material lattice iff all ordered spectral comparisons
are compatible. The returned finite path is reconstructed as a separate
dyadic physical world and tested on independent times and materials.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import csr_matrix,vstack
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix,coeff
from direct_positive_harmonic_torus import SH,DEN,direct_diameter,terminal
from eight_actual_world_and_one_full_tensor import control_decay
from joint_after_post_parallel import compiled
from constant_area_parallel_repair import report
GRID=(21,25)
# Each state carries actual coefficients for the newly sampled world
# covector displacement and the curvature-sensitive undistorted low-pass.
WEIGHT=np.array([[0.,0.],[.03125,0.],[0.,.3125],[0.,.625],[0.,1.],[.03125,.625]])
PHYS=tuple(range(len(WEIGHT)))
OFF=[(0,0),(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(1,1),(-1,1),(1,-1)]
STATE=[(k,x,y) for k in PHYS for x,y in OFF]
def field(W,Hhalf,fun):
    x=W[:,0];t=W[:,1:3];g=t@t.swapaxes(1,2)
    Z=Hhalf@t;ev=np.linalg.eigvalsh(Z@Z.swapaxes(1,2))
    n=np.cross(t[:,0],t[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    B=(W[:,3:]@n[:,:,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
    A=np.linalg.inv(np.linalg.cholesky(g));k=np.linalg.eigvalsh(A@B@A.swapaxes(1,2))
    e=np.empty_like(k);ix=np.empty(k.shape,np.int32)
    fun(len(x),np.ascontiguousarray(x),np.ascontiguousarray(n),e,ix)
    return ev,abs(k).max(),abs(e).max()

def pair_cost(l,u):
    out={}
    for i in range(len(l)):
        for j in range(i):
            step=np.max(u[i,:,None,:]/l[j,None,:,:],axis=2)
            rev=np.max(u[j,:,None,:]/l[i,None,:,:],axis=2).T
            out[i,j]=np.maximum(step,rev)
    return out
def choose(l,u,pair,mask,R):
    nt,ns,_=l.shape;n=nt*ns
    a=[];c=[];lo=[];hi=[]
    def row(ids,v,lb,ub):
        a.extend(ids);c.extend(v);lo.append(lb);hi.append(ub);ptr.append(len(a))
    ptr=[0]
    for j in range(nt):
        row(np.arange(ns)+j*ns,np.ones(ns),1.,1.)
    for i in range(1,nt):
        for j in range(i):
            ok=pair[i,j]<=R
            for p in np.flatnonzero(mask[i]):
                yes=np.flatnonzero(ok[p]&mask[j]);no=np.flatnonzero((~ok[p])&mask[j])
                if not len(no):continue
                if len(yes)<len(no):
                    row(np.r_[i*ns+p,j*ns+yes],np.r_[1.,-np.ones(len(yes))],-np.inf,0.)
                else:
                    row(np.r_[i*ns+p,j*ns+no],np.ones(1+len(no)),-np.inf,1.)
    self_ok=np.max(u/l,axis=2)<=R
    upper=(mask&self_ok).ravel().astype(float)
    if not np.all(upper.reshape(nt,ns).any(axis=1)):return None,2
    A=csr_matrix((np.array(c),np.array(a),np.array(ptr)),shape=(len(lo),n))
    # Feasibility alone determines a success. A time limit cannot certify
    # an incompatible threshold, so callers leave such a bracket unresolved.
    cost=np.tile(np.array([abs(x)+abs(y)+k/512 for k,x,y in STATE]),nt)*.001
    res=milp(cost,integrality=np.ones(n),bounds=Bounds(np.zeros(n),upper),
             constraints=LinearConstraint(A,lo,hi),options={'time_limit':20.,'mip_rel_gap':.04})
    if res.x is None:return None,int(res.status)
    x=np.argmax(res.x.reshape(nt,ns),axis=1)
    if np.any(~mask[np.arange(nt),x]) or np.any(np.max(u[np.arange(nt),x]/l[np.arange(nt),x],axis=1)>R):
        return None,int(res.status)
    if any(V[x[i],x[j]]>R for (i,j),V in pair.items()):return None,int(res.status)
    return x,0
def main():
    ctx.prec=170;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    sec=np.load(p/'world_covector_joint_torus_actual_controls_metric_and_independent_extrema.npz')
    f=np.load(p/'direct_periodic_harmonic_material_cartesian_torus_with_two_integrable_world_corrections.npz')
    old=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    K=sec['base_world'];D=sec['world_increment'];ts=sec['time'];clock=f['shift'];tt=f['tau']
    H0=old['H0'];HH=np.linalg.inv(np.linalg.cholesky(np.linalg.inv(H0)))
    grid=points(GRID);fun=compiled();N=len(STATE)
    from scipy.ndimage import gaussian_filter
    import json
    raw=K.astype(float);pk=gaussian_filter(raw,(0.,2.6,2.6,0.),mode='wrap',truncate=4.5)
    sm=np.rint(2.*pk-raw-gaussian_filter(pk,(0.,2.6,2.6,0.),mode='wrap',truncate=4.5)).astype(np.int64)
    del raw,pk
    def changed(i,k):
        a,b=WEIGHT[k];return K[i]+np.floor(a*D[i]+b*sm[i]+.5).astype(np.int64)
    original=f['time'];hx=[];hr=[]
    hotfile=p/'between_site_true_contact_prices_at_the_actual_new_initial_chord.json'
    if hotfile.exists():
        from scipy.optimize import brentq
        hot=json.loads(hotfile.read_text())
        for case in hot['cases']:
            for ik,row in enumerate(case['material_fraction_and_ray']):
                j=int(row[0]);frac=float(row[1]);u=brentq(lambda v:v*v*(3-2*v)-frac,0.,1.,xtol=1e-15)
                tt0=original[j]+u*(original[j+1]-original[j])
                hx.append(int(abs(ts-tt0).argmin()));hr.append(row[2:4])
                if ik==1:
                    hr.append(row[4:6]);hr.append((np.array(row[2:4])+.5*((np.array(row[4:6])-row[2:4]+.5)%1.-.5))%1.)
    ib=np.unique(np.r_[np.round(np.linspace(0,len(ts)-1,21)).astype(int),np.asarray(hx,dtype=int)])
    ta=ts[ib];nt=len(ib);lo=np.empty((nt,N,len(grid)));hi=np.empty_like(lo)
    geom=np.empty((nt,N));Ds={k:direct_diameter(changed(0,k)) for k in PHYS}
    xe={};ye={};mat=points((25,29));wr=old['motion_weights']
    oldfeet=np.vstack([sec['feet'][0,::7].reshape(-1,2),*([np.array(hr)] if hr else [])]);geometry_sites=np.vstack((points((34,41),.417),oldfeet))
    for j,n in enumerate(ib):
        chart=mix(tt,ta[j],clock);basis=Basis((grid+chart)%1.,*SH,2)
        inspect=Basis(geometry_sites,*SH,2)
        for ki,k in enumerate(PHYS):
            P=changed(n,k)
            W=basis.jets(P.astype(float)/DEN);h=W[:,1:3];z=HH@h
            e=np.linalg.eigvalsh(z@z.swapaxes(1,2)).reshape(*GRID,2)
            _,focal,ball=field(inspect.jets(P.astype(float)/DEN),HH,fun)
            for si,(x,y) in enumerate(OFF):
                ix=ki*len(OFF)+si;v=np.roll(e,(-x,-y),axis=(0,1)).reshape(-1,2)
                lo[j,ix]=v[:,0];hi[j,ix]=v[:,1];geom[j,ix]=max(focal,ball)
                if j in (0,nt-1):
                    a=Basis(mat+chart+np.array([x,y])/GRID,*SH,0).jets(P.astype(float)/DEN)[:,0]
                    (xe if j==0 else ye)[ix]=a
    ratios=pair_cost(lo,hi);answers=[]
    for k0 in (0,2,4):
        first=PHYS.index(k0)*len(OFF);dn,dd=Ds[k0];dc=dn/dd
        mask=np.ones((nt,N),bool);mask[0]=False;mask[0,first]=True
        for i in range(N):
            for sg,w in zip((1.,-1.),wr):
                v,_,_=control_decay(xe[first],ye[i],w,sg)
                if v/dc<.304:mask[-1,i]=False
        if not mask[-1].any():continue
        geom0=geom*(dc/10)
        floor=np.where(mask,geom0,np.inf).min(1).max();limit=max(.998,floor+.00035)
        mask&=geom0<=limit
        base=np.argmin(np.where(mask,geom0,np.inf),axis=1)
        def actual(ids):
            a=np.arange(nt);u=hi[a,ids].max(0);l=lo[a,ids].min(0)
            return float(np.max(u/l))
        upper=actual(base);lower=max(1.,float(np.where(mask,np.max(hi/lo,axis=2),np.inf).min(1).max()))
        result=base.copy();ends=[]
        for _ in range(8):
            R=(upper+lower)/2;trial,status=choose(lo,hi,ratios,mask,R)
            ends.append((float(R),status))
            if trial is not None:upper=actual(trial);result=trial
            elif status==2:lower=R
            else:break
        score=(upper-1)/(upper+1)+8*max(0.,floor-1)
        answers.append((score,k0,result,lower,upper,floor,ends))
        print('complete all-state ordered-ratio search',k0,lower,upper,floor,ends,flush=True)
    if not answers:raise ArithmeticError('no qualifying endpoint motion states')
    _,k0,chosen,lower,upper,floor,terms=min(answers,key=lambda a:a[0])
    own=np.asarray([STATE[i] for i in chosen]);amp=WEIGHT[own[:,0]];dshift=own[:,1:]/np.array(GRID)
    uu=hi[np.arange(nt),chosen].max(0);ll=lo[np.arange(nt),chosen].min(0)
    centers=((uu+ll)/2).reshape(*GRID,1)
    rho=np.rint(coeff(np.log(centers))*2**32)/2**32
    # Freeze one complete new physical family, including newly chosen
    # endpoint shapes. Its physical coefficients are exactly dyadic.
    full=[]
    for i,t in enumerate(ts):
        a,b=mix(ta,t,amp);full.append(K[i]+np.floor(D[i]*a+sm[i]*b+.5).astype(np.int64))
    full=np.stack(full)
    phase_time=np.unique(np.r_[tt,ta])
    registered_shift=np.asarray([mix(tt,t,clock)+mix(ta,t,dshift) for t in phase_time])
    nr,de=direct_diameter(full[0]);marks=terminal(full,wr,registered_shift[-1],arb(nr)/de)
    qs=np.vstack((points((45,51),.664),oldfeet));bb=Basis(qs,*SH,2)
    times=np.unique(np.r_[ta,(ts[:-1:3]+ts[1::3])/2 if len(ts[:-1:3])==len(ts[1::3]) else [],
                          (np.arange(167)+.223)/167,1.])
    vals=[];loc=[]
    for t in times:
        dd=mix(phase_time,t,registered_shift);ev,k,b=field(bb.jets(mix(ts,t,full)/DEN),HH,fun)
        density=np.exp(Basis(qs-dd,*GRID,0).jets(rho)[:,0,0]);ev/=density[:,None]
        vals.append([ev[:,0].min(),ev[:,1].max(),nr/(de*10)*k,nr/(de*10)*b])
        loc.append(qs[[ev[:,0].argmin(),ev[:,1].argmax()]])
    world_change_upper=float(np.linalg.norm((full-K).astype(float)/DEN,axis=3).max())
    explicit_physical_change=bool(np.any(full!=K))
    V=np.asarray(vals);final=[V[:,0].min(),V[:,1].max(),V[:,2].max(),V[:,3].max()]
    print('selected physical sections and single continuous material path',k0,[nr,de],marks,
          own.tolist(),'finite-lattice eps',(upper-1)/(upper+1),'independent full prices',final,flush=True)
    np.savez_compressed(o/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz',
            world=full,time=ts,section_time=ta,states=own,physical_amplitudes=amp,old_clock=clock,clock_time=tt,
            extra_shift=dshift,registered_shift=registered_shift,shift_time=phase_time,rho=rho,H0=H0,independent_time=times,values=V,feet=loc,D=[nr,de],motion=marks)
    report(o,'ordered_full_grid_states_and_continuous_material_path_with_actual_physical_endpoint_prices.json',
            dict(number_of_states=N,section_count=nt,material_lattice=GRID,registered_error_finite=(upper-1)/(upper+1),
            numerical_lattice_ratio_bracket=[lower,upper],changes_control_net=explicit_physical_change,physical_displacement_upper=world_change_upper,real_initial=[nr,de],finite_motion=marks,
            real_independent=final,registered_geometry_budget=floor,solver_statuses=terms))
if __name__=='__main__':main()
