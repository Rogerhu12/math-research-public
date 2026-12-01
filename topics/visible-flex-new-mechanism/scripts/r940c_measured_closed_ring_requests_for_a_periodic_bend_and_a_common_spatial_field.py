"""Choose broad compatible Cartesian steps from full C-ring probes and the separately carried old physical contacts."""
import numpy as np
from r940c_continue_the_actual_strong_force_return_with_timed_cartesian_hermite_corrections import spectra,geometry,site
from r940c_true_reference_pose_and_diameter_separation_on_both_moving_spatial_endpoints import chord_reading
from r940c_a_periodic_unit_speed_chord_and_one_hundred_eighty_spatial_material_controls import AxialBend,MaterialXYZ
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def pooled(readers,op,model,q,same_initial):
    # Pool the convex-hull vertices across all rules. The distance maxima on the union can lie on different rings.
    from scipy.spatial import ConvexHull
    from r940_material_labeled_rigid_alignment_for_closed_shell_positions import diameter
    from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import label
    pts=[];names=[];initial=[]
    for r in readers:
        z=r.read(r.indices,0,op,model,q)[:,0];initial.append(z)
        h=ConvexHull(z).vertices
        pts.append(z[h]);names.extend(label(r.d,i) for i in h)
    D,(a,b)=diameter(np.concatenate(pts))
    labels=[names[a],names[b]]
    if same_initial and D<readers[0].parent.pooled:
        D=readers[0].parent.pooled;labels=readers[0].parent.pair
    return float(D),labels,initial


def settings(train,D):
    d=train.d;P=train.parent;j=d.angles//2;beta=np.pi;idx=train.anchor
    a=train.base(idx,0)[:,0];b=train.base(P.unmap(d,idx,j),j)[:,0]
    s=d.sphere[idx,0]
    modes=[('whole_XYZ',None,MaterialXYZ(*s,D,False,True)),('fixed_initial_XYZ',None,MaterialXYZ(*s,D,False,False))]
    skipped=[]
    for name,fraction,width,angle,hand,protect in (
            ('open_chord_free_initial',.68,.21,.7,-1,False),
            ('macroscopic_chord_kept_labels',.38,.14,2.1,1,True)):
        try:op=AxialBend(a,b,beta,fraction,width,angle,hand)
        except ValueError as err:
            skipped.append(dict(mode=name,error=str(err),initial_positions=a,positive_phase_positions=b));continue
        model=MaterialXYZ(*s,D,protect,not protect)
        modes.append((name,op,model))
    return modes,skipped


def specification(op,model):
    return dict(bend=None if op is None else dict(x0=op.x0,xt=op.x1,phase=op.phase,fraction=op.fraction,
        width=op.width,orientation=op.original_orientation,hand=op.hand),material=model.spec())


def reconstruct(spec):
    data=spec['material']
    model=MaterialXYZ(data['first'],data['second'],data['D'],data['protect'],data['initial_free'])
    op=None if spec['bend'] is None else AxialBend(**spec['bend'])
    return op,model


