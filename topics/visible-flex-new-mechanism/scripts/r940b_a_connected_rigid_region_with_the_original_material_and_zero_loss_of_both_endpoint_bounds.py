"""Construct a connected original-metric plateau inside both returned endpoint hulls and test the initial area bound."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial.transform import Rotation
from r940b_octagon_vertices_in_control_tetrahedra_of_the_physical_endpoint_bodies import fit,sqrt_bounds
from r940b_rigorous_radii_for_disjoint_upper_disk_replacements_on_the_actual_wide_endpoint_body import polar
from r940b_two_independent_material_coordinates_and_noncoaxial_full_surface_frames import prod
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import chain


def down(q):
    d=1<<40
    return Q((q*d).__floor__(),d)


def safe_radius(w):
    return down(w*Q(999,1000))


def dist2(x,y):return sum((a-b)**2 for a,b in zip(x,y,strict=True))


def windows(sites,h):
    # All true chart radii lie in these directed intervals. Center estimates themselves can be arbitrary dyadics.
    data=[]
    for label in sites:
        bounds,v=polar(label)
        ends=[tuple(r*a for a in v) for r in bounds]
        data.append((label,bounds,ends))
    result=[];u0,u1=Q(306,1000),Q(1129,1000)
    def label_record(a):return [str(x) for x in a]
    if h>u0:
        outer=min(h,u1);width=outer-u0
        if width>0:
            a=u0+width/8;b=outer-width/8
            repaired=[label_record(l) for l,br,_ in data if a<br[0] and br[1]<b]
            result.append(dict(kind='annulus',origin=['0','0'],support=[str(u0),str(outer)],plateau=[str(a),str(b)],
                material_area_over_pi=str(b*b-a*a),repaired_original_sites=repaired))
    raw=[tuple(down((l+r)/2) for l,r in zip(*v,strict=True)) for _,_,v in data]
    guesses=raw+[tuple(down((x+y)/2) for x,y in zip(a,b,strict=True)) for i,a in enumerate(raw) for b in raw[:i]]
    guesses += [(Q(7,10),Q(0))]
    best=None;rank=(-1,Q(0))
    for c in guesses:
        lo,hi=sqrt_bounds(sum(v*v for v in c))
        r=safe_radius(min(h,lo-u0,u1-hi))
        if r<=0:continue
        p=7*r/8
        repaired=[label_record(l) for l,_,v in data if max(dist2(k,c) for k in v)<p*p]
        if (len(repaired),p*p)>rank:
            rank=(len(repaired),p*p)
            best=dict(kind='disk',origin=list(map(str,c)),support=['0',str(r)],plateau=['0',str(p)],
                      material_area_over_pi=str(p*p),repaired_original_sites=repaired)
    if best:result.append(best)
    return result


def step(q):
    def f(a):
        a=np.clip(a,0.,1.);return a**3*(10.-15.*a+6.*a*a)
    def d(a):
        a=np.clip(a,0.,1.);return 30*a*a*(1-a)**2
    def dd(a):
        a=np.clip(a,0.,1.);return 60*a*(1.-a)*(1.-2.*a)
    return chain(q,f,d,dd)


def positions(Y,xy,t,frames,patch):
    # Same six native Cartesian jets as the incoming registered body (or its inverse material chart).
    # The defining parameters in the output retain the rational radius and both binary quaternions/centers.
    q0,q1=[np.array(f['quaternion']) for f in frames]
    if q0@q1<0:q1=-q1
    s=t**3*(10.-15.*t+6.*t*t)
    R=Rotation.from_quat((1.-s)*q0+s*q1).as_matrix()[:,:2].T
    c0,c1=[np.array(f['center']) for f in frames];center=(1-s)*c0+s*c1
    ids,X=xy;v=X.copy();v[:,0]-=[float(Q(z)) for z in patch['origin']]
    square=prod(v[:,:,0],v[:,:,0])+prod(v[:,:,1],v[:,:,1])
    lo,hi=[float(Q(z)) for z in patch['support']]
    a,b=[float(Q(z)) for z in patch['plateau']]
    near=square[:,0]<hi*hi
    if patch['kind']=='annulus':near&=square[:,0]>lo*lo
    j=ids[near];d=square[near];p=v[near]@R;p[:,0]+=center
    z=-d.copy();z[:,0]+=hi*hi;w=step(z/(hi*hi-b*b))
    if patch['kind']=='annulus':
        z=d.copy();z[:,0]-=lo*lo;w=prod(w,step(z/(a*a-lo*lo)))
    plate=(d[:,0]<=b*b)&(d[:,0]>=a*a);Z=Y.copy();Z[j[plate]]=p[plate]
    if np.any(~plate):
        u=j[~plate];change=p[~plate]-Y[u];ww=w[~plate]
        Z[u]+=np.stack([prod(ww,change[:,:,i]) for i in (0,1,2)],axis=2)
    return Z


def observe(model,P,frames,field,D):
    from types import SimpleNamespace
    from scipy.spatial import cKDTree
    from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import sphere_rows
    from r940b_open_rigid_material_disks_and_their_complete_spatial_transition_jets_on_the_B11_motion import native_xy
    def polar_tags(v):
        return np.linalg.norm(v,axis=1),np.arctan2(v[:,1],v[:,0])
    tags=set()
    angles=2*np.pi*np.arange(54)/54;unit=np.column_stack((np.cos(angles),np.sin(angles)))
    a,b=[float(Q(v)) for v in field['support']];v,w=[float(Q(vv)) for vv in field['plateau']]
    c=np.array([float(Q(x)) for x in field['origin']])
    for r in np.linspace(.306,1.129,25):
        tags.update((float(r),float(p)) for p in angles)
    for r in sorted(set([*np.linspace(a,v,5),*np.linspace(v,w,9),*np.linspace(w,b,6)])):
        rad,phi=polar_tags(c+r*unit)
        tags.update((float(x),float(y)) for x,y in zip(rad,phi,strict=True) if .305<x<1.13)
    tags=sorted(tags);uv=np.array(tags);names=np.repeat('upper-disk',len(uv))
    S=sphere_rows(names,*uv.T);xy=native_xy(SimpleNamespace(names=names,material=uv))
    g=np.zeros((len(uv),2,2));g[:,0,0]=1.;g[:,1,1]=uv[:,0]**2
    W=np.linalg.inv(np.linalg.cholesky(g));rows=[]
    rr=np.linalg.norm(xy[1][:,0]-c,axis=1)
    plateau=(rr>=v)&(rr<=w)
    for t in (0.,1.):
        Y=np.empty_like(S)
        for start in range(0,len(S),256):
            sl=slice(start,start+256);Y[sl]=model.at(S[sl],model.field(S[sl]),t,P)
        Z=positions(Y,xy,t,frames,field)
        T=Z[:,1:3];M=W@T;E=np.linalg.eigvalsh(M@M.swapaxes(1,2))-1.
        normal=np.cross(T[:,0],T[:,1]);ar=np.linalg.norm(normal,axis=1);good=ar>1.e-11
        data=dict(time=t,material_samples=len(Y),sampled_plateau=int(plateau.sum()),
            minimum_coordinate_area=float(ar.min()),unresolved_normal_samples=int((~good).sum()),
            registered_original_gram_operator=float(abs(E).max()),
            plateau_registered_original_gram_operator=float(abs(E[plateau]).max()) if plateau.any() else None,
            maximum_position_change=float(np.linalg.norm(Z[:,0]-Y[:,0],axis=1).max()))
        if np.any(good):
            N=normal[good]/ar[good,None];T0=T[good];I=T0@T0.swapaxes(1,2)
            H=np.einsum('nd,nkd->nk',N,Z[good,3:]);B=H[:,[0,1,1,2]].reshape(-1,2,2)
            try:
                L=np.linalg.inv(np.linalg.cholesky(I));k=np.linalg.eigvalsh(L@B@L.swapaxes(1,2))
                data['maximum_absolute_principal_times_radius']=float(.1*D*abs(k).max())
                if np.any(plateau[good]):data['plateau_max_abs_principal']=float(abs(k[plateau[good]]).max())
            except np.linalg.LinAlgError:data['principal_unresolved']=True
            tree=cKDTree(Z[:,0]);source=np.flatnonzero(good);hits=[]
            for sign in (-1,1):
                _,j=tree.query(Z[good,0]+sign*.1*D*N,k=2)
                dest=j[np.arange(len(j)),(j[:,0]==source).astype(int)]
                delta=Z[dest,0]-Z[good,0]
                defect=.2*D*sign*np.einsum('ij,ij->i',N,delta)-np.einsum('ij,ij->i',delta,delta)
                worst=int(np.argmax(defect));hits.append(dict(sign=sign,defect_over_D_squared=float(defect[worst]/D**2),
                    source=list(tags[source[worst]]),target=list(tags[dest[worst]])))
            data['all_sampled_ordered_partners_each_normal_sign']=hits
        rows.append(data)
    return rows


def area(du):
    # Actual binary upper chart radius is larger; use a strictly smaller rational disk.
    a=Q(1129999,1000000);upper=Q(107,75)*du*du;rows=[]
    for n,norm,eta in ((1,'relative operator',Q(1,10**6)),(2,'relative operator',Q(1,10**6)),
                        (1,'three entries in a g-orthonormal frame',Q(2,10**6)),
                        (2,'three entries in a g-orthonormal frame',Q(2,10**6))):
        lower=n*(1-eta)*a*a
        rows.append(dict(projected_area_multiplicity=n,error_convention=norm,operator_upper=str(eta),
                         area_over_pi_lower=str(lower),area_over_pi_upper_from_hull_and_reach=str(upper),
                         excludes_simultaneous_initial_metric_and_reach_inside_this_hull=lower>upper))
    return dict(radius_for_area_lower=str(a),directed_full_initial_diameter_upper=str(du),tests=rows)


def read(p):return json.loads((p/'summary.json').read_bytes())


def main(parent,seven,out):
    out.mkdir(exist_ok=True,parents=True);p=read(parent);w=read(seven)
    if (not p['complete'] or p['new_spatial_acceptances']!=0 or p['exclusive_scientific_ns']!=3237758771524 or
        not w['complete'] or w['source_run']!=46739532659 or w['fixed_metric']!=p['frozen_metric'] or
        w['exclusive_scientific_ns']!=20187099470 or len(w['rows'])!=4 or not all(v['rules_out_tolerance'] for v in w['rows'])):
        raise ValueError('wrong independently completed endpoint shapes or actual four true ray obstructions')
    from r940b_two_complete_positive_rational_endpoint_surfaces_and_their_native_material_jets import TwoEnds
    model=TwoEnds(p['rational_field']['centres'],p['rational_field']['squared_radii'])
    st=dict(complete=False,original_metric=p['frozen_metric'],prior_endpoint_fee_ns=p['exclusive_scientific_ns'],
        prior_dyad_fee_ns=w['exclusive_scientific_ns'],source_endpoint_run=46739532659,source_ray_run=46756086995,
        bodies=[],exclusive_scientific_ns=0,global_metric_or_reach_verified=False)
    def save():
        tmp=out/'new.json';tmp.write_text(json.dumps(st,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json')
    with np.load(parent/'two-full-rational-physical-endpoint-positions.npz',allow_pickle=False) as z:
        for name in ('best_observed_new_endpoint_body','independent_physical_image_proposal'):
            tag=p[name][1];P=z[tag]
            item=next(v for b in p['branches'] for v in b['complete_fields'] if v['tag']==tag and 'union' in v)
            cert=item['entire_endpoint_certificate'];du=Q(cert['initial_diameter_upper'])
            old=[v for v in w['rows'] if v['body']==tag]
            if len(old)!=2 or not all(v['witness'] for v in old):raise ValueError('expected two explicit witness tuples')
            tick=perf_counter_ns()
            try:
                labs=sorted({tuple(Q(x) for x in a) for v in old for a in v['witness']['labels']})
                row=dict(body=tag,old_whole_material_ratio_lower=cert['material_over_whole_D_lower'],
                         old_whole_unlabelled_ratio_lower=cert['image_over_whole_D_lower'],area_check=area(du),
                         rational_ray_union=[list(map(str,c)) for c in labs],endpoint_disk_certificates=[],
                         connected_physical_replacements=[])
                st['bodies'].append(row)
                for level in (0,3):row['endpoint_disk_certificates'].append(fit(P[level]))
                caps=row['endpoint_disk_certificates']
                if all(caps):
                    h=min(Q(v['radius']) for v in caps);row['common_certified_hull_radius']=str(h)
                    for spec in windows(labs,h):
                        spec.update(whole_material_ratio_lower=cert['material_over_whole_D_lower'],
                                    whole_unlabelled_ratio_lower=cert['image_over_whole_D_lower'],
                                    whole_initial_diameter_upper=str(du))
                        row['connected_physical_replacements'].append(spec)
                        repaired=set(map(tuple,spec['repaired_original_sites']))
                        spec['repaired_original_ray_counts_at_each_endpoint']=[sum(tuple(a) in repaired for a in v['witness']['labels'])
                                                                              for v in sorted(old,key=lambda x:x['time'])]
                        spec['two_actual_endpoint_annulus_grids']=observe(model,P,caps,spec,float(np.nextafter(float(du),np.inf)))
            finally:
                st['exclusive_scientific_ns']+=perf_counter_ns()-tick;save()
    st['complete']=True;save()
    print('R940B1_REAL_HULL_DISKS_AND_INITIAL_AREA',json.dumps(dict(complete=True,bodies=[dict(body=r['body'],
        area=r['area_check'],radii=[d['radius'] if d else None for d in r['endpoint_disk_certificates']],
        physical_patches=[dict(kind=c['kind'],area_over_pi=c['material_area_over_pi'],
        repaired_ray_count=len(c['repaired_original_sites'])) for c in r['connected_physical_replacements']])
        for r in st['bodies']],exclusive_scientific_ns=st['exclusive_scientific_ns'])),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('parent','seven','out'):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.parent,a.seven,a.out)
