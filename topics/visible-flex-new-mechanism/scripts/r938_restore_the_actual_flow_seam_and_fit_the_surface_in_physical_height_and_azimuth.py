"""Trace the paid right-rim curvature and change the whole physical log-radius graph."""
import argparse
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

import r938_construct_a_physical_log_radius_graph_over_the_true_invariant_height_interval as phys
import r938_join_the_retained_wide_body_to_the_extended_positive_disk_in_transverse_flow_coordinates as flow

g=phys.g;old=flow.old;vel=flow.velocity;geom=flow.geom;hard=flow.hard


def read_paid(cfg,root,doc):
    pin=cfg['flow'];folder=root/'flow'
    d=json.loads(old.checked(folder,pin['summary']).read_bytes())
    if d['state']!=pin['state'] or d['final']['files']!=pin['maps'] or d['accepted_steps']!=2:
        raise ValueError('The two-step physical parent was not found')
    p=old.checked(folder,pin['state'])
    with np.load(p,allow_pickle=False) as field:
        opt=cfg['old_chart'];s=object.__new__(g.Bridge)
        s.options=opt;s.L=float(field['L']);s.lam=float(field['lam'])
        s.t0=float(field['left_t']);s.t1=float(field['right_t'])
        s.width=float(field['sample_width']);s.field_width=float(field['logroom_width'])
        s.freq=field['frequencies'].copy();s.nb=int(field['radial_mode_count'])
        s.dim=s.nb*(2*len(s.freq)+np.count_nonzero(s.freq))
        c=field['coefficients'].copy();cc=field['material_clock'].copy()
        for attr,name in [('l','left'),('r','right')]:
            rim=object.__new__(g.Rim)
            for key,col in [('angular','phi'),('eta','eta'),('field','logroom')]:
                ff=object.__new__(g.Fourier);ff.c=field[name+'_'+col].copy()
                ff.k=np.arange(ff.c.shape[-1]);setattr(rim,key,ff)
            setattr(s,attr,rim)
    doc['physical_parent']=flow.velocity.compact(d['final'])
    doc['competing_7c8']=flow.velocity.compact(d['unmodified_parent'])
    return s,c,cc


def reading(J):
    N,I,II,kap=phys.tensor(J)
    return dict(signed_principal=kap.ravel().tolist(),I=I.ravel().tolist(),
                II=II.ravel().tolist(),normal=N.ravel().tolist())


def measure_join(cfg,root,acts,s,c):
    # Use the actual stored label, not the nearest working mesh or a fitted witness.
    rr=cfg['flow']['peak'];idx,ti,theta,u0=rr
    with np.load(old.checked(root/'flow',cfg['flow']['maps'][idx]),allow_pickle=False) as d:
        ri=int(np.argmin(abs(d['t']-ti)));ui=int(np.argmin(abs(g.wrap(d['source_u']-u0))))
        if max(abs(d['t'][ri]-ti),abs(g.wrap(d['source_u'][ui]-u0)))>1e-11:
            raise ValueError('Paid peak material labels changed')
        true=d['source_jets'][:,ri,ui]
    A=acts[idx];t=np.array([ti]);u=np.array([u0]);J,_=s.jets(t,u,c)
    JD=np.stack(A.disk[:,ri,ui])[:,None,None]
    if not (s.t1-A.seam<ti<s.t1):raise ValueError('Maximum is not in the recorded right blend')
    x,U,_,_=s.prepare(t,u);one=g.given(np.ones_like(x[0]));y=one-x
    ph,eta,f=s.jets(t,u,c,coordinates=True)
    rf=g.value(s.r.field,ph);P=-g.product(y,rf[1])+.5*g.product(g.product(y,y),rf[2])
    w=one-g.smooth(y/s.field_width)
    cut=np.zeros_like(f)
    for i in (1,2):cut[i]=w[i]*P[0]
    for i,j,k in [(1,1,3),(1,2,4),(2,2,5)]:
        cut[k]=w[k]*P[0]+w[i]*P[j]+w[j]*P[i]
    JJ=g.join(J,JD,t,s.t1-A.seam,s.t1)
    delta=float(np.max(abs(JJ[:,0,0]-true)))
    if delta>3e-7:raise ValueError('Source six jets at the exact paid peak failed replay')
    yy=g.given(np.array([[(ti-s.t1+A.seam)/A.seam]]));yy[1]=1/A.seam
    v=g.smooth(yy)[:,0,0]
    a=J[:,0,0];b=JD[:,0,0];cross=JJ[:,0,0]
    N,I,II,kp=phys.tensor(cross)
    G=np.array([[I[0],I[1]],[I[1],I[2]]])
    C=np.linalg.inv(np.linalg.cholesky(G))
    S=C@np.array([[II[0],II[1]],[II[1],II[2]]])@C.T
    ks,Q=np.linalg.eigh(S);k=np.argmax(abs(ks));ev=C.T@Q[:,k]
    # Freeze only the right interior switch at its actual value at this point.
    # Recompose all nonlinear terms, including products of first derivatives.
    rho_cf=g.radial_limit(eta,s.L,s.lam)-g.exp(f-cut)
    cf=phys.xyz(ph,eta,rho_cf,s.lam)[:,0,0]
    def outer_first(difference):
        return np.stack((2*v[1]*difference[1],v[1]*difference[2],0*difference[0]))
    toss=b-a
    parts=dict(graph_with_locally_frozen_right_logroom_switch=(1-v[0])*cf[3:],
         full_right_logroom_switch_derivative_effect=(1-v[0])*(a[3:]-cf[3:])-outer_first(a-cf),
         polar_disk=v[0]*b[3:],outer_blend_first_with_frozen_graph_switch=outer_first(b-cf),
         outer_blend_second_derivative=np.stack((v[3]*toss[0],0*toss[0],0*toss[0])))
    signed={}
    for key,val in parts.items():
        z=val@N
        signed[key]=float(z[0]*ev[0]**2+2*z[1]*ev[0]*ev[1]+z[2]*ev[1]**2)
    return dict(label=rr,old_sixjet_reconstruction_error=delta,source=reading(a),true_registered_disk=reading(b),
          blended=reading(cross),graph_with_locally_frozen_switch=reading(cf),old_graph_minus_disk_position=float(np.linalg.norm(toss[0])),
          old_graph_minus_disk_tangent=float(np.linalg.norm(toss[1])),
          blend_weights=[float(v[0]),float(v[1]),float(v[3])],true_G_unit_material_ray=ev.tolist(),
          additive_signed_normal_curvature_on_that_same_ray=signed,
          sum_minus_true_eigenvalue=float(sum(signed.values())-ks[k]))


