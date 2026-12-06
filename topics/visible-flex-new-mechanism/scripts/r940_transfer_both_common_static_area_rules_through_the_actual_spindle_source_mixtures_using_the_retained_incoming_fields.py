"""Update the actual static-coordinate area of two moving spindles after changing their compact sources."""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.optimize import brentq

import r940_update_the_fixed_material_area_rules_through_changed_compact_spindle_components_without_recomputing_the_unaffected_original_surface as original
import r940_choose_separate_positive_source_mixtures_at_the_remaining_spindle_focal_points_including_both_ordered_endpoints_in_the_same_physical_model as mixture

experiment=mixture.experiment
spread,fit,full=experiment.spread,experiment.fit,experiment.full
physical=original.oldphysical


def propagate(boxes,fields,co,changed=None):
    if not fields:return boxes
    active=np.flatnonzero(co!=0)
    if not len(active):return boxes
    low,high=original.bounding_boxes([fields[i] for i in active])
    L,H=boxes
    touched=original.overlaps(low,high,L,H)
    if changed is not None:touched|=changed[active]
    while np.any(touched):
        more=touched|original.overlaps(low,high,low[touched],high[touched])
        if np.array_equal(touched,more):break
        touched=more
    return np.vstack((L,low[touched])),np.vstack((H,high[touched]))


def change_height(boxes,law):
    lo,hi=(d.copy() for d in boxes)
    if not len(lo):return lo,hi
    for v in (lo,hi):
        z=v[:,2];s,_,move=law(z)
        if s.min()<=0:raise ValueError("Nonpositive speed in the changed support transfer")
        v[:,2]=z+move
    return lo,hi


def scope(old,new,source_changes,law,t,outer):
    # Both versions equal the identity outside their combined compact supports. Their
    # two images of a connected component of the support union remain in that component.
    z=np.zeros((0,3));boxes=z,z.copy()
    for (F0,_,c0),(F1,_,c1),c in zip(old,new,source_changes):
        cols=[*F0,*F1];coef=np.r_[c0,c1]
        changed=np.r_[c,np.array([c[k] if k<len(F0) else True for k in range(len(F1))])]
        boxes=propagate(boxes,cols,coef,changed)
    boxes=change_height(boxes,lambda z:law.law(t,z))
    for fs,c,b in outer:
        boxes=propagate(boxes,fs,c)
        if b:boxes=change_height(boxes,lambda z:spread.axis_speed(z,b))
    return boxes


