"""Recover one actual paired world in its own full comparison metric's normal polar coordinates."""
import json,math,sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import LinearNDInterpolator
from scipy.optimize import brentq
from actual_local_world import ExactPrimitiveGamma
from negative_shoulder_material_coordinates import CompleteMaterialChart,CanonicalNegativeCoordinates,load_target,sha
from genuine_negative_shoulder_world import PositionShoulder,AdditiveCartesianField,GenuineShoulderCarrier
from free_complete_radial_comparison import FreeRadialComparison
from fixed_core_comparison_maps import compose_layer


def load(path):
    with np.load(path,allow_pickle=False) as f:return {k:np.asarray(f[k]) for k in f}


def restore(root,cfg):
    for key in ('world','primitive','target','layers','bridge','shoulder','continued_world','comparison_bundle'):
        if sha(root/cfg[key+'_member'])!=cfg[key+'_sha256']:raise ValueError('binary checkpoint member '+key)
    data=load(root/cfg['world_member']);base=load(root/cfg['bridge_member']);parent=load(root/cfg['continued_world_member'])
    layers=load(root/cfg['layers_member']);bundle=load(root/cfg['comparison_bundle_member'])
    pair=json.loads((root/cfg['continued_pair_member']).read_text())
    if pair['actual_joint_state_sha256']!=cfg['actual_joint_state_sha256']:raise ValueError('unexpected parent identity')
    if pair['world_sha256']!=cfg['continued_world_sha256'] or pair['comparison_sha256']!=cfg['comparison_bundle_sha256']:
        raise ValueError('split parent pair')
    if str(parent['actual_joint_state_sha256'])!=str(bundle['actual_joint_state_sha256']) or str(parent['actual_joint_state_sha256'])!=pair['actual_joint_state_sha256']:
        raise ValueError('wrong common parent identity')
    for key in ('material_chart_coefficients','material_chart_cells','material_map_composition_json','period','extension','transition'):
        if not np.array_equal(data[key],base[key]):raise ValueError('original construction chart '+key)
    for key,ck in [('fixed_target_sha256','target'),('retained_complete_material_layers_sha256','layers'),
                   ('original_Q64_bridge_sha256','bridge'),('exact_waist_primitive_sha256','primitive'),('shoulder_sha256','shoulder')]:
        if str(parent[key])!=cfg[ck+'_sha256']:raise ValueError('wrong original physical definition '+key)
    chart=CompleteMaterialChart(data,layers);target,R=load_target(root,cfg,data)
    co=CanonicalNegativeCoordinates(target,R,cfg['lambda'],.45)
    mt=FreeRadialComparison(target,int(bundle['metric_control_count']),.97);mt.parameter=bundle['metric_parameter'].copy()
    if not np.array_equal(mt.controls(),bundle['metric_control_matrices']) or not np.array_equal(mt.knots,bundle['metric_control_knots']):
        raise ValueError('complete comparison controls')
    mt.exact_positive_control_certificate()
    extra=bundle['new_layer_coefficients'];cells=int(bundle['new_layer_cells'])
    cert=json.loads(str(bundle['new_layer_certificates_json']))
    if len(cert)!=len(extra) or len(extra)!=cfg['expected_comparison_layers']:raise ValueError('actual comparison count')
    if any(Fraction(int(e['exact_Lipschitz_upper_numerator']),int(e['exact_Lipschitz_upper_denominator']))>=1 for e in cert):
        raise ValueError('lost inverse certificate')
    gamma=ExactPrimitiveGamma(root/cfg['primitive_member']);h=float(parent['exact_Cauchy_height'])
    if h!=float(data['h'])+float(data['extension']):raise ValueError('physical Cauchy height')
    shoulder=PositionShoulder(root/cfg['shoulder_member'],gamma,h)
    field=AdditiveCartesianField(int(parent['outer_base_cells']),parent['outer_base_coefficients'],int(parent['free_world_cells']),parent['free_world_coefficients'])
    carrier=GenuineShoulderCarrier(field,chart,co,shoulder,float(parent['blend_core']),float(parent['blend_end']))
    def qmap(w):
        Q=chart.six(w)
        for coeff in extra:Q=compose_layer(Q,coeff,cells,.97)
        return Q
    return carrier,qmap,mt,co,parent,pair


