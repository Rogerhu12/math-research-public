"""Restore the four accepted updates, then develop the three actual Cartesian maps."""
import argparse
import json
from pathlib import Path
import time
import traceback
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import BPoly

import r938_fit_distinct_positive_normal_branches_and_one_released_material_clock_for_three_free_caps as joint

design, old, free, polar = joint.design, joint.old, joint.free, joint.polar
PI = np.pi


def restore_clock(rad, c, z, frozen_x, frozen_p, frozen_d):
    """Evaluate exactly the previous formulas with the archived scalar root."""
    v = rad.C.vjet(frozen_x)[0]
    pr = rad.anti(v*frozen_d)
    ss = rad.anti(frozen_p*frozen_d)
    def clock(x):
        x = np.asarray(x)
        slope, vx, _ = rad.C.vjet(x)
        d = rad.C.L/rad.C.value(x)[3]*np.exp(rad.basis(x,rad.nfree,rad.turns)@c + z*slope*(4*x*(1-x))**2)
        return slope, vx, rad.R*np.exp(-pr(x)), d, ss(x)
    def check(x):
        v, _, p, d, s = clock(x)
        a, sx = pr.derivative(x), ss.derivative(x)
        def peak(y):
            i=int(np.argmax(abs(y)))
            return dict(signed_value=float(y[i]), x=float(x[i]), s=float(s[i]))
        return dict(log_p_x_plus_vd=peak(v*d-a), s_x_minus_pd=peak(sx-p*d),
                    normalized_p_s_plus_v=peak(v-p*a/sx) if np.all(sx>0) else None,
                    relative_clock_speed=peak(sx/(p*d)-1), minimum_s_x=float(sx.min()))
    clock.derivative_check = check
    return clock


def restored_disk_geometry(cap,r,u):
    """Measure the restored position; the original evolving RK frame was not archived."""
    X,Dr,U,Drr,Dru,Duu=cap.six(r,u)
    W=np.array((X,Dr/cap.S,U,Drr/cap.S**2,Dru/cap.S,Duu))
    p=cap.S*np.sin(r)
    gram,area,curvature,N=free.read_geometry(W,p)
    II11=-polar.dot(W[3],N)
    II12=-polar.dot(W[4],N)/p[:,None]
    II22=-polar.dot(W[5],N)/p[:,None]**2
    K=(II11*II22-II12**2)/np.maximum(area**2,1e-100)
    return dict(relative_Gram=float(gram.max()),normalized_area_min=float(area.min()),
                principal_curvature_peak=float(curvature.max()),original_RK_frame_defect=None,
                position_radius=float(np.linalg.norm(X,axis=-1).max()),
                position_gauss_error=float(abs(K-1/cap.S**2).max()))


