"""Change the entire obstructed physical annulus, retaining the paid left body and positive polar disk."""
import argparse
import json
import time
import traceback
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor,cho_solve

import r938_build_a_hard_ended_bridge_as_a_single_graph_of_the_actual_thickness_flow as graph
import r938_vary_the_spatial_bridge_by_complete_latitude_velocity_and_curvature_equations as velocity
import r938_upgrade_only_the_accepted_disk_trace_and_test_every_returned_spatial_latitude as trace
import r938_verify_a_latitude_shape_obstruction_on_positive_width_cartesian_twojet_boxes as exact

old=velocity.old;hard=velocity.hard;geom=velocity.geom


class Clock:
    """Identity on the polar disk, and precisely the accepted old gauge on the retained left side."""
    def __init__(self,cfg,L,R):
        self.old=velocity.Chart(cfg);self.L=L;self.R=R;self.k=self.old.k
    def angles(self,t,u,c):
        base=np.stack(self.old.angles(t,u,c));ident=graph.given(np.broadcast_to(u,base.shape[1:]).copy())
        ident[2]=1.
        return graph.join(base[...,None],ident[...,None],t,self.L,self.R)[...,0]


class Layout:
    def __init__(self,t,u,J,bridge,disk,seam_fraction):
        self.t=t;self.u=u;self.parent=J;self.b=bridge
        A,B=bridge.t0,bridge.t1
        self.seam=seam_fraction*(B-A)
        self.active=(t>A)&(t<B)
        self.right=t>=B
        self.low=(t>A)&(t<A+self.seam)
        self.high=(t>B-self.seam)&(t<B)
        self.disk=np.zeros_like(J)
        ids=t>B-self.seam
        if ids.any():self.disk[:,ids]=np.stack(disk.eval(t[ids],u,hard.END,1.))
    def moved(self,c):
        out=self.parent.copy()
        detail={}
        sel=self.active
        if sel.any():
            out[:,sel],detail=self.b.jets(self.t[sel],self.u,c)
        if self.low.any():
            q=self.low
            out[:,q]=graph.join(self.parent[:,q],out[:,q],self.t[q],self.b.t0,self.b.t0+self.seam)
        if self.high.any():
            q=self.high
            out[:,q]=graph.join(out[:,q],self.disk[:,q],self.t[q],self.b.t1-self.seam,self.b.t1)
        out[:,self.right]=self.disk[:,self.right]
        if sel.any():
            J=out[:,sel];X,T,U=J[:3];cr=np.cross(U,T)
            rho2=X[...,0]**2+X[...,1]**2
            phi_u=(X[...,0]*U[...,1]-X[...,1]*U[...,0])/rho2
            det=np.sum(cr*X*hard.AXIS,axis=-1)/rho2**(1+self.b.lam/2)
            detail.update(joined_min_phi_u=float(phi_u.min()),joined_min_flow_projection_jac=float(det.min()),
                          nearest_sampled_ball_margin=float(self.b.L-np.linalg.norm(X,axis=-1).max()))
        return (self.t,self.u,out),detail


def parent_groups(cfg,root):
    pin=cfg['spatial'];doc=json.loads(old.checked(root/'spatial',pin['summary']).read_bytes())
    if doc['state']!=pin['state'] or doc['final']['files']!=pin['maps']:
        raise ValueError('Different accepted physical parent')
    with np.load(old.checked(root/'spatial',pin['state']),allow_pickle=False) as z:
        clock=z['angular_coefficients'];knots=z['clock_knots']
        if not np.array_equal(knots,cfg['inherited_clock']['clock_knots']):
            raise ValueError('The actual clock knots changed')
    groups=[];pole=None
    for f in pin['maps']:
        with np.load(old.checked(root/'spatial',f),allow_pickle=False) as z:
            t=z['t'];u=z['source_u'];J=z['source_jets'];newpole=z['pole_shape']
            if np.max(abs(u-u[0]-np.arange(len(u))*2*np.pi/len(u)))>3.e-13:
                raise ValueError('Need the full uniform source angle of this layout')
            if pole is not None and not np.array_equal(pole,newpole):raise ValueError('Pole changed')
            pole=newpole;groups.append((t,u,J))
    return groups,clock,pole,doc['final']