@measured('C_periodic_whole_material_model_on_fresh_two_jets_and_every_saved_old_peak_source')
def training(rule,op,model,D,old,saved):
    d=rule.d;parent=rule.parent;idx=rule.indices;ref=rule.reference
    records=[];events=[]
    # The selected sites are model rows. Full geometry and both nonmatching material rules are measured separately.
    for j in rule.times:
        t=2*np.pi*j/d.angles;mid=parent.coords(d,idx,j);g=d.target(idx,(1+parent.winding)*j,False)
        z=rule.read(idx,j,op,model,None);E,K,pr,L,N=spectra(z,g)
        e=np.max(abs(E),axis=1);k=.1*D*np.max(abs(K),axis=1)
        _,pairs=geometry(d,z,D)
        contacts=list(rule.old_pairs)
        for row in pairs:
            contacts.append((site(d.names,d.material,row['source']),site(d.names,d.material,row['target']),int(row['sign'])))
        ij=np.array([(i,h) for i,h,_ in contacts],int).reshape(-1,2)
        chosen=np.unique(np.r_[np.linspace(0,len(idx)-1,36,dtype=int),e.argsort()[-21:],k.argsort()[-21:],
                                 ij.ravel(),rule.anchor])
        remap=np.searchsorted(chosen,ij)
        B=model.columns(model.fields(d.sphere[mid[chosen]]),t)
        expected=L[chosen]@ref[mid[chosen],1:3];ferr=float(np.max(abs(expected@expected.swapaxes(1,2)-np.eye(2))))
        if ferr>1.e-5:raise ArithmeticError('C fixed reference and carried material index have different Gram matrices')
        records.append((z[chosen],g[chosen],ref[mid[chosen]],B,remap))
        events.append((j,len(chosen),float(e.max()),float(k.max()),ferr))
    for desc,data in zip(parent.rows,saved,strict=True):
        _,metric,curv,a,b,sgn,j0=desc
        k,times,base,S,g,X,orient=data
        angle=np.array(times)*2*np.pi/k
        scaled=[]
        for v,t in enumerate(angle):
            y=base[v] if op is None else op.world(base[v],t)
            ee,kk,*_=spectra(y,g[v])
            scaled.append((float(np.max(abs(ee[0]))),float(.1*D*np.max(abs(kk[1])))))
        levels=np.array(scaled)
        for v in np.unique([np.argmax(levels[:,0]),np.argmax(levels[:,1]),times.index(j0)]):
            t=angle[v];y=base[v] if op is None else op.world(base[v],t)
            B=model.columns(model.fields(S[v]),t)
            records.append((y,g[v],X[v],B,[(2,3)] if times[v]==j0 else []))
    j=rule.times[len(rule.times)//2]
    if 2*j!=d.angles:raise ValueError('the material objective requires a real half-rotation in the first rule')
    ix=rule.sub;material_ids=parent.coords(d,ix,j)
    y=rule.read(ix,j,op,model,None);x=rule.base(material_ids,0)
    b0=model.columns(model.fields(d.sphere[material_ids]),0.)
    b1=model.columns(model.fields(d.sphere[material_ids]),np.pi)
    all0=[]
    for i in range(0,d.n,1400):
        z=model.fields(d.sphere[i:i+1400])
        all0.append(model.columns(z,0.)[:,0])
    return records,(x,y,b0,b1),np.concatenate(all0),events


def reference_measure(readings,old,D):
    return dict(eta=max([v['eta'] for v in readings]+[v['eta'] for v in old]),
        curvature=max([v['curvature'] for v in readings]+[v['curvature'] for v in old]),
        ball=max([v['ball'] for v in readings]+[v['ball'] for v in old]),
        ratio=max(v['lower'] for v in readings)/D,D=D,image_lower=max(v['image_lower'] for v in readings))


def preview(records,material,c,D,model):
    # These are the actual perturbed two-jets at the sites selected during training.
    # The ball reading covers only the retained ordered pairs. Selection performs new full physical searches.
    from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
    e=k=0.;b=-np.inf
    for y,g,ref,B,pairs in records:
        z=y+B@c
        E,K,V,L,N=spectra(z,g);e=max(e,float(np.max(abs(E))));k=max(k,float(.1*D*np.max(abs(K))))
        if len(pairs):
            ii,jj=np.asarray(pairs,int).T;d=z[jj,0]-z[ii,0]
            lens=np.einsum('ic,ic->i',d,d)
            b=max(b,float(np.max(.2*D*np.abs(np.einsum('ic,ic->i',N[ii],d))-lens)),
                    float(np.max(.2*D*np.abs(np.einsum('ic,ic->i',N[jj],d))-lens)))
    X,Y,B0,B1=material
    X=X[:,0]+B0[:,0]@c;Y=Y[:,0]+B1[:,0]@c
    reg=registration(X,Y,14)
    return dict(eta=e,curvature=k,ball=float(b),ratio=reg['lower']/D,lower=reg['lower'],D=D,
                finite_upper_on_same_labels=reg['finite_upper'],image=chord_reading(Y,model,c))
