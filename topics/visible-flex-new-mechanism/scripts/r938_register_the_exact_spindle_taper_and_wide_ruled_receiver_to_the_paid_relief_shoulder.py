"""Register the whole tapered spindle and its wide rim to the paid full negative-shoulder object."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np

import r938_fit_the_single_closed_spindle_bridge_with_whole_ring_tangent_norms_and_ordered_normal_balls as prev
import r938_continue_the_localized_spindle_bridge_in_true_fractional_latitude_arclength as registered
import r938_restore_the_wide_spindle_in_all_material_labels_by_inverting_its_true_ruled_annulus as wide

geom=prev.seed.geom
fit=prev.fit
orders=geom.orders

def six(Y):return np.stack([Y[i,j] for i,j in orders])


def read_taper_and_rule(c,R,u,radii):
    g=geom.polar.rim_angular(c.cap,u);g[0,0,:,2]+=c.H
    cap=c.cap
    original=prev.disk_field(cap,u,c.H,21)
    taper=[];peak=0.;transition=[]
    for t in (0.,.125,.25,.5,.75,.875,1.):
        W,defect=wide.taper_six(c,R,t,u);W[[1,4]]*=-1
        taper.append(W);peak=max(peak,defect)
        p=c.p0+c.delta*np.interp(t,c.times,c.clocks[:,0])
        transition.append(dict(tau=t,p=float(p),**geom.measures(W[:,None],.25,np.array([p]))))
    first,_=R.jet(0.,u,arrival=True)
    seams=[np.max(np.linalg.norm(taper[0]-six(g),axis=-1),axis=-1).tolist(),
           np.max(np.linalg.norm(taper[-1]-six(first),axis=-1),axis=-1).tolist()]
    ru=[];rows=[]
    for p in radii:
        Y,inv=R.jet((p-c.P)/c.v,u,arrival=True);W=six(Y)
        meta=geom.measures(W[:,None],.25,np.array([p]));rows.append(dict(p=float(p),inverse=inv,**meta))
        ru.append(W)
    cap_total=np.concatenate((original,np.stack(taper,axis=1),np.stack(ru,axis=1)),axis=1)
    X,T,U=cap_total[:3];D=np.cross(U,T);N=D/np.linalg.norm(D,axis=-1,keepdims=True)
    offsets=(X[...,2]-.25*abs(N[...,2])).min()
    return cap_total,dict(copied_inner_and_outer_six=seams,unadjusted_acceleration_mismatch_including_angular_derivatives=peak,
        taper_stations=transition,ruled_stations=rows,
        min_offset_height_in_upper_wide_cap=float(offsets),max_norm=float(np.linalg.norm(X,axis=-1).max()),
        regular_samples=int(X.shape[0]*X.shape[1]))


class Middle(prev.seed.Donor):
    def __init__(self,wa,cf,c,R,p,L):
        super().__init__(wa,cf,c.cap,c.H,L)
        self.c=c;self.rule=R;self.p=p;self.span=(p-c.P)/c.v

    def traces(self,u):
        read=geom.AngleRead(self.wa,u,self.n)
        left=read.all(self.cf);right,_=self.rule.jet(self.span,u,arrival=True)
        return read,left,right


def space(middle,low,cap_parts,options,basis,spec,kind,linear):
    t,u=prev.gridspec(spec);W,Z=middle.read(t,u,kind)
    S=fit.Space(t,u,np.full(len(u),1/len(u)),middle.L,W,Z,low,cap_parts,basis,linear)
    S.base_pole=middle.H
    S.donor_k=max(geom.measures(y,.25)['curvature_peak'] for y in S.pieces)
    S.donor_k=max(S.donor_k,1/(middle.cap.h*middle.cap.S),middle.cap.h/middle.cap.S)
    return S


def upward_mirror_capacity(left,right,H):
    out=[];ids=(0,left.shape[-2]//4)
    for j,axis in zip(ids,(0,1),strict=True):
        a=left[0,0,j];b=right[0,0,j];lt=left[1,0,j];rt=right[1,0,j]
        w0=lt[axis]/np.linalg.norm(lt);w1=rt[axis]/np.linalg.norm(rt)
        dz=float(b[2]-a[2]);dr=float(b[axis]-a[axis]);rows=[]
        for bound in (4.,5/H):
            hi=(bound*dz+w0+w1)/2;lo=(w0+w1-bound*dz)/2
            root=lambda w: np.sqrt(max(0.,1-w*w))
            valid=dz>0 and lt[2]>0 and rt[2]>0 and abs(w1-w0)<=bound*dz
            upper=(root(w0)+root(w1)-2*root(hi))/bound if valid and hi<1 else None
            lower=(2*root(lo)-root(w0)-root(w1))/bound if valid and lo> -1 else None
            rows.append(dict(B=bound,slope_transfer_possible=bool(valid),lower=lower,upper=upper,
                travel_possible_for_upward_plane_curve=bool(valid and (lower is None or dr>=lower) and (upper is None or dr<=upper))))
        out.append(dict(axis=axis,delta_height=dz,radial_displacement=dr,initial_radial_speed=w0,
                        final_radial_speed=w1,bounds=rows))
    return out


def coverage(c,rule,p,n,radial=14):
    u=2*np.pi*np.arange(n)/n
    return read_taper_and_rule(c,rule,u,np.linspace(c.P,p,radial))


def main():
    parser=argparse.ArgumentParser()
    for k in ('config','parent','out'):parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns();doc=dict(status='entered',new_tapers=[],trial_seeds=[],new_proposals=[],
            old_shoulder_solves=0,old_positive_disk_solves=0,old_bridge_steps_repeated=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        a=cfg['files'][0];f=args.parent/a['name']
        with f.open('rb') as h:assert f.stat().st_size==a['bytes'] and hashlib.file_digest(h,'sha256').hexdigest()==a['sha256']
        with np.load(f,allow_pickle=False) as data:
            cf=data['shoulder_primary_coefficients'][-1].copy();field=data['six_at_labels'].transpose(1,0,2,3).copy()
            u=data['material_labels'].copy();tend=float(data['s'][-1])
        if cf.shape!=(3,16385,3) or field.shape[:3]!=(6,181,512) or tend!=.24:
            raise ValueError('Expected the full 32768-angle 181-station registered shoulder')
        wa=prev.relief.Waist(cfg['design'],160);read=geom.AngleRead(wa,u,32768);left=read.all(cf)
        diff=np.linalg.norm(six(left)-field[:,-1],axis=-1).max(axis=-1)
        if max(diff)>2.e-9:raise ArithmeticError('The large-rim bridge did not reuse the previously paid shoulder')
        doc['restored_left']=dict(s=tend,nine_shape=list(left.shape),replay_six=diff.tolist());save()
        prevY=None;op=cfg['options'];D=cfg['wide'];H=D['height'];pwide=D['circumference_coefficient'];radius_labels=D['probe_radii']
        for n,steps,stations in D['levels']:
            c=wide.tap.Taper(n,steps,stations,H,D['delta']);R=wide.Ruled(c)
            def reg(p):return R.jet((p-c.P)/c.v,u,arrival=True)[0]
            Y=reg(pwide)
            Yall=np.stack([reg(p) for p in radius_labels]);err=None if prevY is None else np.max(np.linalg.norm(Yall-prevY,axis=-1),axis=-1).tolist()
            physical,rep=coverage(c,R,pwide,n,radial=19)
            independent=c.cap.evaluate(c.cap.r,c.u)
            XX,TT,NN,AA,BB=wide.tap.original(c.cap,c.u,c.H,1)
            N0=independent['N'];ell=independent['ell']
            m=-np.sum(independent['Xru']*N0,axis=-1)/(c.cap.S*c.cap.P)
            original_error=[np.max(abs(XX[0]-independent['X']-np.array([0.,0.,H]))),np.max(abs(TT[0]-independent['Xr']/c.cap.S)),
                       np.max(abs(NN[0]-N0)),np.max(abs(1/AA[0]-ell)),np.max(abs(BB[0]-m/ell))]
            k=c.k;db=lambda v:np.fft.irfft(np.fft.rfft(v)*(1j*k),n=n)
            now=c.B0+c.delta*c.state[1]
            store=prev.archive(out/f'wide-physical-spindle-{n}.npz',material_u=u,all_nine_at_selected_radii=Yall,
                selected_p=radius_labels,full_shoulder_nine=left,wide_arrival_nine=Y,height=H,delta=c.delta,
                P_terminal=c.P,v_terminal=c.v,angular_nodes=c.u,taper_tau=c.times,
                scaled_position_coeffs_tau_twojets=c.jets,scaled_p_and_v_at_tau=c.clocks,
                final_scaled_evolution=c.state,physical_covered_cap_six=physical,
                cap_coverage_angular_labels=2*np.pi*np.arange(n)/n)
            doc['new_tapers'].append(dict(n=n,steps=steps,radial_intervals=stations,inner_analytic_donor_crosscheck=list(map(float,original_error)),
                P_terminal=c.P,v_terminal=c.v,beta_sup=float(max(abs(now))),beta_u_sup=float(max(abs(c.Bu+c.delta*db(c.state[1])))),
                change_in_beta_sup=float(c.delta*max(abs(c.state[1]))),physical=rep,rim_refinement=err,archive=store))
            save();prevY=Yall
        # One registered world pose and one finite approximation of the previously proved large receiver.
        Xl=left[0,0];Xr=Y[0,0];gap=np.linalg.norm(Xr-Xl,axis=1)
        doc['mirror_capacity_at_all_used_radii']=[dict(p=pr,rows=upward_mirror_capacity(left,y,H)) for pr,y in zip(radius_labels,Yall,strict=True)]
        doc['two_wide_ends']=dict(full_rim=store,known_cap_and_shoulder_six_object='spatial derivatives through radial and angular order two',
            longest_same_label_chord=float(max(gap)),max_label=float(u[np.argmax(gap)]),
            two_mirror_chords=gap[[0,len(gap)//4]].tolist(),tip_difference=(Xr-Xl)[[0,len(gap)//4]].tolist(),
            right_centroid=Xr.mean(axis=0).tolist(),right_x_extents=[float(min(Xr[:,0])),float(max(Xr[:,0]))],
            right_y_extents=[float(min(Xr[:,1])),float(max(Xr[:,1]))],right_z_extents=[float(min(Xr[:,2])),float(max(Xr[:,2]))])
        save()
        coarse=field[:,:,::op['shoulder_cloud_stride']];specs=cfg['selection'];b=cfg['basis']
        # Cap coverage here is held fixed as a complete spatial cloud throughout the physical search.
        part,_=coverage(c,R,pwide,op['cap_cloud_angles'],radial=16)
        def spaces_for(mid,kind,linear):
            return [space(mid,coarse,part,op,b,s,kind,linear) for s in specs]
        best=None;score=np.inf
        for kind,L in cfg['new_initial_bridges']:
            mid=Middle(wa,cf,c,R,pwide,L);raw=spaces_for(mid,kind,False);z=np.zeros(raw[0].size)
            try:rows=[prev.evaluate(S,z,op) for S in raw]
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as er:
                doc['trial_seeds'].append(dict(kind=kind,L=L,error=repr(er)));save();continue
            debts=np.max([q['debts'] for q in rows],axis=0)
            q=float(np.dot(debts,cfg['initial_weights']))
            doc['trial_seeds'].append(dict(kind=kind,L=L,score=q,physical=rows));save()
            if q<score:best=(kind,L,z);score=q
        if best is None:raise ArithmeticError('No regular finite trial of the new larger annulus')
        kind,L,x=best;mid=Middle(wa,cf,c,R,pwide,L);raw=spaces_for(mid,kind,True)
        # For this first step the material chart is the identity. It is a different middle region.
        clk=registered.charts.Clock(np.array([0.,L]),np.zeros((2,3,2),dtype=complex))
        maps=[registered.charts.RegisteredSpace(S,clk,0.) for S in raw]
        current=[registered.read_grid(S,x,op) for S in maps]
        doc['chosen']=dict(kind=kind,L=L,initial=current)
        def save_field():
            doc['frozen_bridge']=prev.archive(out/'one-wide-static-bridge.npz',controls=x,L=L,kind=kind,base_height=H,
                accepted_height=H+x[-1],wide_p=pwide,wide_rim_file=store['sha256'],shoulder_file=a['sha256'],
                configuration=args.config.read_bytes().decode())
        save_field();save()
        for obj in cfg['physical_steps']:
            log=dict(weights=obj,trials=[],accepted=0.);doc['new_proposals'].append(log)
            dx,report=registered.cones.direction(maps,x,op,obj);log['exchanges']=report;save()
            if dx is None:continue
            log['direction']=prev.archive(out/f'wide-direction-{len(doc["new_proposals"])}.npz',x=x,dx=dx);save()
            select=None;gmax=0.
            for scale in op['fractions']:
                nx=x+scale*dx
                try:
                    rows=[registered.read_grid(S,nx,op) for S in maps];gain=registered.better(current,rows)
                    log['trials'].append(dict(scale=scale,actual=rows,gain=gain))
                    if gain is not None and gain>gmax:select=nx,rows,scale;gmax=gain
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as er:log['trials'].append(dict(scale=scale,error=repr(er)))
                save()
            if select is not None:x,current,log['accepted']=select;save_field();save()
        doc['independent']=[]
        part_full,proof=coverage(c,R,pwide,op['cap_hold_angles'],radial=29)
        for j,spec in enumerate(cfg['held']):
            S=space(mid,field,part_full,op,b,spec,kind,False)
            report,output=prev.evaluate(S,x,op,fields=True)
            report['archive']=prev.archive(out/f'complete-wide-bridge-held-{j}.npz',**output,
                material_labels_are_the_fixed_original_angles=True,wide_receiver_p=pwide,controls=x)
            doc['independent'].append(report);save()
        doc['status']='complete';doc['scope']='The positive disk is kept, its finite tapered and ruled development is registered in the released original angle, and the 32768-angle finite shoulder is the actual other donor. Two spatial derivatives and their mixed rim data come from one position. Directed closeness of these finite maps to the exact Cauchy developments and all global bounds on the fitted middle still require proof. No common bridge metric was frozen as an accepted isometry.';save()
    except Exception as err:
        doc.update(status='partial',exception=repr(err),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
