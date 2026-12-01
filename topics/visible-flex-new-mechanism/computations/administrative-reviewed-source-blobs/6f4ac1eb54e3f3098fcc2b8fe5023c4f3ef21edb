"""Evaluate one coupled spatial surface on native C material grids, retained labels and both moving endpoints."""
import numpy as np
from scipy.spatial import ConvexHull
from r940c_restore_both_ends_and_native_contacts_of_a_returned_periodic_cartesian_family import Rule
from r940c_the_returned_material_winding_and_the_carried_native_spatial_contacts import label,site,spectra,geometry
from r940c_distances_between_three_moving_spatial_marker_rims import farthest
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import diameter,registration
from r940c_cover_the_three_marker_curves_of_the_same_coupled_macroscopic_spatial_position import measured_pair


def native_grid(rule,family,c,j,indices=None,jac=False):
    idx=rule.indices if indices is None else np.asarray(indices,int)
    out=[]
    for first in range(0,len(idx),480):
        a=idx[first:first+480]
        raw=rule.parent.coords(rule.d,a,j)
        out.append(family.apply(rule.base(a,j),rule.d.sphere[raw],2*np.pi*j/rule.d.angles,c,jac))
    if jac:return tuple(np.concatenate(a) for a in zip(*out,strict=True))
    return np.concatenate(out)


def initial_cloud(rules,sites,family,c):
    pts=[];names=[];initial=[]
    for r in rules:
        Z=native_grid(r,family,c,0)[:,0];initial.append(Z)
        h=ConvexHull(Z).vertices
        pts.append(Z[h]);names.extend(label(r.d,int(i)) for i in h)
    z=family.apply(sites.diameter_X,sites.diameter_S,0.,c)[:,0]
    pts.append(z);names.extend(sites.diameter_tags)
    D,(i,j)=diameter(np.concatenate(pts))
    return float(D),[names[i],names[j]],initial


def speeds(Z,g,D):
    ev,k,_,_,N=spectra(Z,g)
    return np.max(abs(ev),axis=1),.1*D*np.max(abs(k),axis=1),N


def ball(Z,n,ij,D):
    if not len(ij):return None,None
    a,b=ij.T;d=Z[b,0]-Z[a,0]
    n0=np.einsum('ij,ij->i',n[a],d);n1=np.einsum('ij,ij->i',n[b],d)
    diff=.2*D*np.maximum(abs(n0),abs(n1))-np.einsum('ij,ij->i',d,d)
    k=int(diff.argmax())
    return float(diff[k]),(int(a[k]),int(b[k]))


def chord(positions,upper,pairs=None):
    if pairs is None:
        size,i,j=farthest(positions,positions)
    elif len(pairs):
        a,b=pairs.T;length=np.linalg.norm(positions[a]-positions[b],axis=1);k=int(length.argmax())
        size,i,j=float(length[k]),int(a[k]),int(b[k])
    else:return 0.,0,0
    return .5*max(0.,size-upper),int(i),int(j)


def phase(rule,family,c,j,D,initial,upper):
    d=rule.d;idx=rule.indices;j=int(j);t=2*np.pi*j/d.angles
    Z=native_grid(rule,family,c,j)
    g=d.target(idx,(1+rule.parent.winding)*j,False)
    e,k,N=speeds(Z,g,D);ie=int(e.argmax());ik=int(k.argmax())
    _,pairs=geometry(d,Z,D)
    for i,l,s in rule.old_pairs:
        h=Z[l,0]-Z[i,0];val=.2*D*s*d.orientation[i]*(N[i]@h)-h@h
        pairs.append(dict(source=label(d,i),target=label(d,l),defect=float(val),sign=s))
    pair=max(pairs,key=lambda z:z['defect'])
    out=dict(j=j,angles=d.angles,beta=t,eta=float(e[ie]),eta_label=label(d,ie),curvature=float(k[ik]),
             curvature_label=label(d,ik),ball=float(pair['defect']),pair=pair,lower=0.,image=0.)
    if j:
        ix=rule.sub;raw=rule.parent.coords(d,ix,j)
        rr=registration(initial[raw],Z[ix,0],20)
        image,a,b=chord(Z[ix,0],upper)
        out.update(lower=float(rr['lower']),finite_upper_on_same_labels=float(rr['finite_upper']),
                   parity_squared=[(int(p['parity']),float(p['lower_squared'])) for p in rr['components']],
                   image=image,image_chord=dict(positive_phase_storage_labels=[label(d,int(ix[a])),label(d,int(ix[b]))]))
    return out,Z,e,k,pairs


def audit(rules,sites,family,c,rims):
    D,diam,init=initial_cloud(rules,sites,family,c);upper=family.diameter_upper(c)
    records=[];old=[];mx=np.array([0.,0.,-np.inf,0.,0.])
    def update(e,k,b,l,i):
        nonlocal mx
        mx=np.maximum(mx,[e,k,b if b is not None else -np.inf,l,i])
    for t,tags,X,S,ref,pairs,images in sites.frames:
        Z=family.apply(X,S,t,c);g=ref[:,1:3]@ref[:,1:3].swapaxes(1,2)
        e,k,N=speeds(Z,g,D);val,ii=ball(Z,N,pairs,D)
        im,a,b=chord(Z[:,0],upper,images)
        update(e.max(),k.max(),val,0.,im)
        old.append(dict(beta=t,eta=float(e.max()),curvature=float(k.max()),ball=val,image=im,
            eta_material=tags[e.argmax()],curvature_material=tags[k.argmax()],
            material_pair=None if ii is None else [tags[x] for x in ii],image_material=[tags[a],tags[b]] if len(images) else None))
    for r,ini in zip(rules,init,strict=True):
        rr=[]
        for j in r.times:
            p,*_=phase(r,family,c,j,D,ini,upper)
            update(p['eta'],p['curvature'],p['ball'],p['lower'],p['image']);rr.append(p)
        records.append(dict(rule=r.rule,phases=rr))
    named=[measured_pair(a,b,c) for a,b in rims]
    gaps=[v['eligible_gap'] for v in named if v['eligible_gap'] is not None]
    return dict(eta=float(mx[0]),curvature=float(mx[1]),ball=float(mx[2]),material_lower=float(mx[3]),
                material_lower_over_sampled_D=float(mx[3]/D),material_lower_over_D_upper=float(mx[3]/upper),
                full_image_chord_lower=float(mx[4]),pooled_diameter_labels=diam,D=D,analytic_D_upper=upper,
                named_rim_gap=max(gaps,default=None),marker_rows=named,grid_rows=records,carried=dict(rows=old))