def independent_mesh(surf,z,opt,full):
    key='held_physical' if full else 'train_physical';n,m=opt[key]
    xs=np.unique(np.r_[np.linspace(0.,1.,n),[.003,.013,.027,.041,.064,.938,.962,.975,.989,.997]])
    ph=np.arange(m)*2*np.pi/m
    J,diag=surf.chart_mesh(xs,ph,z)
    N,I,II,k=phys.tensor(J);X=J[0];flow_support=np.sum(N*(X-hard.R*N)*hard.AXIS,axis=-1)
    return xs,ph,k,flow_support,diag


def physical_stats(surf,z,opt):
    x,p,k,s,d=independent_mesh(surf,z,opt,True)
    ij=np.unravel_index(abs(k).argmax(),k.shape);j=np.unravel_index(s.argmin(),s.shape)
    return dict(absolute_principal_max=float(abs(k[ij])),signed_value=float(k[ij]),point_xi_phi=[x[ij[0]],p[ij[1]]],
                support_min=float(s[j]),support_site=[x[j[0]],p[j[1]]],shape=list(s.shape),**d)


def all_phase(e,f,h):
    ei=e[:,:,None];fi=f[:,:,None];hi=h[:,:,None];di=ei*hi-fi**2
    if np.min(di)<=1e-12:raise ValueError('Degenerate metric in ordered-angle pencil')
    tr=(hi*e[:,None,:]+ei*h[:,None,:]-2*fi*f[:,None,:])/di
    de=(e*h-f*f)[:,None,:]/di
    return np.max((tr+np.sqrt(np.maximum(0.,tr*tr-4*de)))/2,axis=-1)-1.


def work_vector(surf,z,work,clock,cc,opt,stage):
    _,_,ks,fl,_=independent_mesh(surf,z,opt,False)
    parts=[hard.R*ks.ravel()-1.,-hard.R*ks.ravel()-1.,-fl.ravel()/.2]
    for a in work:
        (t,u,J),_=a.moved(z)
        N,I,II,k=phys.tensor(J);X=J[0]
        sup=np.sum(hard.AXIS*N*(X-hard.R*N),axis=-1)
        parts.extend((hard.R*k.ravel()-1.,-hard.R*k.ravel()-1.,-sup.ravel()/.2))
        if stage=='metric':
            V=geom.material_jets(J,clock.angles(t,u,cc))
            R=geom.geometry(J);p=R['h'].mean(1)
            m=hard.tensors(V,p,False);e,f,h=m['e'],m['f'],m['g']
            E=e.mean(1,keepdims=True);H=h.mean(1,keepdims=True)
            aa=e/E-1.;bb=h/H-1.;ab=f/np.sqrt(E*H)
            disc=np.sqrt(np.maximum(0.,(aa-bb)**2+4*ab**2))
            parts.extend(((aa+bb+disc).ravel(),(-aa-bb+disc).ravel(),all_phase(e,f,h).ravel()))
            C=np.linalg.norm(R['C'],axis=-1)
            parts.append(hard.R**2*(C.max(1)**2-C.min(1)**2)-1.)
    ans=np.concatenate(parts)
    if not np.all(np.isfinite(ans)):raise ValueError('Nonfinite working cone')
    return ans


