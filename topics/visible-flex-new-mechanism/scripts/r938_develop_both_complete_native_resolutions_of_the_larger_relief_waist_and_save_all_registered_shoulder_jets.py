"""Register every retained native state and spatial derivative of the larger relieved negative shoulder."""
import hashlib
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
import r938_develop_the_full_relief_waist_in_fixed_turning_labels_and_a_rising_negative_curvature as native
import r938_read_a_registered_negative_shoulder_and_positive_spindle_as_one_closed_trial_position as spatial


class Clock(native.Meridian):
    def __init__(self, design):
        self.R=design['R'];self.end=design['end'];self.rise=design['rise']
        self.floor,self.plateau=design['cutoff'];self.prescribed=[]
        p,v=self.R,0.
        for a,b in zip((0.,self.floor,self.plateau),(self.floor,self.plateau,self.end)):
            sol=solve_ivp(lambda s,w:(w[1],self.q(s)**2*w[0]),(a,b),(p,v),method='DOP853',
                          rtol=2.5e-14,atol=2.e-15,max_step=(b-a)/20,dense_output=True)
            if not sol.success:raise ArithmeticError(sol.message)
            self.prescribed.append((b,sol.sol));p,v=sol.y[:,-1]


class Waist(native.Waist):
    def __init__(self, design, order):
        self.R=design['R'];self.floor=design['d']/self.R;self.a,self.b=design['turning_perturbation']
        t,w=roots_legendre(order);self.nodes=(t+1)/2;self.weights=w/2
        self.cut=np.array([0.,np.pi/2-.12,np.pi/2-.09,np.pi/2])
        self.mu=sum((r-l)*np.dot(self.weights,self.window(l+(r-l)*self.nodes)[0]) for l,r in zip(self.cut[:-1],self.cut[1:]))*2/np.pi
        self.rhostar=self.floor+(1-self.floor)/self.mu
        self.prefix=np.vstack((np.zeros(3),np.cumsum([self.part(l,np.array([r]))[0] for l,r in zip(self.cut[:-1],self.cut[1:])],axis=0)))
        self.A,self.B=self.prefix[-1,1:]
        if abs(self.prefix[-1,0]-np.pi/2)>8e-13:raise ValueError('Angular period')
    def radius(self,theta):
        q,qt=self.window(theta)
        return self.floor+(1-self.floor)*q/self.mu,(1-self.floor)*qt/self.mu


def file_info(path):
    with path.open('rb') as stream:
        return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(stream,'sha256').hexdigest())


def plain(o):
    if isinstance(o,dict):return {k:plain(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)):return [plain(v) for v in o]
    if isinstance(o,np.ndarray):return o.tolist()
    if isinstance(o,np.generic):return o.item()
    return o