def select_rims(groups,disk,cfg,report,save):
    R=hard.END-disk.rim-cfg['extra_true_disk']
    if not cfg['max_true_polar_radius']>=hard.END-R or cfg['extra_true_disk']>=disk.extension_linear:
        raise ValueError('Selected boundary is past the exact physical meridian range')
    nr=cfg['rim_samples'];modes=cfg['rim_modes']
    u=np.arange(nr)*2*np.pi/nr
    polar=np.stack(disk.eval(np.array([R]),u,hard.END,1.))[:,0]
    tried=[]
    for target in cfg['left_station_choices']:
        records=[]
        for j,(tt,uu,_) in enumerate(groups):
            i=np.argmin(abs(tt-target));records.append((abs(tt[i]-target),-len(uu),j,int(i)))
        _,_,j,i=min(records);t,uu,J=groups[j];L=float(t[i])
        detail=dict(target=target,source_layout=j,source_station=i,left=L,right=R)
        tried.append(detail);report['actual_rims_checked']=tried;save()
        try:
            le=graph.Rim(J[:,i],uu,cfg['origin_limit'],cfg['lambda'],R-L,nr,modes)
            ri=graph.Rim(polar,u,cfg['origin_limit'],cfg['lambda'],R-L,nr,modes)
            b=graph.Bridge(le,ri,L,R,cfg)
        except ValueError as exc:
            detail['rejected']=str(exc);save();continue
        detail.update(left_source=le.read,registered_polar=ri.read,section=b.report);save()
        return b
    raise ValueError('No pair of genuine rims met the signed graph hypotheses on this sample')


def training(acts,cfg):
    # Use real full parent layouts for the two material overlap collars as well.
    A=acts[0].b.t0;B=acts[0].b.t1
    options={}
    for idx,s in enumerate(acts):
        for j in np.flatnonzero((s.t>A)&(s.t<B)):
            ti=float(s.t[j])
            if ti not in options or len(s.u)>options[ti][0]:options[ti]=(len(s.u),idx,int(j))
    cells=np.array(sorted(options));h=acts[0].seam
    targets=np.r_[np.linspace(A,B,cfg['work_stations']),cfg['released_peaks'],
                  A+h*np.array([.25,.5,.75,1]),B-h*np.array([.25,.5,.75,1])]
    selected=np.unique([cells[np.argmin(abs(cells-v))] for v in targets if A<=v<=B])
    buckets=[[] for _ in acts]
    for v in selected:
        _,idx,j=options[v];buckets[idx].append(j)
    return buckets


