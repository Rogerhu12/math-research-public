"""Join genuinely new, arclength-matched waist curves to the certified full initial surface and read the entire resulting fold."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree

import r939_extend_equal_perimeter_waist_curves_to_a_complete_closed_spindle_by_their_actual_material_arcs_and_a_height_dependent_planar_deformation as lift
from r939_change_the_actual_terminal_waist_by_positive_curvature_radius_fields_of_equal_perimeter_and_price_its_registered_positions_on_the_contracted_spindles import old, free, v, I, nominal, exact_shape, curve_lengths, DEL, SCALE
import r939_change_the_actual_terminal_waist_by_positive_curvature_radius_fields_of_equal_perimeter_and_price_its_registered_positions_on_the_contracted_spindles as catalog

def read(W,ref,rad,mask):
    x,t,u,a,b,c=W.reshape(6,-1,3)
    g=np.stack((t,u),axis=1)
    G=g@g.transpose(0,2,1);gm=np.linalg.inv(np.linalg.cholesky(G))
    N=np.cross(u,t);N/=np.linalg.norm(N,axis=1)[:,None]
    da,db,dc=[np.sum(N*z,axis=1) for z in (a,b,c)]
    II=-np.stack((da,db,db,dc),axis=1).reshape(-1,2,2)
    curvature=np.linalg.eigvalsh(gm@II@gm.transpose(0,2,1))
    j=np.linalg.inv(np.linalg.cholesky(ref))
    mu=np.linalg.eigvalsh(j@G@j.transpose(0,2,1))
    xx=np.r_[x,x*np.array([1,1,-1])]
    tree=cKDTree(xx);balls=[]
    for sign in (-1,1):
        ds,ix=tree.query(x+sign*rad*N,k=12)
        d=xx[ix]-x[:,None];sq=np.sum(d*d,axis=2)
        depth=np.where(sq>1.e-15,rad-ds,-np.inf)
        source,target=np.unravel_index(np.argmax(depth),depth.shape)
        balls.append(dict(sign=sign,penetration=float(depth[source,target]),contact=[int(source),int(ix[source,target])]))
    return dict(metric=[float(mu.min()),float(mu.max())],principal=[float(curvature.min()),float(curvature.max())],
        balls=balls,radius=float(np.linalg.norm(x,axis=1).max()),waist_relative_max=float(abs(mu[mask]-1).max()) if mask.any() else None)

def chain_audit(reader,W):
    p=W.reshape(6,-1,3);ids=np.flatnonzero((p[0,:,2]>.08)&(p[0,:,2]<.74))[::149][:16]
    jet=p[:,ids].copy()
    # Dimensionless Cartesian path directions avoid scaling the check by the thin old material map.
    a=np.tile([.11,-.17,.08],(len(ids),1));b=np.tile([-.19,.07,.12],(len(ids),1))
    jet[1:]=0.;jet[1]=a;jet[2]=b
    X=reader.apply(jet,.48,.018,.82)
    def value(i,j):
        q=jet.copy();q[0]=jet[0]+i*a+j*b;return reader.apply(q,.48,.018,.82)[0]
    h=1.5e-4;l=3.e-6
    fd1=max(np.max(abs((value(l,0)-value(-l,0))/(2*l)-X[1])),np.max(abs((value(0,l)-value(0,-l))/(2*l)-X[2])))
    fd2=max(np.max(abs((value(h,0)+value(-h,0)-2*X[0])/h**2-X[3])),np.max(abs((value(0,h)+value(0,-h)-2*X[0])/h**2-X[5])),
            np.max(abs((value(h,h)-value(h,-h)-value(-h,h)+value(-h,-h))/(4*h*h)-X[4])))
    return [float(fd1),float(fd2)]

def summary(a,c):
    tic=time.perf_counter();catalog.run(a,c);out=a.out/'summary.json';doc=json.loads(out.read_bytes())
    doc['catalog_status']=doc.pop('status');doc['status']='evaluating clean whole surfaces'
    def flush():
        doc['whole_seconds']=time.perf_counter()-tic;out.write_text(json.dumps(doc,allow_nan=False)+'\n')
    raw=v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=v.yaw.receiver.old.ports.world.Wide(raw,2)
    with np.load(a.input/'graph_return'/c['graph_return']['vertices']['name']) as ar:L,H,marks=[ar[k] for k in ('lo','hi','marks')]
    with np.load(a.input/'graph_return'/c['graph_return']['paths']['name']) as ar:U=ar['upper']
    W,ids,info=free.calc.more_paths(L,H,marks,U,c['smaller_disks']['trunks'])
    diag=np.r_[np.arange(48),144+np.arange(48),192+np.arange(48),336+np.arange(48)]
    W0=W[np.ix_(diag,diag)]
    native=v.hard_native(wide,0,960,Q(0))[0][::5]
    C=I(L[marks[48:96]],H[marks[48:96]])
    D=I(L[marks[144:192]],H[marks[144:192]])
    source=free.cat(native,C,D);doc['clean_graph_addition']=info
    with np.load(a.out/'new-waist-certified-fields.npz') as ar:certified={key:ar[key] for key in ar.files}
    for row in doc['retained']:
        f=Q(row['phase']);key=f'{row["template"]}_{f.numerator}_{f.denominator}'
        X=I(certified['lo_'+key],certified['hi_'+key]);new=free.cat(X,C,D)
        _,weights=old.rms_proposal(source.mid(),new.mid(),600)
        marks2=free.cat(X[::4],C,X[::4]*I(free.calc.SIG),D)
        ex=old.waist.distance(marks2,marks2,3).sq()-(I(W0)/SCALE).sq()*DEL;np.fill_diagonal(ex.l,-np.inf)
        k=np.unravel_index(np.argmax(ex.l),ex.l.shape)
        row.update(clean_fixed_disks_macro=old.certify_rms(source,new,weights),clean_hard_excess=float(ex.l[k]),clean_pair=list(map(int,k)))
    flush()
    ranked=sorted(doc['retained'],key=lambda x:x['clean_fixed_disks_macro']-6*max(0,x['clean_hard_excess']),reverse=True)
    # Select different actual curves, without changing the input surface in between.
    chosen=[]
    for row in ranked:
        if all(row['template']!=v0['template'] for v0 in chosen):chosen.append(row)
        if len(chosen)==2:break
    fields=[]
    for name in ('work','held'):
        with np.load(a.input/'whole_return'/c['whole_return'][name]['name']) as z:fields.append(z['W'])
    doc['complete_families']=[]
    for row in chosen:
        f=Q(row['phase']);weights=np.array(row['weights'])/2**28
        m=lift.Curve(wide,weights,f,12);hh=lift.Curve(wide,weights,f,19)
        rec=dict(template=row['template'],phase=str(f),mark=row['clean_fixed_disks_macro'],true_paths_squared_excess=row['clean_hard_excess'],layouts=[])
        doc['complete_families'].append(rec)
        rec['independent_chain_errors']=chain_audit(hh,fields[1]);flush()
        if rec['independent_chain_errors'][0]>3.e-5 or rec['independent_chain_errors'][1]>.035:raise ArithmeticError('The complete ambient two-jet disagrees with position differences '+str(rec['independent_chain_errors']))
        for li,(W0,reader) in enumerate(zip(fields,(m,hh))):
            p=W0.reshape(6,-1,3);d=p[1:3].transpose(1,0,2);g0=d@d.transpose(0,2,1)
            # The old open straight cylinder, including its exact radius-independent material tangents.
            mask=np.abs(p[0,:,2])<.00999
            trace=[]
            for tau in (0.,.25,.5,.75,1.):
                P=reader.apply(W0,tau,.018,.82)
                res=read(P,g0,.29628,mask)
                if tau in (.5,1.):
                    file=a.out/f'full-world-{row["template"]}-{li}-{tau}.npz'
                    np.savez_compressed(file,W=P)
                    res['field']={'file':file.name,'bytes':file.stat().st_size,'sha256':hashlib.sha256(file.read_bytes()).hexdigest()}
                trace.append(dict(tau=tau,**res))
            rec['layouts'].append(trace);flush()
    doc['status']='complete';flush()

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('input','out','config'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);summary(a,json.loads(a.config.read_bytes()))