def metric_jets(mt,r):
    r=np.asarray(r);s=r*r;G=mt.radial_jets(s)
    a,b,c=G[0,:,0,0],G[0,:,0,1],G[0,:,1,1];da,db,dc=2*r*G[1,:,0,0],2*r*G[1,:,0,1],2*r*G[1,:,1,1]
    speed=np.sqrt(a-b*b/c);v1=(da-2*b*db/c+b*b*dc/c**2)/(2*speed)
    f=r*np.sqrt(c);nz=r>0;ps=np.zeros_like(r);ps[nz]=b[nz]/(r[nz]*c[nz])
    pss=np.zeros_like(r);pss[nz]=db[nz]/(r[nz]*c[nz])-ps[nz]*(1/r[nz]+dc[nz]/c[nz])
    return speed,v1,f,ps,pss


def prim(mt,rmax):
    # Integrate each smooth radial interval separately. A fixed normalization
    # at the hard shoulder is applied after integration.
    points=np.unique(np.r_[0.,rmax,np.sqrt(np.unique(mt.knots)),np.sqrt(np.unique(mt.base.density.model.knots))])
    points=points[(points>=0)&(points<=rmax)];state=[0.,0.];sols=[]
    def rhs(r,y):
        sp,_,_,ps,_=metric_jets(mt,np.array([r]))
        return [sp[0],ps[0]]
    for aa,bb in zip(points[:-1],points[1:]):
        sol=solve_ivp(rhs,(aa,bb),state,rtol=2e-11,atol=1e-13,method='DOP853',dense_output=True)
        if not sol.success:raise ValueError('metric radial primitive')
        sols.append(sol.sol);state=sol.y[:,-1]
    def at(rr):
        rr=np.asarray(rr);out=np.empty((len(rr),2));ii=np.clip(np.searchsorted(points,rr,side='right')-1,0,len(sols)-1)
        for j in np.unique(ii):out[ii==j]=sols[j](rr[ii==j]).T
        return out
    return at


class Inverse:
    def __init__(self,qmap):
        self.qmap=qmap
        ring=np.linspace(0,1,43)[1:,None]*np.exp(2j*np.pi*np.arange(128)/128)
        src=np.r_[0j,ring.ravel()];dst=qmap(src)[:,0]
        self.guess=LinearNDInterpolator(dst,np.stack([src.real,src.imag],axis=1))
    def at(self,target):
        pred=self.guess(target);nan=~np.isfinite(pred).all(axis=1);pred[nan]=target[nan]
        z=pred[:,0]+1j*pred[:,1];t=target[:,0]+1j*target[:,1]
        z/=np.maximum(abs(z),1);hist=[]
        for it in range(28):
            raw=self.qmap(z);err=raw[:,0]-target;res=np.linalg.norm(err,axis=1);bad=res>2e-13;hist.append(float(np.linalg.norm(err,axis=1).max()))
            if not bad.any():return z,raw,hist
            Jac=raw[bad,1:3];dz=np.linalg.solve(Jac.transpose(0,2,1),err[bad,:,None])[:,:,0]
            step=dz[:,0]+1j*dz[:,1]; zb=z[bad].copy();target_b=target[bad]
            factor=np.ones(len(step));ind=np.arange(len(step));prev=res[bad]
            # Per-point monotone backtracking for the fully composed 84-layer map.
            for sub in range(22):
                trial=zb[ind]-factor[ind]*step[ind];inside=abs(trial)<=1+4e-15
                accept=np.zeros(len(ind),bool)
                if inside.any():
                    tri=trial[inside]/np.maximum(1.,abs(trial[inside]))
                    fwd=self.qmap(tri)[:,0]
                    accept[inside]=np.linalg.norm(fwd-target_b[ind[inside]],axis=1)<prev[ind[inside]]
                zb[ind[accept]]=trial[accept]/np.maximum(1.,abs(trial[accept]))
                ind=ind[~accept]
                if not len(ind):break
                factor[ind]*=.5
            if len(ind):raise ArithmeticError('inverse line search failed '+str(prev[ind].max()))
            z[bad]=zb
        raise ArithmeticError('inverse material comparison chart failed '+str(hist))


def second(A,I,J):
    return I[:,0,None]*J[:,0,None]*A[:,3]+(I[:,0,None]*J[:,1,None]+I[:,1,None]*J[:,0,None])*A[:,4]+I[:,1,None]*J[:,1,None]*A[:,5]


def relative(G,H):
    L=np.linalg.inv(np.linalg.cholesky(H))
    return np.linalg.eigvalsh(L@G@L.transpose(0,2,1))


