"""Continue one induced initial metric through the prescribed spindle cap path using physical spatial fields."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.interpolate import CubicSpline
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree

import r939_assemble_the_joint_finite_metric_bands_for_a_true_middle_deformation_and_two_actual_endpoint_spindle_fields as lib
import r939_exchange_the_closed_ring_and_center_displacements_on_fourteen_spindle_layouts_and_a_new_independent_world as closed

ORD = [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
tr = lib.tr


def pose_field(t, s, u, donor, ring, ring_x, parent_x, cfg):
    pieces = []
    for ids in np.array_split(np.arange(len(s)), int(np.ceil(len(s)/430))):
        q, a = s[ids], u[ids]
        y, h, _, _ = donor.world.read(t,q,a)
        y = donor.from_meridian(t,q,a,y,h)
        y = closed.Frame(t,q,a,y,h,None,None,ring,cfg).change(ring_x)
        b = lib.material_basis(q,a,lib.knots(cfg),cfg['deform_angles'],ORD)
        native = y.copy()
        native[0] -= np.array([2433437,-159725,-75724])/1048576
        mask = lib.patch.taper(lib.patch.square(native),cfg['initial_mask_flat']**2,cfg['initial_mask_stop']**2)
        clipped = lib.mixed_basis(b,mask)
        wt = lib.blend(t)
        c = parent_x.reshape(3,3,-1).transpose(0,2,1)
        pieces.append(y+np.stack([wt[0]*(ba@c[0])+bb@(wt[1]*c[1]+wt[2]*c[2]) for ba,bb in zip(clipped,b)]))
    return np.concatenate(pieces,axis=1)


class Spatial:
    def __init__(self, s, u, initial, cfg):
        self.s,self.u = s,u
        self.initial = initial
        self.cfg = cfg
        self.B = lib.material_basis(s,u,lib.knots(dict(deform_end=cfg['deform_end'],deform_cells=cfg['path_cells'])),
                                  cfg['path_angles'],ORD)
        self.n = self.B[0].shape[1]
        self.D = 3*self.n
        P0 = lib.cap.tangent(initial)
        self.G = tr(P0)@P0
        self.C = tr(np.linalg.inv(np.linalg.cholesky(self.G)))
        self.tree = cKDTree(np.column_stack((s,np.cos(u),np.sin(u))))
        self.smooth = self.regularity()

    def regularity(self):
        na = self.cfg['path_angles']
        nr = self.n//na
        # Extend by zero into the hard collars and periodically in angle.
        ir = np.arange(self.n).reshape(nr,na)
        r,c,w = [],[],[]
        for i in range(nr):
            for j in range(na):
                p = int(ir[i,j])
                for di,dj,scale in ((1,0,1.),(0,1,1.)):
                    row = (2*p)+(dj!=0)
                    for k,val in ((-1,1),(0,-2),(1,1)):
                        ii = i+k*di
                        if 0<=ii<nr:
                            r.append(row); c.append(ir[ii,(j+k*dj)%na]); w.append(val*scale)
        one = sparse.csr_matrix((w,(r,c)),shape=(2*self.n,self.n))
        return sparse.kron(sparse.eye(3,format='csr'),one,format='csr')

    def jets(self, raw, c):
        if not np.any(c):
            return raw
        return raw+np.stack([b@c.reshape(3,self.n).T for b in self.B])

    def eps(self,Y):
        C = lib.cap.tangent(Y)@self.C
        e,v = np.linalg.eigh(tr(C)@C)
        return e-1,self.C@v

    def metric_rows(self,Y,ids,focus=True):
        e,vec = self.eps(Y)
        P = lib.cap.tangent(Y)
        top = max(float(np.abs(e[ids]).max()),.002)
        rows,rhs = [],[]
        for v in (vec[ids,:,0],vec[ids,:,1],(vec[ids,:,0]+vec[ids,:,1])/np.sqrt(2),
                  (vec[ids,:,0]-vec[ids,:,1])/np.sqrt(2)):
            Pv = (P[ids]@v[:,:,None])[:,:,0]
            residual = np.sum(Pv**2,axis=1)-1
            weight = .40+2.6*(np.abs(residual)/top)**2 if focus else np.ones(len(ids))
            B = lib.scale(self.B[1][ids],v[:,0])+lib.scale(self.B[2][ids],v[:,1])
            rows.append(lib.columns(B,2*Pv*weight[:,None]))
            rhs.append(-weight*residual)
        return rows,rhs,e,vec

    def curvature_rows(self,Y):
        K,V,_,I,N = lib.md.core.prev.shape.principal(Y)
        P = lib.cap.tangent(Y)
        blocks,values = [],[]
        for j,sign in ((0,-1.),(1,1.)):
            curv = sign*K[:,j]
            ids = np.flatnonzero(curv>self.cfg['curvature_soft'])
            if not len(ids):
                continue
            a,b = V[ids,:,j].T
            Pv = (P[ids]@V[ids,:,j,None])[:,:,0]
            acc = a[:,None]**2*Y[3,ids]+2*(a*b)[:,None]*Y[4,ids]+b[:,None]**2*Y[5,ids]
            T = np.linalg.solve(I[ids],tr(P[ids])@acc[:,:,None])[:,:,0]
            B = [m[ids] for m in self.B]
            dd = lib.scale(B[3],a*a)+lib.scale(B[4],2*a*b)+lib.scale(B[5],b*b)-lib.derivative(B,T)
            blocks.append(self.cfg['curvature_weight']*(lib.columns(dd,sign*N[ids])+
                             lib.columns(lib.derivative(B,V[ids,:,j]),-2*curv[ids,None]*Pv)))
            values.append(self.cfg['curvature_weight']*(self.cfg['curvature_soft']-curv[ids]))
        return blocks,values

    def chords(self,Y,e,V):
        cfg = self.cfg
        pos = np.arange(0,len(e),cfg['edge_stride'])
        lengths = np.array(cfg['edge_lengths'])
        starts = np.unique(np.r_[pos,np.argsort(np.max(abs(e),axis=1))[-36:]])
        pairs = []
        for k in (0,1):
            ends = np.stack((self.s[starts],self.u[starts]),axis=1)[:,None,:]+V[starts,:,k][:,None,:]*lengths[None,:,None]
            _,right = self.tree.query(np.stack((ends[:,:,0],np.cos(ends[:,:,1]),np.sin(ends[:,:,1])),axis=-1))
            pairs.append(np.stack(np.broadcast_arrays(starts[:,None],right),axis=-1).reshape(-1,2))
        i,j = np.unique(np.sort(np.concatenate(pairs),axis=1),axis=0).T
        D0 = np.linalg.norm(self.initial[0,j]-self.initial[0,i],axis=1)
        good = (D0>.06)&(D0<1.2)
        i,j,d = i[good],j[good],D0[good]
        chord = Y[0,j]-Y[0,i]
        ell = np.linalg.norm(chord,axis=1)
        r = cfg['radius']
        # These bounds use reach only as a design requirement on the proposed family.
        low = 2*r*np.sin(d/(2*r))
        high = 2*r*np.arcsin(d/(2*r))
        goal = np.clip(ell,low,high)
        active = abs(ell-goal)>1e-9
        if not np.any(active):
            return [],[],0.,0
        i,j,ell,chord = i[active],j[active],ell[active],chord[active]
        target = goal[active]-ell
        divisor = np.maximum(ell,.05)
        weight = cfg['edge_weight']/divisor
        B = self.B[0][j]-self.B[0][i]
        return [lib.columns(B,chord*(weight/ell)[:,None])],[target*weight],float(np.max(abs(target))),len(i)

    def summary(self,Y,p,n,balls):
        e,_ = self.eps(Y)
        k = lib.md.core.prev.shape.principal(Y)[0]
        i,j = np.unravel_index(np.argmax(abs(e)),e.shape)
        l,m = np.unravel_index(np.argmax(abs(k)),k.shape)
        gap = float(lib.md.core.prev.prev.pair_gap(Y,p,n,self.cfg['radius'])) if balls else None
        return dict(e=float(abs(e[i,j])),rms=float(np.mean(e*e)**.5),k=float(abs(k[l,m])),
                    metric_at=[float(self.s[i]),float(self.u[i])],k_at=[float(self.s[l]),float(self.u[l])],ball=gap)


def velocity_probe(z,cfg,out,report,save):
    # Test the complete moving donor field and its prescribed hard velocity, without assuming smooth-time rigidity.
    donor = closed.rings.SavedWorld(cfg)
    with np.load('rings/closed-latitudes-and-centers.npz') as a:
        ring = (a['times'],a['knots'],a['coeff'])
    with np.load('rings/accepted-latitude-and-center-update.npz') as a:ring_x=a['x']
    with np.load('nestedparent/three-actual-time-section-controls.npz') as a:parent_x=a['controls']
    candidates=np.flatnonzero(abs(z['s'])>cfg['deform_end']+.012)
    extra=candidates[np.linspace(0,len(candidates)-1,min(140,len(candidates))).astype(int)] if len(candidates) else []
    ids=np.unique(np.r_[np.linspace(0,len(z['s'])-1,cfg['probe_points']).astype(int),extra]).astype(int)
    s,u = z['s'][ids],z['u'][ids]
    native = z['physical_world'][0][:,ids]
    actual = pose_field(0.,s,u,donor,ring,ring_x,parent_x,cfg)
    recovery = float(np.max(abs(actual-native)))
    if recovery>3e-7:
        raise ValueError(f'initial physical jet mismatch {recovery}')
    system=Spatial(s,u,native,cfg);P=lib.cap.tangent(native)
    hard=abs(s)>cfg['deform_end']+.012
    if np.count_nonzero(hard)<12:raise ValueError('too few hard cap points for the velocity test')
    all_ids=np.arange(len(s))
    R,_,_,_=system.metric_rows(native,all_ids,False)
    A=sparse.vstack(R,format='csr')
    if np.linalg.norm(A.data)==0:raise ValueError('empty compatibility matrix')
    probes=[];velocity=[]
    for h in cfg['probe_steps']:
        y=pose_field(h,s,u,donor,ring,ring_x,parent_x,cfg)
        vel=(y-actual)/h
        Q=lib.cap.tangent(vel)
        # metric_rows uses the two true principal directions and the two diagonal bisectors at I0.
        _,v=system.eps(native);b=[]
        for w in (v[:,:,0],v[:,:,1],(v[:,:,0]+v[:,:,1])/np.sqrt(2),(v[:,:,0]-v[:,:,1])/np.sqrt(2)):
            b.append(2*np.sum((P@w[:,:,None])[:,:,0]*(Q@w[:,:,None])[:,:,0],axis=1))
        load=np.concatenate(b)
        sol=lsmr(A,-load,atol=1e-10,btol=1e-10,maxiter=1000)
        res=load+A@sol[0]
        center=native[0,hard].mean(axis=0)
        offsets=native[0,hard]-center
        rot=np.stack([np.cross(np.broadcast_to(e,offsets.shape),offsets) for e in np.eye(3)],axis=-1)
        rigid=np.concatenate((np.tile(np.eye(3),(len(offsets),1,1)),rot),axis=-1).reshape(-1,6)
        W=vel[0,hard].ravel()
        twist=np.linalg.lstsq(rigid,W,rcond=1e-13)[0]
        nonrigid = (W-rigid@twist).reshape(-1,3)
        probes.append(dict(h=h,full_metric_speed=float(abs(load).max()),hard_metric_speed=float(abs(load.reshape(4,-1)[:,hard]).max()),
                  fitted_metric_speed=float(abs(res).max()),fitted_rms=float(np.mean(res**2)**.5),
                  polar_speed_after_ambient_twist=float(np.linalg.norm(nonrigid,axis=1).max()),
                  lsmr_stop=int(sol[1]),lsmr_iterations=int(sol[2]),normal_res=float(sol[4])))
        velocity.append(dict(velocity=vel,control=sol[0],ambient=twist,rhs=load,residual=res))
        np.savez_compressed(out/f"initial-velocity-{len(probes)}.npz",s=s,u=u,**velocity[-1]);save()
    report['initial_velocity']=dict(recovery=recovery,hard_count=int(hard.sum()),points=len(ids),probes=probes,
                         change_between_two_velocity_estimators=float(np.max(abs(velocity[-1]['velocity']-velocity[-2]['velocity']))))
    print('NEW_INITIAL_SPINDLE_VELOCITY',json.dumps(report['initial_velocity']),flush=True);save()


def merit(a,cfg):
    return a['e']+.25*a['rms']+cfg['merit_bend']*max(0.,a['k']-cfg['bend_gate'])


def path(z,sys,cfg,out,report,save):
    controls=[np.zeros(sys.D)]
    times=z['times']
    if times[0]!=0. or times[-1]!=1. or np.any(np.diff(times)<=0):
        raise ValueError('the continuation requires the full ordered unit interval')
    for it,t in enumerate(times):
        raw=z['physical_world'][it];p=z['poles'][it];n=z['pole_normals'][it]
        if it==0:
            a=sys.summary(raw,p,n,True)
            report['initial_summary']=a;save()
            if a['e']>1e-8:raise ValueError('the initial immersion does not induce the stated reference')
            continue
        direct=sys.summary(raw,p,n,False)
        c=controls[-1].copy()
        a=sys.summary(sys.jets(raw,c),p,n,False)
        if merit(direct,cfg)<merit(a,cfg):
            # Retain the genuinely transported predictor; zero coefficients remain an available comparison.
            alternate=np.zeros_like(c)
        else:alternate=None
        trace=dict(t=float(t),raw=direct,predictor=a,steps=[])
        if alternate is not None and merit(a,cfg)>1.3*merit(direct,cfg):
            c=alternate;a=direct;trace['predictor_restarted']=True
        for step in range(cfg['path_sweeps']):
            Y=sys.jets(raw,c)
            ids=np.arange(0,len(sys.s),cfg['sample_stride'])
            eall,_=sys.eps(Y)
            ids=np.unique(np.r_[ids,np.argsort(np.abs(eall).max(axis=1))[-100:]])
            A,b,e,V=sys.metric_rows(Y,ids)
            B,d=sys.curvature_rows(Y);A.extend(B);b.extend(d)
            B,d,gap,nedges=sys.chords(Y,e,V);A.extend(B);b.extend(d)
            reg=cfg['path_regularization']
            A.extend([reg*sys.smooth,cfg['path_ridge']*sparse.eye(sys.D,format='csr')])
            b.extend([-reg*(sys.smooth@c),-cfg['path_ridge']*.16*c])
            mat=sparse.vstack(A,format='csr');rhs=np.concatenate(b)
            ns=np.maximum(np.asarray(mat.power(2).sum(axis=0)).ravel()**.5,.01)
            inner=lsmr(mat@sparse.diags(1/ns),rhs,atol=2e-6,btol=2e-6,maxiter=cfg['path_iterations'])
            delta=inner[0]/ns
            mx=max(np.linalg.norm(delta.reshape(3,-1).T,axis=1).max(),1e-12)
            delta*=min(1,cfg['velocity_trust']/mx)
            record=dict(krylov=int(inner[2]),finite_chord_gap=gap,active_pairs=nedges,trials=[],chosen=None)
            winner=c;best=merit(a,cfg)
            for alpha in cfg['line_search']:
                v=c+alpha*delta
                Z=sys.jets(raw,v);summary=sys.summary(Z,p,n,False)
                score=merit(summary,cfg)
                trial=dict(alpha=alpha,e=summary['e'],k=summary['k'],objective=score);record['trials'].append(trial)
                if score>=best-1e-8:continue
                trial['ball']=float(lib.md.core.prev.prev.pair_gap(Z,p,n,cfg['radius']))
                if trial['ball']>cfg['ball_tolerance']:continue
                winner=v;best=score;record['chosen']=trial
            trace['steps'].append(record)
            if record['chosen'] is None:break
            c=winner;a=sys.summary(sys.jets(raw,c),p,n,False)
        controls.append(c)
        trace['final']=sys.summary(sys.jets(raw,c),p,n,True)
        trace['max_physical_control']=float(np.linalg.norm(c.reshape(3,-1).T,axis=1).max())
        report['stations'].append(trace)
        np.savez_compressed(out/'time-continuation.npz',time=times[:len(controls)],coefficient=np.stack(controls),
                            spatial_knots=lib.knots(dict(deform_end=cfg['deform_end'],deform_cells=cfg['path_cells'])),
                            angles=cfg['path_angles'])
        save();print('TRUE_INITIAL_METRIC_CONTINUATION_STATION',json.dumps(dict(t=float(t),before=direct,after=trace['final'],
                      real_steps=sum(k['chosen'] is not None for k in trace['steps']))),flush=True)
    return CubicSpline(times,np.stack(controls),axis=0,bc_type='natural')


def audit(z,fitted,cfg,out,tag):
    sys=Spatial(z['s'],z['u'],z['physical_world'][0],cfg);rows=[];world=[]
    if z['times'][0]!=0.:raise ValueError('no initial induced tensor at independent addresses')
    for t,raw,p,n in zip(z['times'],z['physical_world'],z['poles'],z['pole_normals']):
        c=fitted(t)
        if t==0. and np.any(c):raise ValueError('initial shape changed')
        Y=sys.jets(raw,c);world.append(Y)
        rows.append(dict(t=float(t),before=sys.summary(raw,p,n,True),after=sys.summary(Y,p,n,True)))
    np.savez_compressed(out/f"initial-metric-continuation-layout-{tag}.npz",s=sys.s,u=sys.u,times=z['times'],
                        physical_world=np.stack(world),reference=sys.G,poles=z['poles'],pole_normals=z['pole_normals'])
    return rows


def run(cfg,out):
    rep=dict(reference='all native material points of actual t=0, frozen throughout',source=cfg['shoot_source'],stations=[],audits=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    save()
    z=lib.ray.patch.portable.arrays(Path('pathworld')/cfg['shoot_training'])
    try:
        velocity_probe(z,cfg,out,rep,save)
    except (ValueError,ArithmeticError) as err:
        rep['initial_velocity_unavailable']=repr(err);save()
        print('INITIAL_VELOCITY_VALIDATION_FAILURE',repr(err),flush=True)
    system=Spatial(z['s'],z['u'],z['physical_world'][0],cfg)
    fitted=path(z,system,cfg,out,rep,save)
    for tag,file in enumerate([cfg['shoot_training']]+cfg['shoot_held']):
        other=z if tag==0 else lib.ray.patch.portable.arrays(Path('pathworld')/file)
        rows=audit(other,fitted,cfg,out,tag)
        rep['audits'].append(dict(layout=file,rows=rows))
        summary=dict(layout=file,times=len(rows),peak_before=max(v['before']['e'] for v in rows),
                     peak_after=max(v['after']['e'] for v in rows),curvature=max(v['after']['k'] for v in rows),
                     ball=max(v['after']['ball'] for v in rows),earliest_spectral_exit=next(
                         (v['t'] for v in rows if v['after']['e']>1e-6),None))
        print('INITIAL_METRIC_COMPLETE_SHAPE_FAMILY',json.dumps(summary),flush=True);save()


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