def full_read(surf,z,acts,clock,cc,cfg,pole,out=None):
    v=flow.assess(acts,z,clock,cc,cfg['prefix'],pole,out)
    p=physical_stats(surf,z,cfg['physical'])
    v['independent_physical_graph']=p
    v['physical_and_material_score']=max(v['whole_free_score'],hard.R*p['absolute_principal_max']-1,-p['support_min']/.2)
    return v


def brief(v):
    return {**vel.compact(v),'physical_and_material_score':v['physical_and_material_score'],
            'independent_physical_graph':v['independent_physical_graph']}


def proposed_geometry(surf,z,work,clock,cc,cfg,stage,out,tag):
    opt=cfg['physical'];count=surf.rad.size if stage=='shape' else surf.dim
    step=np.r_[np.full(surf.rad.size,opt['rho_step']),np.full(surf.ang.size,opt['phi_step']),
               np.full(surf.height.size,opt['xi_step'])][:count]
    obj=lambda q:work_vector(surf,q,work,clock,cc,opt,stage)
    f=obj(z)
    cols=[];eps=opt['fd_step']
    for j in range(count):
        dz=np.zeros_like(z);dz[j]=eps*step[j]
        cols.append((obj(z+dz)-obj(z-dz))/(2*eps))
    M=np.stack(cols,axis=1);g0=float(np.max(f))
    # Include every signed row. The new shape basis never differentiates the old 70 columns.
    lp=linprog(np.r_[np.zeros(count),1.],A_ub=np.column_stack((M,-np.ones(len(f)))),
         b_ub=-f,bounds=[(-1.,1.)]*count+[(0,None)],method='highs')
    if not lp.success:raise ValueError('Real physical working epigraph LP failed: '+lp.message)
    zz=lp.x[:-1];delta=np.zeros_like(z);delta[:count]=zz*step
    vec=np.cos(.3+np.arange(count));vec/=np.linalg.norm(vec);dz=np.zeros_like(z);dz[:count]=vec*step*eps*.51
    dj=(obj(z+dz)-obj(z-dz))/(1.02*eps)
    diag=dict(rows=len(f),columns=count,active=int(np.sum(lp.ineqlin.residual<1e-7)),
              baseline=g0,linear_prediction=float(np.max(f+M@zz)),
              independent_direction_relative=float(np.linalg.norm(dj-M@vec)/max(1e-12,np.linalg.norm(dj))),
              message=lp.message)
    diag['plan']=old.record(out/('physical-chart-plan-'+str(tag)+'.npz'),anchor=z,direction=delta,
           baseline=f,linear=f+M@zz,bounds=step,dual=lp.ineqlin.marginals)
    return delta,diag