def rows(carrier,mapper,mt,inv,radii,angles,arcs,psi):
    nr=len(radii);N=len(angles);r=np.repeat(radii,N);u=np.tile(angles,nr)
    sp,v1,f,ps,pss=metric_jets(mt,radii)
    sp,v1,f,ps,pss=(np.repeat(y,N) for y in (sp,v1,f,ps,pss))
    ray=np.exp(1j*(u-np.repeat(psi,N)));q=r*ray
    qr=ray*(1-1j*r*ps);qrr=ray*(-2j*ps-r*ps*ps-1j*r*pss)
    qj=np.stack([q,1j*q,qr/sp,-q,1j*qr/sp,qrr/sp**2-qr*v1/sp**3],axis=1)
    qrj=np.stack([qj.real,qj.imag],axis=2)
    allw=[];allz=[];reports=[];frames=[];coords=[];jets=[]
    for st in range(0,len(q),2300):
        ix=slice(st,min(st+2300,len(q)));T=qrj[ix];z,Q,history=inv.at(T[:,0])
        W=carrier.evaluate(z);Jinv=np.linalg.inv(Q[:,1:3]);du=T[:,1:3]@Jinv
        X=np.empty((len(z),6,3));X[:,0]=W[:,0];X[:,1:3]=du@W[:,1:3]
        for kk,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            U,V=du[:,a],du[:,b]
            sec=np.einsum('ni,nij->nj',T[:,3+kk]-second(Q,U,V),Jinv)
            X[:,3+kk]=np.einsum('ni,nij->nj',sec,W[:,1:3])+second(W,U,V)
        ff=f[ix];orth=T[:,1:3]@mt.at(T[:,0])@T[:,1:3].transpose(0,2,1)
        gg=X[:,1:3]@X[:,1:3].transpose(0,2,1)
        diag=np.zeros_like(gg);diag[:,0,0]=ff**2;diag[:,1,1]=1.
        ev=relative(gg,diag)
        raw_ev=relative(W[:,1:3]@W[:,1:3].transpose(0,2,1),mt.pullback(Q))
        dot=lambda a,b:np.sum(a*b,axis=1)
        a=np.linalg.norm(X[:,2],axis=1);V=X[:,2]/a[:,None];shear=dot(X[:,1],V)
        tangent=X[:,1]-shear[:,None]*V;length=np.linalg.norm(tangent,axis=1);tt=tangent/length[:,None]
        normal=np.cross(tt,V);bb=dot(X[:,5],tt)/a;nn=-dot(X[:,5],normal)/a
        mm=-(dot(X[:,4],normal)+shear*nn)/length
        ctrl=np.stack([a,bb,mm,nn],axis=1)
        frame=np.stack([tt,V,normal],axis=-1)
        II=np.stack([dot(X[:,3],normal),dot(X[:,4],normal),dot(X[:,4],normal),dot(X[:,5],normal)],axis=1).reshape(-1,2,2)
        ch=relative(II,gg)
        reports.append(dict(inverse=max(history[-1:]),newton_steps=len(history)-1,
                            canonical_tensor_error=float(np.max(abs(relative(orth,diag)-1))),
                            gram_spectral_representation_error=float(abs(raw_ev-ev).max()),
                            gram_peak=float(abs(ev-1).max()),principal_curvature=float(abs(ch).max()),
                            inverse_min_J=float(np.linalg.svd(Q[:,1:3],compute_uv=False)[:,-1].min()),
                            meridian_speed_error=float(abs(a-1).max()),meridian_geodesic_connection=float(abs(bb).max())))
        allw.append(X);allz.append(z);frames.append(frame);coords.append(ctrl);jets.append(ev)
    shape=lambda b:np.concatenate(b).reshape((nr,N)+b[0].shape[1:])
    return dict(orthogonal_world_six=shape(allw),material=shape(allz),orthogonal_frames=shape(frames),
                actual_four_controls=shape(coords),relative_Gram=shape(jets),polar_radius=radii,
                meridian_arclength=arcs,angle_origin=psi,material_angle=angles,
                comparison_circumference_radius=metric_jets(mt,radii)[2]),reports

