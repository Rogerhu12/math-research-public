"""Transfer fixed-material area rules through changed compact source groups, evaluating only their possible spatial support and reusing the common incoming jets."""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.optimize import brentq
import r940_measure_the_area_changes_of_the_complete_physical_spindle_on_common_static_nodes_after_removing_all_pure_material_maps as static
import r940_recover_the_whole_spindle_after_measured_two_ended_short_chord_and_curvature_fields_with_successive_true_cap_clearances as final
import r940_restore_three_arc_aware_height_splines_on_the_complete_spindle_and_transfer_the_common_static_area_to_the_two_new_speeds as oldphysical

base=final.base
fit=base.fit


def bounding_boxes(fields):
    C=np.asarray([f.C for f in fields])
    radii=np.asarray([max(f.r,getattr(f,'rz',f.r))+2.e-8 for f in fields])
    return C-radii[:,None],C+radii[:,None]


def overlaps(low,high,L,H):
    if not len(L):return np.zeros(len(low),bool)
    return np.any(np.all((low[:,None]<=H[None,:])&(L[None,:]<=high[:,None]),axis=-1),axis=1)


def source_ranges(old,new):
    if len(old)!=len(new):raise ValueError("The two source families do not have a one-to-one stage correspondence")
    L=np.zeros((0,3));H=L.copy();counts=[]
    for (f0,owner0,c0),(f1,owner1,c1) in zip(old,new):
        if len(f0)!=len(f1) or not np.array_equal(owner0,owner1):raise ValueError("Different compact source definitions")
        for a,b in zip(f0,f1):
            if type(a) is not type(b) or not np.array_equal(a.C,b.C) or not np.array_equal(a.e,b.e) or a.r!=b.r:
                raise ValueError("Different physical field or support")
        nonzero=(c0!=0)|(c1!=0);fs=[f for take,f in zip(nonzero,f0) if take]
        if not fs:counts.append([0,0]);continue
        lo,hi=bounding_boxes(fs);changed=(c0[nonzero]!=c1[nonzero]);act=changed|overlaps(lo,hi,L,H)
        # Each diffeomorphism fixes the complement of its support. Its identity homotopy
        # preserves every connected component of the union of its closed bounding boxes.
        while np.any(act):
            nxt=act|overlaps(lo,hi,lo[act],hi[act])
            if np.array_equal(nxt,act):break
            act=nxt
        L=np.vstack((L,lo[act]));H=np.vstack((H,hi[act]));counts.append([int(sum(changed)),int(sum(act))])
    return list(zip(L[:,2],H[:,2])),counts


def axial_arrays(z,mu,w,delta,c):
    if not c:return z,mu,w,delta
    f,_,u=base.old.initial.axial.profile(z,.25,.67)
    a=c*f*(2+c*f)*(1-mu)*(1+mu);scale=np.sqrt(1+a)
    return z+c*u,mu/scale,w*scale,delta+w*a/(1+scale)


def add_ranges(z,ranges,mask):
    for a,b in ranges:mask|=(z>=a-2.e-8)&(z<=b+2.e-8)
    return mask


def choose(z0,mu0,w0,delta0,ranges,ops):
    z=z0.copy();mu=mu0.copy();w=w0.copy();delta=delta0.copy();mask=add_ranges(z,ranges,np.zeros(len(z),bool))
    for fs,c,b in ops:
        active=[f for f,v in zip(fs,c) if v]
        if active:
            lo,hi=bounding_boxes(active)
            add_ranges(z,zip(lo[:,2],hi[:,2]),mask)
        z,mu,w,delta=axial_arrays(z,mu,w,delta,b)
    return mask,dict(height=z,normal_vertical=mu,quadrature_mass=w,weighted_difference=delta)


def stage(W,live):
    for fs,_,co in live:W=fit.layer(W,fs,co)
    return W