def rim_measures(W, p):
    X,T,U,A,M,E=W
    normals=np.cross(U,T);areas=np.linalg.norm(normals,axis=-1)
    normals/=areas[:,None]
    D=np.stack((T,U/p),axis=1);I=D@D.transpose(0,2,1)
    II=np.zeros_like(I)
    for (i,j),Z in zip(((0,0),(0,1),(1,1)),(A,M/p,E/p**2)):
        II[:,i,j]=II[:,j,i]=-np.sum(normals*Z,axis=1)
    L=np.linalg.inv(np.linalg.cholesky(I))
    k=np.linalg.eigvalsh(L@II@L.transpose(0,2,1))
    return normals,dict(gram=float(abs(np.linalg.eigvalsh(I)-1).max()),curvature=float(abs(k).max()),
        maximum_radius=float(np.linalg.norm(X,axis=-1).max()),shape_range=[float(k.min()),float(k.max())],
        height_range=[float(X[:,2].min()),float(X[:,2].max())],normal_z_range=[float(normals[:,2].min()),float(normals[:,2].max())])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    d=cfg['operator'];start=time.perf_counter_ns();doc=dict(status='entered',levels=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        t=out/'next.json';t.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');t.replace(out/'summary.json')
    def emit(k,v):print('LARGER_REGISTERED_HARD_SHOULDER',k,json.dumps(plain(v),allow_nan=False),flush=True)
    def arc(name,**arrays):
        path=out/name
        np.savez_compressed(path,**arrays)
        return file_info(path)
    clock=Clock(d);times=np.unique(np.r_[np.linspace(0,d['end'],d['station_count']),d['extra_stations']])
    u=np.unique(np.r_[np.arange(d['shared_labels'])*2*np.pi/d['shared_labels'],(np.arange(d['shift_labels'])+.374)*2*np.pi/d['shift_labels']])
    levels=[]
    try:
        save()
        for lev in d['levels']:
            n=lev['angles'];wa=Waist(d,lev['turning_order']);flow=native.Evolution(clock,wa,n)
            held=spatial.AngleRead(wa,u,n);origin=None;values=[];previous=0.
            mesh=arc('larger-shoulder-native-labels-'+str(n)+'.npz',theta=flow.theta,material_u=flow.u,
                     rho=flow.rho,rho_theta=flow.rhot,registered_u=u,registered_theta=held.theta,
                     station_s=times,R=wa.R,curvature_floor=d['d'],normal_radius=d['normal_radius'],
                     mean_window=wa.mu,waist_supports=wa.R*np.array([wa.A,wa.B]))
            row=dict(angles=n,mesh=mesh,stations=[],waist_axial_mark=float(wa.R*(wa.A-wa.B)),
                     curvature_witness=1/(wa.R*flow.rho[0]),analytic_mark_lower=1.1534)
            doc['levels'].append(row);save()
            for j,s in enumerate(times):
                if j:flow.advance(previous,float(s),lev['max_step'],lev['cfl'])
                direct,shape,direct_measures=flow.quantities(float(s));p,v,pp,q=clock.data(float(s))
                coeff,raw=spatial.modes(direct[[0,1,3]])
                if origin is None:origin=coeff.copy()
                W=spatial.projected_station(wa,clock,float(s),held,coeff,origin)
                outward,material_measures=rim_measures(W,p)
                values.append(W.copy())
                # The native first two frame directions are T,e and its fourth stored vector is T cross e.
                # The three parity-preserving radial primary traces define a single periodic angular function.
                record=arc(f'larger-shoulder-{n}-station-{j:03}.npz',s=float(s),metric=[p,v,pp,q],state=flow.state,
                    frame=flow.body,shape_lmn=shape,native_six_physical_jets=direct,radial_primary_coefficients=coeff,
                    native_outward_normal=-flow.body[3],registered_six_physical_jets=W,registered_outward_normal=outward)
                info=dict(index=j,s=float(s),metric=[p,v,pp,q],spatial=material_measures,native=direct_measures,
                          residual_steps=flow.steps,max_courant=flow.max_cfl,object=record)
                row['stations'].append(info);previous=float(s);save()
                if j in (0,len(times)//2,len(times)-1):emit('station',dict(angles=n,**info))
            row['rigid_region']=dict(true_flat_waist_axial_curvature=1/d['d'],
                circular_material_width=.18*wa.rhostar,hard_mark_lower_reserve=1.1534-3*d['d'])
            last=row['stations'][-1]
            # The compact rim is sufficient to restart negative evolution or apply a fresh finite taper.
            row['restart']=arc('larger-shoulder-complete-native-terminal-state-'+str(n)+'.npz',
                s=times[-1],theta=flow.theta,u=flow.u,rho=flow.rho,rho_theta=flow.rhot,
                state=flow.state,frame=flow.body,shape_lmn=shape,metric=last['metric'],registered_u=u,
                primary=coeff,original_waist_primary=origin,registered_six_physical_jets=values[-1],
                native_six_physical_jets=direct,clock=np.array([wa.R,d['d'],clock.floor,clock.plateau,clock.rise,clock.end]))
            levels.append((np.array(values),flow.theta.copy(),flow.body.copy(),shape.copy()))
            row['worst']=dict(gram=max(k['spatial']['gram'] for k in row['stations']),curvature=max(k['spatial']['curvature'] for k in row['stations']),
                              radius=max(k['spatial']['maximum_radius'] for k in row['stations']),step_count=flow.steps)
            save();emit('level',dict(angles=n,mesh=mesh,waist_axial_mark=row['waist_axial_mark'],
                     curvature_witness=row['curvature_witness'],rigid_region=row['rigid_region'],worst=row['worst'],restart=row['restart']))
        low,high=levels
        if len(high[1])!=2*len(low[1]) or max(abs(low[1]-high[1][::2]))>1e-14:
            raise ArithmeticError('Native angular grids were not nested')
        err=np.linalg.norm(low[0]-high[0],axis=-1)
        doc['refinement']=dict(all_registered_six=err.max(axis=(0,2)),terminal_registered_six=err[-1].max(axis=1),
             terminal_native_frame=np.linalg.norm(low[2]-high[2][:,::2],axis=-1).max(axis=1),
             terminal_lmn=np.max(abs(low[3]-high[3][:,::2]),axis=1),shared_physical_radii=len(times),
             original_material_labels=len(u))
        emit('refinement',doc['refinement']);doc['status']='complete';save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':
    main()