def audit_frames(field):
    X=field['orthogonal_world_six'];R=field['orthogonal_frames'];a,b,m,n=field['actual_four_controls'].transpose(2,0,1)
    T,V,N=R[:,:,:,0],R[:,:,:,1],R[:,:,:,2]
    dot=lambda p,q:np.sum(p*q,axis=-1)
    al=dot(X[:,:,5],V);Vell=(X[:,:,5]-al[:,:,None]*V)/a[:,:,None]
    c=dot(X[:,:,1],V);length=dot(X[:,:,1],T)
    cl=dot(X[:,:,4],V)+dot(X[:,:,1],Vell)
    raw=X[:,:,4]-cl[:,:,None]*V-c[:,:,None]*Vell
    Tell=(raw-dot(raw,T)[:,:,None]*T)/length[:,:,None]
    Nell=np.cross(Tell,V)+np.cross(T,Vell);Rl=np.stack([Tell,Vell,Nell],axis=-1)
    A=R.swapaxes(-1,-2)@Rl;model=np.zeros_like(A)
    model[:,:,0,1]=b;model[:,:,0,2]=m;model[:,:,1,2]=n;model-=model.swapaxes(-1,-2).copy()
    return dict(angular_frame_rotation_identity=float(abs(A-model).max()),
                velocity_identity=float(abs(a[:,:,None]*V-X[:,:,2]).max()),
                baseline_acceleration_identity=float(abs(X[:,:,5]-al[:,:,None]*V-a[:,:,None]*(b[:,:,None]*T-n[:,:,None]*N)).max()))


def main():
    cpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cpath.read_text());out.mkdir(exist_ok=True,parents=True)
    carrier,qmap,mt,co,parent,pair=restore(root,cfg);inv=Inverse(qmap)
    rmax=brentq(lambda r:float(co.depth(np.array([r*r]))[0])-float(parent['blend_core']),np.sqrt(.97),1.,xtol=4e-15)
    at=prim(mt,rmax);angle=float(co.six(np.array([[rmax,0.]]))[0,0,0]);shift=angle-at([rmax])[0,1]
    qp=np.array([[0.,0.]]);zp,P,hist=inv.at(qp);Wp=carrier.evaluate(zp)
    pole=dict(material=[float(zp[0].real),float(zp[0].imag)],
              relative_Gram=relative(Wp[:,1:3]@Wp[:,1:3].transpose(0,2,1),mt.pullback(P))[0].tolist())
    print('REAL_COMPARISON_POLAR_FAN',json.dumps(dict(pair=pair['actual_joint_state_sha256'],layers=cfg['expected_comparison_layers'],
          D=float(parent['diameter_bound']),r=float(parent['normal_radius']),hard_radius=rmax,
          hard_depth=float(co.depth(np.array([rmax*rmax]))[0]),arclength=list(map(float,at([rmax])[0])),phase_shift=shift,pole=pole)),flush=True)
    reports=[];np.savez_compressed(out/'actual-polar-point-world-and-comparison.npz',original_material=zp,world=Wp,comparison=P)
    for key,(nr,nt,offset) in enumerate(cfg['orthogonal_grids']):
        # Include the actual core edge as well as both collars of the transition,
        # and use the same radial primitive at every resolution.
        uv=np.linspace(0.,1.,nr)
        rr=rmax*np.maximum(1e-5,np.sin(np.pi*uv/2))
        rr=np.unique(np.r_[rr,np.maximum(rmax-1e-6,0),rmax,np.sqrt(.97),
             np.sqrt(np.unique(mt.knots))[(np.unique(mt.knots)>0)&(np.unique(mt.knots)<rmax**2)]])
        th=(np.arange(nt)+offset)*2*np.pi/nt
        primitive=at(rr);field,rows0=rows(carrier,qmap,mt,inv,rr,th,primitive[:,0],primitive[:,1]+shift)
        rrpt={k:max(row[k] for row in rows0) for k in rows0[0] if k!='inverse_min_J'}
        rrpt['inverse_min_J']=min(row['inverse_min_J'] for row in rows0);rrpt.update(audit_frames(field))
        rrpt.update(nangle=nt,nradius=len(rr));reports.append(rrpt)
        if rrpt['canonical_tensor_error']>1e-7 or rrpt['gram_spectral_representation_error']>1e-7:
            raise RuntimeError('the actual comparison pullback did not match its orthogonal coordinates')
        print('TRUE_MATERIAL_AND_POLAR_GRAM_AND_GENERATORS',json.dumps(rrpt),flush=True)
        np.savez_compressed(out/f'parent-physical-orthogonal-four-generator-field-{key}.npz',
                pair=pair['actual_joint_state_sha256'],source_world=cfg['continued_world_sha256'],
                source_comparison=cfg['comparison_bundle_sha256'],normal_radius=float(parent['normal_radius']),
                diameter=float(parent['diameter_bound']),
                outward_sign=-float(parent['outward_sign']),positive_ray_numerators=parent['positive_ray_numerators'],**field)
        (out/'summary.json').write_text(json.dumps(dict(pole=pole,canonical_azimuth_shift=shift,reports=reports),indent=2))


if __name__=='__main__':main()