def main(cfg,src,out):
    start=time.perf_counter();pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    old=oldphysical.Movie(pc,src);current=final.Movie(pc,src)
    records=[];fine_cache=[]
    def emit(kind,**kw):
        rec=dict(event=kind,seconds=time.perf_counter()-start,**kw);records.append(rec)
        (out/'summary.json').write_text(json.dumps(records,allow_nan=False))
        print('REGISTERED_SOURCE_LOCAL_STATIC_AREA',json.dumps(rec,allow_nan=False),flush=True)
    for j in cfg['indices']:
        t=old.ts[j];new= current.parent.parent
        a=old.parent.parent if j==3 else old.parent
        b=new.parent.parent if j==3 else new.parent
        # These two anchors have a single designated modification stage below the old positive speed.
        if a.__class__!=b.__class__ or a.parent.__class__!=b.parent.__class__:raise ArithmeticError("No common incoming physical surface")
        oldlive=a.weights(t);newlive=b.weights(t);ranges,classification=source_ranges(oldlive,newlive)
        if ranges:
            ends=np.array(ranges).reshape(-1);speed,_,move=old.law(t,ends)
            if speed.min()<=0:raise ArithmeticError("The retained original height law is not positive")
            ranges=(ends+move).reshape(-1,2)
        b0,fs,co,b1=current.parent.active(t);ops=[([],[],b0),(fs,co,b1),*current.active(t)[0]]
        nodes=static.StaticNodes(a.parent)
        tabs=[]
        for rule in cfg['grids']:
            label=rule['label'];name=cfg['fixed'][str(j)][label]
            with np.load(src/name) as d:
                x,u,z0,mu0,w0,delta0,wref=[d[k].copy() for k in ('x','u','height','normal_vertical','quadrature_mass','weighted_difference','reference_mass')]
            gx,gu,weights=static.grid(rule)
            if not np.array_equal(x,gx) or not np.array_equal(u,gu):raise ArithmeticError("The retained static rule changed")
            selected,tab=choose(z0,mu0,w0.astype(np.longdouble),delta0.astype(np.longdouble),ranges,ops)
            ids=np.flatnonzero(selected);needed=len(ids)
            # The outside points do not need either old or new geometry. Audit a small,
            # spread set against true recomposition to detect coordinate or support mistakes.
            outside=np.flatnonzero(~selected)
            controls=outside[np.unique(np.linspace(0,len(outside)-1,min(23,len(outside)),dtype=int))] if len(outside) else np.zeros(0,int)
            allids=np.r_[ids,controls];WW=[];NN=[];fixed=[];native0=nodes.native_calls;err=np.zeros(4);direct=np.longdouble(0)
            for ix in range(0,len(allids),cfg['batch']):
                ind=allids[ix:ix+cfg['batch']];nodes.clear()
                F=nodes.physical(t,x[ind],u[ind],True)
                w=base.core.pack(F);n=F['N']
                oldW=fit.height(stage(w,oldlive),old,t);newW=fit.height(stage(w,newlive),new,t)
                for fields,coef,root in ops:newW=final.height(fit.layer(newW,fields,coef),root)
                _,oldN=fit.geometry(oldW,n);_,newN=fit.geometry(newW,n)
                oldmass=np.linalg.norm(np.cross(oldW[1],oldW[2]),axis=1);newmass=np.linalg.norm(np.cross(newW[1],newW[2]),axis=1)
                err[:3]=np.maximum(err[:3],[float(abs(oldW[0,:,2]-z0[ind]).max()),float(abs(oldN[:,2]-mu0[ind]).max()),
                    float(abs(weights[ind]*oldmass-w0[ind]).max())])
                dw=weights[ind].astype(np.longdouble)*(newmass.astype(np.longdouble)-oldmass);wm=weights[ind]*newmass
                ctl=~selected[ind]
                if np.any(ctl):
                    err[3]=max(err[3],float(abs(tab['quadrature_mass'][ind[ctl]]-wm[ctl]).max()),float(abs(tab['height'][ind[ctl]]-newW[0,ctl,2]).max()),float(abs(tab['normal_vertical'][ind[ctl]]-newN[ctl,2]).max()))
                inc=~ctl;ii=ind[inc];tab['height'][ii]=newW[0,inc,2];tab['normal_vertical'][ii]=newN[inc,2];tab['quadrature_mass'][ii]=wm[inc];tab['weighted_difference'][ii]=delta0[ii]+dw[inc]
                WW.append(newW);NN.append(newN);fixed.append(w)
            if max(err)>4.e-9:raise ArithmeticError(("The old true area values or unchanged exterior do not agree",j,label,err.tolist()))
            tab.update(x=x,u=u,reference_mass=wref);tabs.append(tab)
            zero=brentq(lambda c:oldphysical.amplitude(tab,c),-.05,.05,xtol=1e-15,rtol=1e-15)
            np.savez_compressed(out/f'original-coordinate-area-after-source-curvature-changes-{label}-{j}.npz',**tab)
            if len(allids):
                np.savez_compressed(out/f'reusable-physical-jets-on-changed-static-area-nodes-{label}-{j}.npz',indices=allids,coordinates=np.stack((x[allids],u[allids]),axis=1),
                   W=np.concatenate(WW,axis=1),N=np.concatenate(NN),incoming_W=np.concatenate(fixed,axis=1))
            emit('actual_static_rule',index=j,rule=label,points=len(x),changed_or_possibly_changed=needed,untouched=len(x)-needed,
                 passed_through_common_source=nodes.native_calls-native0,stage_classes=classification,old_and_exterior_errors=err.tolist(),
                 single_annulus_original=float(np.sum(delta0,dtype=np.longdouble)),single_annulus_current=oldphysical.amplitude(tab,0.),reference=float(wref.sum(dtype=np.longdouble)),positive_root=zero)
        center=brentq(lambda c:sum(oldphysical.amplitude(z,c) for z in tabs),-.05,.05,xtol=1e-15,rtol=1e-15)
        emit('one_shared_positive_height_effect',index=j,coefficient=center,remaining=[oldphysical.amplitude(z,center) for z in tabs])

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
