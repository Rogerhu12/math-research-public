"""Choose one existing cap and fit a single marked-plateau sphere in material coordinates."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
import time
import traceback
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import brentq
from scipy.spatial import cKDTree

import r938_keep_a_true_rotating_plateau_patch_on_the_scaled_waist_of_one_spindle_bridge as neck

family,forms=neck.family,neck.forms
prev,direct,polar=family.prev,family.direct,family.polar


def restore(path,q):
    cap=polar.PhysicalDisk.__new__(polar.PhysicalDisk)
    with np.load(path,allow_pickle=False) as f:
        if float(f['phase'])!=q or int(f['zero_basis_degree'])!=20:raise ValueError('Incorrect physical disk')
        raw=f['disk_bernstein'].copy();breaks=f['disk_radial_breaks'].copy()
        # Freeze the exact two-mirror projection of the finite Cartesian disk. The true
        # polynomial solution has these symmetries. The parent floating-point archive
        # is also read on its own so that the modification is measured explicitly.
        projected=np.zeros_like(raw)
        projected[:,:,1::2,0]=raw[:,:,1::2,0].real
        projected[:,:,1::2,1]=1j*raw[:,:,1::2,1].imag
        projected[:,:,::2,2]=raw[:,:,::2,2].real
        cap.data=BPoly(projected,breaks)
        delta=BPoly(projected-raw,breaks)
        # An ordinary real Fourier series doubles every non-DC, non-Nyquist coefficient.
        # Bernstein convexity gives an envelope for each physical cylindrical derivative.
        k=np.arange(raw.shape[2]);mult=np.full_like(k,2);mult[[0,-1]]=1
        cap.projection_delta=[]
        for i,j in forms.orders:
            field=delta.derivative(i).c
            part=np.sum(abs(field)*(mult*k**j)[None,None,:,None],axis=2)
            cap.projection_delta.append(float(np.linalg.norm(part,axis=-1).max()) )
        cap.parent=polar.PhysicalDisk.__new__(polar.PhysicalDisk);cap.parent.data=BPoly(raw,breaks)
        cap.S,cap.r=float(f['disk_S']),float(f['disk_r'])
        cap.coef=f['disk_gnomonic_coefficients'].copy()
    cap.P=cap.S*np.sin(cap.r);cap.v=np.cos(cap.r)
    cap.parent.S,cap.parent.r,cap.parent.P,cap.parent.v=cap.S,cap.r,cap.P,cap.v
    cap.parent.deriv_coeff=[cap.parent.data(cap.r,nu=i)*(-1/cap.S)**i for i in range(3)]
    cap.projection_delta=[w/cap.S**i for w,(i,j) in zip(cap.projection_delta,forms.orders,strict=True)]
    cap.deriv_coeff=[cap.data(cap.r,nu=i)*(-1/cap.S)**i for i in range(3)]
    return cap


class Sample:
    def __init__(self,clock,patch,cm,mesh,opt,old):
        tags=list(mesh.get('recorded_x',[]))+list(patch.stop*np.linspace(0,1,13))
        if clock.a:
            tags.extend(brentq(lambda x:float(clock.base(np.array([x]))[-1][0])-s,0,1)
                        for s in np.linspace(clock.a,2*clock.a,11))
        mesh=dict(mesh,recorded_x=tags)
        self.x,self.t,self.u,self.p=prev.grid_data(clock,cm,mesh)
        self.v,self.vx,self.p,self.d,ss=clock(self.x)
        self.cm=cm;self.opt=opt
        h=direct.hermite_donor(cm,self.t,self.u)
        inherited=forms.Tensor(self.t,self.u,cm.L,7,6).state(old)
        self.arc,self.mask=patch.data(self.x,ss,self.u)
        self.parent=neck.attach(h,self.arc,self.mask)
        self.inherited=inherited-neck.jet_product(self.mask,inherited)
        tensor=forms.Tensor(self.t,self.u,cm.L,opt['radial'],opt['angular'],opt['bumps'])
        self.basis=neck.ProtectedTensor(tensor,self.mask)
        self.origin=None

    def state(self,c,amount):
        return self.parent+amount*self.inherited+self.basis.state(c)

    def report(self,W):
        result=prev.physical_report(W,SimpleNamespace(x=self.t,u=self.u,p=self.p),self.opt)
        z=W[0,...,2];positive=self.t>0
        result['min_height_per_unit_s']=float(np.min(z[positive]/(self.t[positive,None]*self.cm.L)))
        inside=self.mask[0,...,0]==1
        result['rigid_patch_sixjet_defect']=[float(np.linalg.norm((v-w)[inside],axis=-1).max(initial=0)) for v,w in zip(W,self.arc,strict=True)]
        edge=[]
        for j,trace in ((0,prev.old.endpoint_tables(self.cm.wa,self.cm.cap,'left',self.u,0.,0.)),
                        (-1,self.cm.cap.jets(self.u,self.cm.H))):
            edge.append([float(np.linalg.norm(W[i,j]-trace[a,b],axis=-1).max()) for i,(a,b) in enumerate(forms.orders)])
        result['physical_seam_sixjet_errors']=edge
        return result

    def score(self,m):
        return (m['gram']+self.opt['k_weight']*max(0.,m['max_principal_curvature']/self.opt['B']-1)
                +2*max(0.,.251-m['min_support'])+2*max(0.,m['max_center_radius']-1.245)
                +3*max(0.,.06-m['min_height_per_unit_s'])+2*max(0.,.25-m['min_area']))


def cap_sites(cap,H):
    rr=np.r_[np.linspace(cap.r/50,cap.r,50),.0001]
    u=np.arange(128)*2*np.pi/128
    X,Dr,Du=cap.six(rr,u)[:3]
    N=np.cross(Dr,Du);N/=np.linalg.norm(N,axis=-1)[...,None]
    X=X.copy();X[...,2]+=H
    return np.vstack((X.reshape(-1,3),[0,0,H])),np.vstack((N.reshape(-1,3),[0,0,1]))


def parent_disk_read(cap,H,opt):
    row=prev.disk_data(cap,H,opt)
    r=np.linspace(cap.r/48,cap.r,48);u=(np.arange(101)+.17)*2*np.pi/101
    A=polar.angular(cap.data(r),u)
    B=polar.angular(cap.data(r),u+np.pi)
    A[...,2]+=H;B[...,2]+=H
    row.pop('antipodal_D_lower')
    row['actual_upper_lower_sampled_diameter_lower']=max(2*H,float(np.linalg.norm(A-B*np.array([1,1,-1]),axis=-1).max()))
    return row


def signed_chords(cm,S,W):
    # Quarter-domain bridge mirrors and complete disk include both hemispheres.
    X,T,U=W[:3];N=np.cross(U,T);N/=np.maximum(np.linalg.norm(N,axis=-1),1e-15)[...,None]
    x=X.reshape(-1,3);n=N.reshape(-1,3)
    orbit=np.array([[1,1,1],[-1,1,1],[1,-1,1],[-1,-1,1]])
    xs=[x*r for r in orbit];ns=[n*r for r in orbit]
    cx,cn=cap_sites(cm.cap,cm.H);xs.append(cx);ns.append(cn)
    up=np.concatenate(xs);nn=np.concatenate(ns);mir=np.array([1,1,-1])
    cloud=np.vstack((up,up*mir));normal=np.vstack((nn,nn*mir))
    tree=cKDTree(cloud);answer=[]
    for sign in (-1,1):
        # Nearest to the sphere center over every sampled point, with the source itself admissible.
        dist,inds=tree.query(cloud+sign*.25*normal,k=1)
        i=int(np.argmin(dist))
        answer.append(dict(sign=sign,min_center_distance_minus_radius=float(dist[i]-.25),
               source=cloud[i].tolist(),nearest=cloud[inds[i]].tolist(),distance=float(np.linalg.norm(cloud[i]-cloud[inds[i]]))))
    return dict(points=len(cloud),signed=answer,diameter_lower=2*float(np.linalg.norm(cloud,axis=1).max()),
                scope='Sampled sphere-center distances, including cap, waist, reflected sides and both poles')


def selection(clock,patch,wa,caps,controls,opt):
    rows=[];feasible=[];B=opt['B'];settings=opt['selection_mesh']
    for i,(q,cap) in enumerate(zip(np.linspace(0,1,5),caps,strict=True)):
        c=SimpleNamespace(wa=wa,cap=cap,stem=0.,s0=0.,L=clock.L,H=1.)
        window=family.placement(c,cap,B)
        parent_metrics=parent_disk_read(cap.parent,c.H,opt)
        projected_metrics=prev.disk_data(cap,c.H,opt)
        lower=max(opt['height_floor'],window['H_lower']);upper=min(opt['height_ceiling'],window['H_upper'])
        trial=[];row=dict(phase=float(q),directional_window=window,allowed=[lower,upper],trials=trial,reference_H=c.H,real_parent=parent_metrics,
                 projected_disk=projected_metrics,physical_sixjet_projection_envelope=cap.projection_delta)
        rows.append(row)
        if upper<lower or window['horizontal_excess']>1e-8:continue
        w=prev.phase_weights(q)
        old=(w@controls).reshape(3,7,6)
        for H in np.unique(np.linspace(lower,upper,5)):
            c.H=float(H)
            disk=prev.disk_data(cap,c.H,opt)
            dtest=(disk['principal_curvature_peak']<B and disk['antipodal_D_lower']<2.50
                  and disk['min_origin_support']>.25)
            S=Sample(clock,patch,c,settings,opt,old)
            for amount in (0.,.5,1.):
                W=S.parent+amount*S.inherited
                stats=S.report(W);value=S.score(stats)
                trial.append(dict(H=c.H,old_amount=amount,merit=value,gram=stats['gram'],
                    curvature=stats['max_principal_curvature'],cap_ok=bool(dtest),
                    cap_curvature=disk['principal_curvature_peak'],cap_min_support=disk['min_origin_support']))
                if dtest and np.isfinite(value) and stats['min_area']>1e-5:
                    feasible.append((value,i,c.H,amount))
    return rows, min(feasible) if feasible else None


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','axis-config','inputs','out'):ap.add_argument('--'+k,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_text());ac=json.loads(o.axis_config.read_text())
    out=o.out;out.mkdir(parents=True,exist_ok=True);tic=time.perf_counter_ns()
    doc=dict(status='entered',old_bridge_LPs=0,new_pole_solves=0,clock_refits=0,steps=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-tic
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        for name,h in cfg['inputs'].items():
            if family.design.identity(o.inputs/name)['sha256']!=h:raise ValueError('Unverified '+name)
        opt=cfg['static'];n=ac['design']['beta_controls']
        with np.load(o.inputs/'level-1-independent.npz') as src,np.load(o.inputs/'one-new-material-clock-and-all-branch-controls.npz') as prm:
            base=family.metric.FixedMeridian(src,prm,n,16)
            germ=neck.initial_polynomial(base)[3]
            ideal=neck.exact_germ(src,n)
            doc['germ']=dict(first_cubic_exact=str(germ),sign=int(np.sign(float(germ))),
                ideal_uniform_knot_cubic=str(ideal),actual_minus_ideal=str(germ-ideal),
                first_beta_coefficient=float(src['controls'][1]),archived_zeta=float(src['zeta']))
            save()
        if not germ:raise ValueError('Vanishing cubic: first nonzero order requires a separate exact read')
        a=opt['replacement_halfwidth'] if germ>0 else 0.
        clock=neck.ProtectedMeridian(base,a);wa=neck.Plateau();patch=neck.RigidArc(clock,wa)
        qx=np.unique(np.r_[clock.edges,np.linspace(0.,1.,1601),patch.stop*np.linspace(0,1,21)])
        v,vx,p,d,s=clock(qx);K=vx/(p*p*d)
        pc=base(qx)[2];dv=abs(np.diff(p));tv=np.r_[0.,np.cumsum(dv)]
        doc['material']=dict(length=clock.L,R=clock.R,unchanged_after_s=2*a,max_profile_change=float(np.max(abs(p-pc))),
              start='original_negative_germ' if not a else 'new_scaled_quartic_germ',
              K_range=[float(K.min()),float(K.max())],positiveK_mean_read=float(np.max(np.where(K>0,p*K-opt['B']*(1+opt['B']*tv),0))),
              scope='Sampled necessary positive-K mean comparison. Finite partition variation is a lower estimate, so it alone cannot exclude the target.')
        doc['rigid_patch']=patch.info
        np.savez_compressed(out/'fixed-material-and-rigid-patch.npz',x=qx,s=s,p=p,v=v,vx=vx,d=d,old_p=pc,
                            a=a,patch_stop=patch.stop,patch_stop_s=patch.L,degree20_fixed=True)
        save()
        if np.max(abs(K))>=opt['B']**2:
            doc['status']='sampled_target_Gauss_exceeds_design_curvature';save();return
        caps=[restore(o.inputs/f'degree-20-phase-{i}-clamped-physical-disk.npz',i/4) for i in range(5)]
        controls=[]
        for i in range(3):
            with np.load(o.inputs/f'phase-{i}-final-direct-physical-controls.npz') as f:controls.append(f['y'][2:].copy())
        controls=np.array(controls)
        sel,best=selection(clock,patch,wa,caps,controls,opt);doc['selection']=sel;save()
        if best is None:
            doc['status']='none_selected_by_finite_placement_and_cap_screen';save();return
        _,i,H,amount=best;q=i/4
        doc['selected']=dict(i=i,phase=q,H=H,old_homogeneous_fraction=amount);save()
        old=(prev.phase_weights(q)@controls).reshape(3,7,6)
        cm=SimpleNamespace(wa=wa,cap=caps[i],H=H,stem=0.,s0=0.,L=clock.L)
        meshes=opt['work']+opt['independent']
        grids=[Sample(clock,patch,cm,m,opt,old) for m in meshes]
        c=np.zeros((3,opt['radial'],opt['angular']+len(opt['bumps'])))
        def summary(S):return S.report(S.state(c,amount))
        def persist(name):
            target=out/name
            np.savez_compressed(target,correction=c,old_homogeneous=amount*old,
                 phase=q,H=H,a=a,patch_stop=patch.stop,waist_quadrature=48,length=cm.L,
                 radial=opt['radial'],angular=opt['angular'],bumps=opt['bumps'],
                 cap_operation='Cartesian reflection-group projection of every radial Bernstein/Fourier coefficient',cap_input_sha256=cfg['inputs'][f'degree-20-phase-{i}-clamped-physical-disk.npz'])
            return family.design.identity(target)
        doc['initial_all_meshes']=[summary(g) for g in grids];doc['definition']=persist('initial-static-sphere.npz');save()
        for j in range(opt['iterations']):
            gw=grids[j%2]
            delta,info=forms.linear_step(gw.basis,gw.state(c,amount),gw.p,gw.v,gw.vx,gw.d,opt,j)
            trials=[]
            for alpha in opt['fractions']:
                score=[];measures=[]
                for g in grids[:2]:
                    m=g.report(g.state(c+alpha*delta,amount))
                    score.append(g.score(m));measures.append([m['gram'],m['max_principal_curvature'],m['min_area'],m['min_support']])
                trials.append(dict(alpha=alpha,value=max(score),work=measures))
            pick=min(trials,key=lambda r:r['value']);c+=pick['alpha']*delta
            row=dict(index=j,chosen_alpha=pick['alpha'],model=info,trials=trials,definition=persist(f'static-step-{j}.npz'))
            doc['steps'].append(row);save()
        doc['final_all_meshes']=[summary(g) for g in grids]
        doc['disk']=prev.disk_data(cm.cap,H,opt);doc['parent_disk_at_selected_height']=parent_disk_read(cm.cap.parent,H,opt);doc['waist']=prev.waist_data(wa,0.)
        doc['pairs']=signed_chords(cm,grids[-1],grids[-1].state(c,amount))
        doc['definition']=persist('selected-static-sphere.npz')
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