def run(cfg,root,out,doc,save):
    original,cc0,pole,_=flow.parent_groups(cfg,root)
    disk=flow.trace.restore_disk(old.checked(root/'disk',cfg['disk']['field']))
    if not np.array_equal(pole,disk.polar_curvatures) or disk.L!=cfg['origin_limit']:
        raise ValueError('Hard polar disk or its physical bound differs')
    s,paid,cc=read_paid(cfg,root,doc)
    if not np.array_equal(cc,cc0):raise ValueError('The paid material angle differs')
    pr=cfg['physical'];seam=cfg['seam_fraction']
    clock=flow.Clock(cfg['inherited_clock'],s.t0,s.t1)
    old_acts=[flow.Layout(t,u,J,s,disk,seam) for t,u,J in original]
    doc['paid_peak_decomposition']=measure_join(cfg,root,old_acts,s,paid);save()
    surf=phys.PhysicalSurface(s,paid,pr)
    doc['phi_representation']=dict(left=s.t0,right=s.t1,length=s.t1-s.t0,
         rim_truncation_errors_for_rho_rhoeta_rhoetaeta=surf.trace_errors,
         positive_gap_identity_threshold=surf.gap,source_azimuths=pr['physical_rim_nodes'],
         physical_R0=surf.L,lambda_axis=surf.lam,
         notes='The complete Cartesian overlaps use the actual donors and the same world-position blend. The bounded global graph and pointwise convex overlaps inherit D_upper.')
    acts=[flow.Layout(t,u,J,surf,disk,seam) for t,u,J in original]
    ids=flow.training(acts,cfg);work=flow.sublayouts(acts,ids,disk,cfg)
    zero=np.zeros(surf.dim);dsec,rows,ss=phys.evaluate_sections(surf,pr)
    p=out/'true-planar-section-shoots.json';p.write_text(json.dumps(rows,allow_nan=False,default=old.serial)+'\n')
    doc['meridians']=dict(**ss,all=old.metadata(p),two_mirrors=[rows[0],rows[len(rows)//4]],
        scope='The infimal bend bracket assumes a planar path that is a graph over its rim chord; it is not a necessary condition for every unconstrained planar path. Quartic seed integration and its scope checks are sampled.')
    doc['seeds']=[];best=None
    for name,q in [('geometric-Hermite',zero),('half-section-projection',.5*dsec),('section-projection',dsec)]:
        state=old.record(out/(name+'.npz'),coefficients=q)
        try:v=full_read(surf,q,acts,clock,cc,cfg,pole)
        except (ValueError,FloatingPointError) as ex:
            doc['seeds'].append(dict(name=name,state=state,error=str(ex)));save();continue
        doc['seeds'].append(dict(name=name,state=state,metrics=brief(v)));save()
        if best is None or v['physical_and_material_score']<best[0]:best=v['physical_and_material_score'],name,q,v
    if best is None:raise ValueError('No regular new physical plot on the complete material layouts')
    _,name,z,current=best;doc['selected_seed']=name;save()
    for tag,stage in enumerate(pr['stages']):
        direction,details=proposed_geometry(surf,z,work,clock,cc,cfg,stage,out,tag)
        row=dict(stage=stage,solve=details,trials=[],accepted=None);doc['stages'].append(row);save()
        choices=[]
        for j,frac in enumerate(pr['fractions']):
            q=z+frac*direction
            state=old.record(out/(f'real-physical-trial-{tag}-{j}.npz'),coefficients=q)
            try:v=full_read(surf,q,acts,clock,cc,cfg,pole)
            except (ValueError,FloatingPointError) as ex:
                row['trials'].append(dict(fraction=frac,state=state,error=str(ex)));save();continue
            ka=max(v['k'][0],v['independent_physical_graph']['absolute_principal_max'])
            k0=max(current['k'][0],current['independent_physical_graph']['absolute_principal_max'])
            # The auxiliary local physical chart is checked together with all
            # original material observations (including both actual overlaps).
            ok=(v['physical_and_material_score']<current['physical_and_material_score']-1e-7 and
                ka<=max(k0,1/hard.R)+1e-8)
            row['trials'].append(dict(fraction=frac,state=state,gate=bool(ok),metrics=brief(v)))
            if ok:choices.append((v['physical_and_material_score'],j,q,v))
            save()
        if choices:
            _,row['accepted'],z,current=min(choices,key=lambda x:x[0])
            doc['accepted_steps']+=1
        save()
    doc['state']=old.record(out/'one-physical-log-radius-and-two-material-coordinates.npz',
            controls=z,original_paid=paid,clock=cc,left=s.t0,right=s.t1,lambda_axis=s.lam,
            bound=s.L,identity_above=surf.gap,rho_eta_rim_left=surf.rims[0].c,rho_eta_rim_right=surf.rims[1].c,
            shape_radial_count=surf.rad.n,chart_radial_count=surf.ang.n,
            shape_frequencies=surf.rad.freq,phi_frequencies=surf.ang.freq,xi_frequencies=surf.height.freq)
    final=full_read(surf,z,acts,clock,cc,cfg,pole,out);doc['final']=brief(final)
    doc['final_chart_by_layout']=final['flow_coordinates_by_layout'];save()
    doc['new_neighborhoods']=flow.save_boxes(doc['final']['files'],out,cfg)
    doc['scope']='One new bounded physical log-radius over invariant height. Frozen cdcb and 7c8 are distinct parents. The complete edge joins use actual physical donor positions. Curvature, transverse support, common H and all ordered-phase eigenvalues are finite readings, and the rolling tests are conditional on their stated boxes. No repeated old fits or disk/shoulder ODEs.'


def main():
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());a.out.mkdir(exist_ok=True,parents=True)
    tic=time.perf_counter_ns()
    doc=dict(status='entered',old_fits=0,old_PDE=0,old_disk_ODE=0,accepted_steps=0,stages=[])
    def save():
        doc['science_ns']=time.perf_counter_ns()-tic;p=a.out/'partial.tmp'
        p.write_text(json.dumps(doc,default=old.serial,allow_nan=False)+'\n');p.replace(a.out/'summary.json')
    save()
    try:run(cfg,a.input,a.out,doc,save);doc['status']='complete';save()
    except Exception as ex:
        doc.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