def position(G,z,clock,H,edges,opt,root,tag,rec,save):
    # The integration rule resolves true turning points. The spatial function
    # itself is a local C² Hermite interpolation in physical meridian length.
    nr,nu=opt['position_rings'],opt['position_angles']
    x=np.linspace(0,1,nr)
    cuts=np.unique(np.r_[x,edges])
    q,w=free.gp(cuts,opt['position_order']);a=free.ang_grid(G.wa,opt['world_alpha'])
    fields=[];step=np.diff(cuts)
    # Use blocks so the sharp waist can be integrated at its original labels.
    for k in np.array_split(np.arange(len(q)),max(1,(len(q)+99)//100)):
        F=G.grid(q[k],a,w[k]);fields.append(F.scan(z,clock,H)['Xx'])
    F=G.grid(x,a,old.angle_weight(x));RR=F.scan(z,clock,H)
    inc=np.einsum('ij,ijak->iak',w.reshape(len(step),-1),
                         np.concatenate(fields).reshape(len(step),-1,len(a),3))
    Q=F.origin+np.concatenate((np.zeros((1,len(a),3)),np.cumsum(inc,axis=0)))
    Q=Q[np.searchsorted(cuts,x)]
    U=a[None,:]+RR['A'];ua=np.linspace(0,PI/2,nu//4+1)
    rows=[free.equal_angle(points,lab,ua) for points,lab in zip(Q,U,strict=True)]
    co=np.fft.rfft(np.array(rows),axis=1)/nu
    s=RR['s'];nominal_length=float(s[-1]);naive=s/nominal_length
    rec['original_time_gate']=dict(raw_s0=float(s[0]),raw_t0=float(naive[0]),length=nominal_length,
        min_spacing=float(np.diff(naive).min()),exact_zero_comparison=bool(naive[0]==0.0),
        first_min_spacing_index=int(np.argmin(np.diff(naive))))
    qp=root/(tag+'-raw-integrated-world-rings.npz')
    np.savez_compressed(qp,alpha=a,original_x=x,raw_world_position=Q,material_labels=U,
                        physical_s=s,original_uniform_coefficients=co)
    rec['raw_integration']=design.identity(qp);save()
    if np.any(~np.isfinite(s)) or np.any(np.diff(s)<=0):
        raise ValueError('The frozen physical clock failed strict order on the actual position knots')
    length=float(s[-1]-s[0]);t=(s-s[0])/length
    if len(t)>2 and min(np.diff(t))<1.e-11:
        raise ValueError('Unresolved spacing in the physical Cartesian coordinates; raw maps were saved')
    h=np.diff(t);dif=np.diff(co,axis=0)/h[:,None,None]
    first=np.empty_like(co);second=np.empty_like(co)
    first[1:-1]=(dif[:-1]*h[1:,None,None]+dif[1:]*h[:-1,None,None])/(h[1:]+h[:-1])[:,None,None]
    second[1:-1]=2*np.diff(dif,axis=0)/(h[1:]+h[:-1])[:,None,None]
    second[0]=second[1];second[-1]=second[-2]
    first[0]=dif[0]-h[0]*second[0]/2;first[-1]=dif[-1]+h[-1]*second[-1]/2
    raw=BPoly.from_derivatives(t,list(np.stack((co,first,second),axis=1)))
    cm=free.Closed(raw,G.wa,G.cap,H,G.C.clock.stem,length,.25)
    fpath=root/(tag+'-closed-Cartesian-position.npz')
    np.savez_compressed(fpath,normalized_meridian_breaks=t,world_bernstein=raw.c,length=length,
        origin_physical_s=float(s[0]),pole=H,waist_phase=G.wa.phase,width=.25,material_x=x,angular_controls=z,
        **G.cap.snapshot())
    u=(np.arange(nu)+.371)*2*PI/nu
    allx=np.unique(np.r_[0,1,(x[:-1]+x[1:])/2,x[:-1]+.243*np.diff(x),x[:-1]+.787*np.diff(x)])
    raw_peak=0.;corr1=0.;corr2=0.;jet_at_peak=None
    maxg=0.;minarea=np.inf;kap=0.;minsupport=np.inf;cloud=[];normals=[]
    worst=[None,None]
    for part in np.array_split(allx,max(1,(len(allx)+7)//8)):
        v,vx,p,d,ss=clock(part);jets=cm.values((ss-s[0])/length,u)
        err,area,curv,N=free.read_geometry(jets,p)
        norm_t=(ss-s[0])/length
        base=np.array([old.trig_at(raw(norm_t,nu=i),u,j)/length**i for i,j in free.TERMS])
        rawerr=free.read_geometry(base,p)[0]
        raw_peak=max(raw_peak,float(rawerr.max()))
        corr1=max(corr1,float(np.linalg.norm(jets[1]-base[1],axis=-1).max()))
        corr2=max(corr2,float((np.linalg.norm(jets[2]-base[2],axis=-1)/p[:,None]).max()))
        if err.max()>maxg:
            ri,ai=np.unravel_index(np.argmax(err),err.shape)
            tangent=np.stack((jets[1,ri,ai],jets[2,ri,ai]/p[ri]))
            rt=np.stack((base[1,ri,ai],base[2,ri,ai]/p[ri]))
            jet_at_peak=dict(x=float(part[ri]),s=float(ss[ri]),u=float(u[ai]),
                raw_Gram=(rt@rt.T).tolist(),closed_Gram=(tangent@tangent.T).tolist(),
                raw_to_closed_derivatives=(tangent-rt).tolist())
        for j,hv in enumerate([err,curv]):
            ir,ia=np.unravel_index(hv.argmax(),hv.shape)
            if hv[ir,ia]>[maxg,kap][j]:
                worst[j]=[float(part[ir]),float(ss[ir]),float(u[ia])]
        maxg=max(maxg,float(err.max()));kap=max(kap,float(curv.max()))
        minarea=min(minarea,float(area.min()));minsupport=min(minsupport,float(polar.dot(jets[0],N).min()))
        i=len(part)//2;cloud.append(jets[0,i,::max(1,nu//24)]);normals.append(N[i,::max(1,nu//24)])
    seamvals=cm.values(np.array([0.,1.]),u)
    target=[old.endpoint_tables(G.wa,G.cap,'left',u,H,cm.stem),G.cap.jets(u,H)]
    seam=[[float(abs(seamvals[k,i]-target[i][h,j]).max()) for k,(h,j) in enumerate(free.TERMS)] for i in range(2)]
    u=np.arange(32)*2*PI/32;cap=G.cap
    W=cap.six(np.linspace(.001,cap.r,14),u);X=W[0].copy();X[...,2]+=H
    N=np.cross(W[1],W[2]);N/=np.linalg.norm(N,axis=-1)[...,None]
    cloud.extend((X.reshape(-1,3),np.array([[0.,0.,H]])));normals.extend((N.reshape(-1,3),np.array([[0.,0.,1.]])))
    ar,xy,k=G.wa.material(u)
    for hh in (0.,cm.stem):
        cloud.append(np.column_stack((xy,0*u+hh)));normals.append(np.column_stack((np.cos(ar),np.sin(ar),0*u)))
    X=np.concatenate(cloud);N=np.concatenate(normals)
    X=np.concatenate((X,X*[1,1,-1]));N=np.concatenate((N,N*[1,1,-1]))
    largest=0.;slack=1.;ignored=0
    for i in range(0,len(X),32):
        dx=X[None,:,:]-X[i:i+32,None,:];sq=polar.dot(dx,dx);largest=max(largest,float(sq.max()))
        ignored+=int(np.sum(sq<=1e-20))
        sl=np.where(sq>1e-20,1-.5*abs(polar.dot(dx,N[i:i+32,None,:]))/np.maximum(1e-100,sq),np.inf)
        slack=min(slack,float(sl.min()))
    capr=restored_disk_geometry(cap,(np.arange(31)+.35)*cap.r/31,(np.arange(79)+.32)*2*PI/79)
    return dict(position=design.identity(fpath),seam_six_jets=seam,physical_pole=H,
           raw_terminal_gap=float(np.linalg.norm(Q[-1]-F.target[0,0]-[0.,0.,H],axis=-1).max()),
           raw_bridge_metric=raw_peak,closure_derivative_s_max=corr1,
           closure_derivative_u_over_p_max=corr2,actual_derivatives_at_worst_Gram=jet_at_peak,
           closed_metric=max(maxg,capr['relative_Gram']),peak_actual_curvature=max(kap,float(max(k)),capr['principal_curvature_peak']),
           min_normalized_area=min(minarea,capr['normalized_area_min'],1.),
           min_support=min(minsupport,float(polar.dot(X,N).min())),worst_bridge_labels=worst,
           actual_chord_D_lower=largest**.5,quarter_ball_slack=slack,ignored_near_ordered_pairs=ignored,
           cap_read=capr)


def main():
    parser=argparse.ArgumentParser()
    for k in ('config','axis-config','inputs','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    o=parser.parse_args();cfg=json.loads(o.config.read_bytes());ac=json.loads(o.axis_config.read_bytes())
    opt=cfg['design'];out=o.out;out.mkdir(exist_ok=True,parents=True);tic=time.perf_counter_ns()
    parent=json.loads((o.inputs/'summary.json').read_bytes())
    doc=dict(status='entered',new_GN_steps=0,new_scalar_root_solves=0,new_disk_or_axis_solves=0,
             completed_parent_steps=parent['steps'],recovered_input=cfg['archives'][-1],result=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-tic
        p=out/'summary.part';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        for name,digest in cfg['inputs'].items():
            if design.identity(o.inputs/name)['sha256']!=digest:
                raise ValueError('Different input '+name)
        with np.load(o.inputs/'level-1-independent.npz',allow_pickle=False) as f:
            zold=f['controls'].copy();meridian=float(f['zeta']);tilts=f['tilt'].copy()
        waist=design.load_module(o.axis_config.parent.parent/ac['inlet_source'])
        inlet=design.Inlet(waist,ac['physical_phases'],ac['angular_arc_widths'])
        clk=design.Clock(inlet,ac['design'],ac['levels'][-1]['held_sites'])
        clk.last_real=zold.copy();clk.root_height=meridian;clk.root_rates=tilts
        C=old.Cardinal(clk,zold,ac['all_angles']['radial'],ac['all_angles']['quadrature'])
        D=[joint.Angular(C,joint.restore_cap(o.inputs/f'phase-{i}-one-closed-position.npz',clk.caps[i]),w,opt)
           for i,w in enumerate(inlet.waists)]
        if len(parent['steps'])!=4 or parent['status']!='partial' or len(parent['result'])!=1:
            raise ValueError('Different paid history')
        def compare(a,b):
            a=np.asarray(a);b=np.asarray(b)
            return dict(shapes=[list(a.shape),list(b.shape)],identical=bool(np.array_equal(a,b)),
                        max_error=float(abs(a-b).max()) if a.shape==b.shape and a.size else None)
        with np.load(o.inputs/'one-new-material-clock-and-all-branch-controls.npz',allow_pickle=False) as b:
            y=b['controls'].copy();cc=b['clock_vector'].copy()
            zz=y[len(cc):].reshape(3,-1);root=float(b['implicit_root'])
            edges=b['quads'].copy();turns=b['turns'].copy();rad_x=b['normalized_old_x'].copy()
            saved_p,saved_d,saved_s=[b[k].copy() for k in ('new_p','full_new_d','new_physical_s')]
            trial_edges=joint.stable_rule(C,D[0].turns,[g.eta for g in D])
            checks=dict(reselected_sections=compare(trial_edges,edges),reselected_turns=compare(D[0].turns,turns),
                        stored_controls=compare(y[:len(cc)],cc),stored_original_controls=compare(zold,b['original_controls']),
                        inherited_implicit=compare(meridian,b['old_zeta']), inherited_tilts=compare(tilts,b['old_rates']))
            doc['parent_identity_checks']=checks;save()
            if not all(checks[k]['identical'] for k in ('stored_controls','stored_original_controls','inherited_implicit','inherited_tilts')):
                raise ValueError('Saved independent controls inconsistent; individual comparisons saved')
        for k,g in enumerate(D):
            g.turns=turns.copy();g.nb=len(turns)-1;g.nr=2*g.nb;g.vals=C.vjet(turns)[0]
            g.dq=np.diff([g.data.frac(v) for v in g.vals])/np.diff(g.vals)
            g.eta=parent['initial']['fields'][k]['width']
        rad=joint.Radial(C,turns,edges,opt['clock_modes'],opt['clock_order'])
        doc['parent_identity_checks']['reselected_quadrature_nodes']=compare(rad.x,rad_x);save()
        clock=restore_clock(rad,cc,root,rad_x,saved_p,saved_d)
        _,_,p,d,s=clock(rad_x)
        replay=[float(np.max(abs(a-bb))) for a,bb in zip((p,d,s),(saved_p,saved_d,saved_s),strict=True)]
        doc['frozen_P_d_s_replay']=replay;save()
        if max(replay)>2e-11:raise ValueError('The field on the archived material nodes did not replay')
        u=np.array([0.,1.]);v,vx,pp,dd,ss=clock(u)
        doc['metric_ends']=dict(p=pp.tolist(),s=ss.tolist(),v=v.tolist(),v_s=(vx/(pp*dd)).tolist(),
                                terminal_target=[clk.rim,clk.rim/clk.cap_radius**2])
        # Independent integration of the frozen material clock, without changing its root.
        xx,wt=free.gp(edges,rad.n+5);v,_,pp,dd,ss=clock(xx)
        doc['held_piecewise_clock_derivative_errors']=clock.derivative_check(xx)
        doc['held_radial_log_moment_error']=float(wt@(v*dd)-rad.target)
        doc['held_meridian_length_difference']=float(wt@(pp*dd)-doc['metric_ends']['s'][-1])

        xx=np.linspace(0,1,opt['position_rings']);values=clock(xx)[4]
        doc['parent_cartesian_gate_inputs']=dict(s0=float(values[0]),s1=float(values[-1]),
            t0=float(values[0]/values[-1]),min_normalized_spacing=float(np.diff(values/values[-1]).min()))
        save()
        hx,ww=free.gp(edges,opt['held_order']);wx,work_w=free.gp(edges,opt['work_order'])
        with np.load(o.inputs/'phase-0-new-whole-normal-field.npz',allow_pickle=False) as b:
            exact_hx=b['x'].copy()
        doc['parent_identity_checks']['reselected_first_held_nodes']=compare(hx,exact_hx);save()
        if hx.shape!=exact_hx.shape or np.max(abs(hx-exact_hx))>5e-13:
            raise ValueError('Saved first held nodes incompatible with the stored quadrature')
        hx=exact_hx
        hr=[];hrep=[];heights=[]
        for k,g in enumerate(D):
            if k==0:
                rec=parent['result'][0].copy()
                with np.load(o.inputs/'phase-0-new-whole-normal-field.npz',allow_pickle=False) as b:
                    if not (np.array_equal(b['controls'],zz[0]) and np.array_equal(b['x'],hx)):
                        raise ValueError('Different first returned field')
                    alpha=b['alpha'].copy();H=float(b['H'])
                    f=SimpleNamespace(x=hx,a=alpha,weights=old.angle_weight(alpha))
                    r={name:b[name].copy() for name in ('M','U')}
                    if H!=rec['H']:raise ValueError('Different first physical height')
                rec['source']='recovered first held field';doc['result'].append(rec);save()
            else:
                wf=g.grid(wx,free.ang_grid(g.wa,opt['work_angles']),work_w)
                H=wf.scan(zz[k],clock)['H']
                f=g.grid(hx,free.ang_grid(g.wa,opt['held_angles']),ww)
                r=f.scan(zz[k],clock,H);rec=joint.results(f,r)
                endpoint=g.grid(np.array([0.,1.]),f.a,np.ones(2))
                A,Ax,j,P,Y,Ya=endpoint.chart(zz[k])
                ve,vx,pp,dd,_=clock(endpoint.x);pB=pp[-1];vB=ve[-1]
                rb=np.sqrt((1-Y[-1])*(1+Y[-1]));phi=vB*A[-1]-P[-1]
                cs=np.cos(phi);sn=np.sin(phi)
                bvec=-Y[-1,:,None]*endpoint.er+rb[:,None]*endpoint.ez
                ea=cs[:,None]*endpoint.et+sn[:,None]*bvec
                fa=-sn[:,None]*endpoint.et+cs[:,None]*bvec
                Nc=rb[:,None]*endpoint.er+Y[-1,:,None]*endpoint.ez
                trace=endpoint.target;ce=trace[0,1]/g.cap.P;cf=trace[1,0]
                cn=np.cross(ce,cf);cn/=np.linalg.norm(cn,axis=-1)[:,None]
                LF=rb*cs+Ya[-1]/rb*sn;MF=-rb*sn+Ya[-1]/rb*cs
                ell=LF/(pB*j[-1]);mixed=MF/(pB*j[-1]);n=(vx[-1]*j[-1]*cs/rb-Ax[-1]*MF/j[-1])/(pB*dd[-1])
                capshape=np.stack((-polar.dot(cn,trace[0,2])/g.cap.P**2,-polar.dot(cn,trace[1,1])/g.cap.P,
                                  -polar.dot(cn,trace[2,0])))
                rec['endpoint_frame_e_f_N_errors']=np.max(np.linalg.norm(np.stack((ea-ce,fa-cf,Nc-cn)),axis=-1),axis=1).tolist()
                rec['actual_disk_minus_bridge_second_form']=np.max(abs(capshape-np.stack((ell,mixed,n))),axis=1).tolist()
                rec['true_waist_j_error']=float(abs(j[0]-(1+g.wa.inverse(f.a)[1])).max())
                rec['finite_branch_source_read']=g.data.source_read
                tag=f'phase-{k}';fp=out/(tag+'-new-whole-normal-field.npz')
                np.savez_compressed(fp,**{n:r[n] for n in ('x','s','p','v','vx','d','A','Ax','j','Y','Yalpha','P','T','op','U','M','normE','gap')},
                      alpha=f.a,H=H,moments=r['moments'],controls=zz[k])
                rec['normal_field']=design.identity(fp);doc['result'].append(rec);save()
            hr.append(f);hrep.append(r);heights.append(H)
        proj,report=joint.projection(hr,hrep)
        fp=out/'three-phases-signed-clock-projection.npz';np.savez_compressed(fp,**proj)
        doc['final_clock_projection']={**report,'file':design.identity(fp)};save()
        for k,g in enumerate(D):
            rec=doc['result'][k];tag=f'phase-{k}'
            rec['closed']=position(g,zz[k],clock,heights[k],edges,opt,out,tag,rec,save);save()
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise

if __name__=='__main__':
    main()