def main(cfg,src,out):
    start=time.perf_counter();rows=[]
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=full.Movie(pc,src)
    def emit(kind,**kw):
        q=dict(event=kind,seconds=time.perf_counter()-start,**kw);rows.append(q)
        (out/'summary.json').write_text(json.dumps(rows,allow_nan=False));print('REGISTERED_STATIC_SMOOTHED_SOURCES',json.dumps(q),flush=True)
    for j in cfg['indices']:
        t,law,old,outer=spread.stages(M,j);D,alpha,b0=mixture.base_controls(src,j,old)
        changed=[np.any(d!=0,axis=1) for d in D]
        new=spread.altered(old,D,alpha);post=b0
        if str(j) in cfg['successful_mixtures']:
            with np.load(src/cfg['successful_mixtures'][str(j)]) as a:
                keys=[tuple(map(int,v)) for v in a['keys']]
                plan,columns=mixture.setup(old,D,alpha,keys);z=a['mix'];b1=float(a['additional_height'])
                if list(map(str,columns))!=list(a['columns']):raise ValueError("Wrong source convex coefficient order")
                new=mixture.live_at(plan,z)
                for v,(s,g,_) in zip(z,columns):
                    if v:changed[s]|=(old[s][1]==g)
        else:b1=0.
        L,H=scope(old,new,changed,law,t,outer);target=law.parent.parent if j==3 else law.parent
        nodes=original.static.StaticNodes(target.parent);tabs=[]
        for rule in cfg['grids']:
            name=rule['label'];before=np.load(src/f'original-coordinate-area-after-source-curvature-changes-{name}-{j}.npz')
            x,u,z0,mu0,w0,delta,wref=(before[k] for k in ('x','u','height','normal_vertical','quadrature_mass','weighted_difference','reference_mass'))
            gx,gu,weight=original.static.grid(rule)
            if not np.array_equal(x,gx) or not np.array_equal(u,gu):raise ValueError("Different static material nodes")
            mid=np.load(src/f'reusable-physical-jets-on-changed-static-area-nodes-{name}-{j}.npz')
            kept=mid['indices'];P=mid['W'][0];N=mid['N'];source=mid['incoming_W'];slot=np.full(len(x),-1,int);slot[kept]=np.arange(len(kept))
            select=np.zeros(len(x),bool)
            for A,B in zip(L,H):select|=(z0>=A[2]-2.e-8)&(z0<=B[2]+2.e-8)
            hit=np.zeros(len(kept),bool)
            for A,B in zip(L,H):hit|=np.all((P>=A-2.e-8)&(P<=B+2.e-8),axis=1)
            select[kept]=hit
            ids=np.flatnonzero(select);missing=ids[slot[ids]<0];reused=ids[slot[ids]>=0]
            zo,mo,wo,de=original.axial_arrays(z0,mu0,w0.astype(np.longdouble),delta.astype(np.longdouble),post)
            zo,mo,wo,de=original.axial_arrays(zo,mo,wo,de,b1)
            err=0.;allW=[];allN=[];allids=[];allY=[];allNout=[]
            for cached,arr in ((True,reused),(False,missing)):
                for i in range(0,len(arr),cfg['batch']):
                    take=arr[i:i+cfg['batch']]
                    if cached:ww,nn=source[:,slot[take]],N[slot[take]]
                    else:
                        nodes.clear();f=nodes.physical(t,x[take],u[take],True)
                        ww=full.base.core.pack(f);nn=f['N']
                    y=spread.replay(ww,law,t,new,outer)
                    y=full.height(full.height(y,post),b1);_,nu=fit.geometry(y,nn)
                    ds=np.linalg.norm(np.cross(y[1],y[2]),axis=1)
                    # The caller has the old quadrature mass at the identical input point.
                    mass=weight[take].astype(np.longdouble)*ds
                    zo[take]=y[0,:,2];mo[take]=nu[:,2];wo[take]=mass;de[take]=delta[take]+(mass-w0[take])
                    _,incoming_normal=fit.geometry(ww,nn)
                    allW.append(ww);allN.append(incoming_normal);allids.append(take);allY.append(y);allNout.append(nu)
            check=kept[~hit]
            if len(check):
                control=check[np.unique(np.linspace(0,len(check)-1,min(19,len(check)),dtype=int))]
                oldW=mid['W'][:,slot[control]];q=full.height(full.height(oldW,post),b1)
                exact=full.height(full.height(spread.replay(source[:,slot[control]],law,t,new,outer),post),b1)
                err=float(abs(q-exact).max())
                if err>2.e-8:raise ArithmeticError(("The support-component transfer omitted a change",j,name,err))
            tab=dict(x=x,u=u,height=zo,normal_vertical=mo,quadrature_mass=wo,weighted_difference=de,reference_mass=wref)
            tabs.append(tab)
            np.savez_compressed(out/f'common-static-area-of-the-new-averaged-spindle-{name}-{j}.npz',**tab)
            if allids:np.savez_compressed(out/f'incoming-jets-on-every-new-active-static-point-{name}-{j}.npz',indices=np.concatenate(allids),incoming_W=np.concatenate(allW,axis=1),incoming_N=np.concatenate(allN),W=np.concatenate(allY,axis=1),N=np.concatenate(allNout))
            z=brentq(lambda a:physical.amplitude(tab,a),-.05,.05,xtol=1e-15)
            emit('actual_static_area',index=j,rule=name,points=len(x),source_cache_hits=len(reused),new_native_nodes=len(missing),unaffected=len(x)-len(ids),outside_error=err,
                 area=physical.amplitude(tab,0.),reference=float(wref.sum(dtype=np.longdouble)),root=z)
        c=brentq(lambda a:sum(physical.amplitude(tab,a) for tab in tabs),-.05,.05,xtol=1e-15)
        emit('single_height_root',index=j,root=c,residuals=[physical.amplitude(tab,c) for tab in tabs])

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