def sublayouts(acts,ids,disk,options):
    result=[]
    for a,ix in zip(acts,ids,strict=True):
        if not ix:continue
        strides=[k for k in range(1,40) if len(a.u)%k==0 and len(a.u)//k>=options['working_angles']]
        d=max(strides or [1]);ix=np.array(ix,dtype=int)
        result.append(Layout(a.t[ix],a.u[::d],a.parent[:,ix,::d],a.b,disk,options['seam_fraction']))
    return result


def fit_physical_seed(work,cfg):
    # Approximate the old gross position, without copying its spatial two-jets.
    b=work[0].b;res=np.zeros(b.dim);starts=[0,b.nb*np.count_nonzero(b.freq)]
    starts.append(starts[-1]+b.nb*len(b.freq))
    logs=[]
    for which,first in enumerate(starts):
        freq=b.freq[b.freq!=0] if which==0 else b.freq;M=[];rhs=[]
        for a in work:
            x=(a.t[:,None]-b.t0)/(b.t1-b.t0)
            # Work only on new free central stations, never undo the extended disk.
            keep=(x[:,0]>.04)&(x[:,0]<.94)
            if not keep.any():continue
            t=a.t[keep];oldq=graph.invariants(a.parent[:,keep],b.L,b.lam)
            newq=b.jets(t,a.u,res,coordinates=True);xx=x[keep]
            ang=np.broadcast_to(a.u,newq[0][0].shape) if which==0 else newq[0][0]
            dif=oldq[which][0]-newq[which][0]
            if which==0:dif=graph.wrap(dif)
            env=64*(xx*(1-xx))**3;row=[]
            for i in range(b.nb):
                rb=env*np.polynomial.legendre.legval(2*xx-1,np.eye(b.nb)[i])
                for k in freq:row.append(rb*(np.sin(k*ang) if which==0 else np.cos(k*ang)))
            mat=np.stack(row,axis=-1).reshape(-1,len(row));w=np.broadcast_to(1.-.65*xx,ang.shape).ravel()
            M.append(w[:,None]*mat);rhs.append(w*dif.ravel())
        A=np.vstack(M);y=np.concatenate(rhs);n=A.shape[1]
        grad=A.T@y;H=A.T@A+cfg['seed_ridge']*len(y)*np.eye(n)
        sol=np.linalg.solve(H,grad);lim=cfg['seed_limits'][which]
        sol*=min(1.,lim/(abs(sol).max()+1e-15));res[first:first+n]=sol
        logs.append(dict(rows=len(y),columns=n,before=float(np.linalg.norm(y)),
                         after=float(np.linalg.norm(A@sol-y)),max_coefficient=float(abs(sol).max())))
    return res,logs


def raw_features(work,c,clock,cc,cfg):
    rows=[]
    for a in work:
        (t,u,J),detail=a.moved(c)
        M=geom.material_jets(J,clock.angles(t,u,cc))
        q=geom.geometry(J);p=q['h'].mean(1);g=hard.tensors(M,p,False)
        e,f,gg=g['e'],g['f'],g['g'];E=e.mean(1,keepdims=True);G=gg.mean(1,keepdims=True)
        S=q['S'];b=q['b'];m=S.mean(1,keepdims=True);su=np.sqrt(m)
        curve=np.linalg.norm(q['C'],axis=-1)
        vals=[1.15*(e/E-1.),1.15*(gg/G-1.),2.6*f/np.sqrt(E*G),
              .38*(S/m-1.),.18*(b-b.mean(1,keepdims=True))*p[:,None]/su,
              3.2*np.maximum(0.,hard.R*g['k']-.985),
              1.8*np.maximum(0.,.04-g['flow'])/.19]
        # Penalize both signed projections when azimuth is used as the physical chart.
        X,T,U=J[:3];nr=X[...,0]**2+X[...,1]**2
        aa=(X[...,0]*U[...,1]-X[...,1]*U[...,0])/nr
        det=np.sum(np.cross(U,T)*X*hard.AXIS,axis=-1)/nr**(1+cfg['lambda']/2)
        vals.extend((.4*np.maximum(0.,.12-aa),.4*np.maximum(0.,.06-det)))
        wt=1/np.sqrt(len(u)*sum(len(x.t) for x in work))
        rows.extend((wt*v).ravel() for v in vals)
        rows.append(1.1*np.maximum(0.,hard.R**2*(np.max(curve,axis=1)**2-np.min(curve,axis=1)**2)-.93)
                       /np.sqrt(sum(len(x.t) for x in work)))
    return np.concatenate(rows)


def assess(acts,c,clock,cc,prefix,pole,out=None):
    gs=[];ds=[]
    for a in acts:
        group,details=a.moved(c);gs.append(group);ds.append(details)
    v=velocity.evaluate(gs,clock,cc,prefix,pole,save_as=out)
    den=min(d['joined_min_flow_projection_jac'] for d in ds if d)
    ang=min(d['joined_min_phi_u'] for d in ds if d)
    K=v['k'][0];phase=v['phase'][0];com=v['common'][0]
    score=max(2*com,phase,hard.R*K-1,max(0.,(.025-v['flow'][0])/.16),max(0.,.01-den),max(0.,.02-ang))
    v['whole_free_score']=float(score);v['flow_coordinates_by_layout']=ds
    return v


def direct_normal_direction(M,f,mu):
    cn=np.linalg.norm(M,axis=0);nz=cn[cn>1e-14]
    if not len(nz):raise ValueError('No measured free spatial direction')
    diag=1/np.maximum(cn,np.median(nz)*.2)
    A=M*diag;H=A.T@A+mu**2*np.eye(len(diag))
    z=cho_solve(cho_factor(H,lower=True),-A.T@f)
    return diag*z,dict(rank=int(np.linalg.matrix_rank(M)),stationarity=float(np.linalg.norm(A.T@(A@z+f)+mu**2*z)),
                     linear_before=float(np.linalg.norm(f)),linear_after=float(np.linalg.norm(f+A@z)))


def save_boxes(groups,out,cfg):
    # New positions have a new fixed material chart. Reuse only the verifier, never the old answers.
    data=[]
    for i,ref in enumerate(groups):
        with np.load(old.checked(out,ref),allow_pickle=False) as q:
            tt=q['t'];indices=set(np.argmin(abs(tt-v)) for v in cfg['released_peaks'])
            for j in indices:data.append((float(tt[j]),i,q['material_theta'][j],
                        np.stack([q[k][j] for k in ('X','Xu','Xuu')])))
    checks=[]
    for ti in sorted(set(min((r[0] for r in data),key=lambda t:abs(t-v)) for v in cfg['released_peaks'])):
        same=[r for r in data if r[0]==ti];ang=np.concatenate([r[2] for r in same]);order=np.argsort(ang%(2*np.pi))
        keep=np.r_[True,np.diff((ang%(2*np.pi))[order])>1e-12]
        J=np.concatenate([r[3] for r in same],axis=1)[:,order[keep]]
        if len(J[0])<24:continue
        n=len(J[0]);s=exact.verify(*J,Fraction(7,25),cfg['large_box'],cfg['separations']+[n//8,n//4,n//2],24,28)
        path=out/('new-box-'+str(len(checks))+'.json')
        path.write_text(json.dumps(s,separators=(',',':'))+'\n')
        checks.append(dict(t=ti,count=n,status=s['status'],unresolved=s.get('unresolved'),file=old.metadata(path)))
    return checks


def run(cfg,root,out,doc,save):
    groups,cc,pole,orig=parent_groups(cfg,root)
    disk_receipt=json.loads(old.checked(root/'disk',cfg['disk']['summary']).read_bytes())
    prf=disk_receipt['refinements'][1]
    if prf['state']!=cfg['disk']['field'] or not any(item['extent']>=cfg['extra_true_disk'] and
                 item['proves_entire_hard_disk_unclipped'] for item in prf['hard_extent_rational_bounds']):
        raise ValueError('No hard-extent origin bound on the same emitted disk')
    disk=trace.restore_disk(old.checked(root/'disk',cfg['disk']['field']))
    if not np.array_equal(pole,disk.polar_curvatures):
        raise ValueError('Protected Cartesian pole differs from the registered fine disk')
    if disk.L!=float(Fraction(cfg['D_upper_exact'])/2) or disk.L!=cfg['origin_limit']:
        raise ValueError('Actual finite disk and inherited physical ball do not match')
    b=select_rims(groups,disk,cfg,doc,save)
    pr=cfg['prefix'];oc=velocity.Chart(cfg['inherited_clock'])
    original=velocity.evaluate(groups,oc,cc,pr,pole)
    for key in ('common','phase','k','D_sample_lower'):
        if abs(original[key][0]-orig[key][0])>2e-7:raise ValueError('Paid full parent mismatch '+key)
    doc['unmodified_parent']=velocity.compact(original)
    clock=Clock(cfg['inherited_clock'],b.t0,b.t1)
    acts=[Layout(t,u,J,b,disk,cfg['seam_fraction']) for t,u,J in groups]
    ids=training(acts,cfg);work=sublayouts(acts,ids,disk,cfg)
    base=np.zeros(b.dim);res,logs=fit_physical_seed(work,cfg)
    doc['physical_seed_projection']=logs;doc['work_shape']=[[len(a.t),len(a.u)] for a in work]
    doc['hard_disk']=dict(meridian_from_pole=hard.END-b.t1,old_rim=disk.rim,extra=cfg['extra_true_disk'],
                 expansion_linear_until=disk.extension_linear,clip_start=disk.clip_start,true_disk_origin_radius_upper=1.497)
    doc['seeds']=[];best=None
    for fraction in [0.,.5,1.]:
        c=fraction*res
        try:v=assess(acts,c,clock,cc,pr,pole)
        except (ValueError,FloatingPointError) as ex:
            doc['seeds'].append(dict(fraction=fraction,error=str(ex)));save();continue
        doc['seeds'].append(dict(fraction=fraction,metrics=velocity.compact(v)));save()
        if best is None or v['whole_free_score']<best[0]:best=(v['whole_free_score'],c,v)
    if best is None:raise ValueError('No regular seed on the five real whole-body layouts')
    _,c,read=best;doc['selected_seed']=old.record(out/'seed-control.npz',coefficients=c)
    save()
    for stage,mu in enumerate(cfg['damping']):
        f=raw_features(work,c,clock,cc,cfg)
        dw=np.r_[np.full(b.nb*np.count_nonzero(b.freq),.015),np.full(b.nb*len(b.freq),.035),
                 np.full(b.nb*len(b.freq),.22)]
        columns=[];h=cfg['jac_step']
        for i in range(len(c)):
            d=np.zeros_like(c);d[i]=h*dw[i]
            columns.append((raw_features(work,c+d,clock,cc,cfg)-raw_features(work,c-d,clock,cc,cfg))/(2*h))
        M=np.stack(columns,axis=1);d,qr=direct_normal_direction(M,f,mu)
        d*=min(1.,cfg['step_limit']/max(1e-20,abs(d).max()));d*=dw
        plan=old.record(out/f'graph-stage-{stage}.npz',anchor=c,direction=d,columns_norm=np.linalg.norm(M,axis=0),
                        work_residual=f,material_clock=cc)
        rec=dict(stage=stage,system=list(M.shape),quadratic=qr,plan=plan,trials=[],accept=None)
        doc['stages'].append(rec);save()
        if stage==0:
            vec=np.cos(np.arange(len(c))+.3);vec/=np.linalg.norm(vec)
            k=cfg['jac_step']*.4;obs=(raw_features(work,c+k*dw*vec,clock,cc,cfg)-raw_features(work,c-k*dw*vec,clock,cc,cfg))/(2*k)
            rec['independent_Jacobian_relative_l2']=float(np.linalg.norm(obs-M@vec)/max(1e-16,np.linalg.norm(M@vec)))
        choices=[]
        for j,frac in enumerate(cfg['fractions']):
            cand=c+frac*d
            try:v=assess(acts,cand,clock,cc,pr,pole)
            except (ValueError,FloatingPointError) as ex:
                rec['trials'].append(dict(fraction=frac,error=str(ex)));save();continue
            gate=v['whole_free_score']<read['whole_free_score']-1e-6
            r=old.record(out/f'graph-trial-{stage}-{j}.npz',coefficients=cand)
            rec['trials'].append(dict(fraction=frac,metrics=velocity.compact(v),gate=bool(gate),state=r))
            if gate:choices.append((v['whole_free_score'],j,cand,v))
            save()
        if not choices:break
        _,rec['accept'],c,read=min(choices,key=lambda v:v[0]);doc['accepted_steps']+=1;save()
    doc['state']=old.record(out/'frozen-flow-graph-bridge.npz',coefficients=c,material_clock=cc,left_t=b.t0,right_t=b.t1,
           sample_width=b.width,logroom_width=b.field_width,left_source=doc['actual_rims_checked'][-1]['source_layout'],
           left_station=doc['actual_rims_checked'][-1]['source_station'],
           L=b.L,lam=b.lam,frequencies=b.freq,radial_mode_count=b.nb,
           left_phi=b.l.angular.c,right_phi=b.r.angular.c,left_eta=b.l.eta.c,right_eta=b.r.eta.c,
           left_logroom=b.l.field.c,right_logroom=b.r.field.c)
    doc['final']=assess(acts,c,clock,cc,pr,pole,out);save()
    doc['new_fixed_angle_neighborhoods']=save_boxes(doc['final']['files'],out,cfg)
    doc['scope']=('One finite C2 world map joins the unaffected left spatial parent to an entire authentic finite '
        'refined positive disk through a new flow-coordinate chart. The two short overlap fields use the true donor/parent '
        'position at each original label, independently of endpoint Fourier registration errors. The central map is strictly '
        'inside the common origin ball by definition; convex blends and the preexisting global parent/disk bounds give the '
        'whole D upper. Positivity of the central chart and geometric/metric checks of all pieces are sampled here. The '
        'terminal pole and the two halves are included by the inherited pose and reflection. Polar analytic geometry, '
        'the exact weak/strong equations for a whole isometric map, and the physical prefix tube have separate proofs.')


def main():
    p=argparse.ArgumentParser()
    for name in ('config','input','out'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());a.out.mkdir(exist_ok=True,parents=True);tic=time.perf_counter_ns()
    doc=dict(status='entered',old_fits=0,old_PDE=0,old_disk_ODE=0,stages=[],accepted_steps=0)
    def save():
        doc['contained_ns']=time.perf_counter_ns()-tic;tmp=a.out/'summary.tmp'
        tmp.write_text(json.dumps(doc,default=old.serial,allow_nan=False)+'\n');tmp.replace(a.out/'summary.json')
    save()
    try:run(cfg,a.input,a.out,doc,save);doc['status']='complete';save()
    except Exception as ex:
        doc.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
