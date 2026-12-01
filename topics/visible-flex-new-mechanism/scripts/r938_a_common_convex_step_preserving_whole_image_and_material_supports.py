"""Revalue each retained material box on each new physical endpoint and optimize one common Cartesian mixture."""
import hashlib
import io
import json
import zipfile
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,down,up,total,negative_exponential
from r938_whole_position_boxes_for_the_registered_47_change_strong_sphere import material_shell
from r938_enclose_the_complete_corrected_terminal_image_of_the_actual_47_change_state import root,longest_axis
from r938_true_labels_and_interval_positions_on_the_33_change_signed_disk_sphere import SignedDiskPosition,support_points
from r938_rotation_cell_material_weights_and_their_cartesian_derivatives import integer_coordinates,matrix,controls
from r938_complete_rotation_cubes_for_registered_material_clouds import sylvester

def prior_cover(path,source):
    raw=Path(path).read_bytes()
    if len(raw)!=source['bytes'] or hashlib.sha256(raw).hexdigest()!=source['sha256']:
        raise ValueError('whole-position certificate archive differs')
    with zipfile.ZipFile(io.BytesIO(raw)) as f:
        def read(name):
            hit=[v for v in f.namelist() if Path(v).name==name]
            if len(hit)!=1:raise ValueError('missing unique '+name)
            return f.read(hit[0])
        cert=json.loads(read('result.json'));data=read('entire-cover-and-frontier.npz')
    if (cert['cover_sha256']!=source['cover_sha256'] or hashlib.sha256(data).hexdigest()!=source['cover_sha256']
        or not cert['success'] or cert['covered']!=1299 or cert['pending']!=0 or cert['proved_empty']!=537):
        raise ValueError('incorrect material partition')
    with np.load(io.BytesIO(data),allow_pickle=False) as z:
        if z['pending'].shape!=(0,7):raise ValueError('uncovered material')
        leaves=z['leaves'].copy()
    if leaves.shape!=(1299,8):raise ValueError('incomplete material cover')
    evidence=cert['material_and_center']
    return (leaves[:,0].astype(int),leaves[:,1:7].reshape(-1,3,2),
            np.array(evidence['selected_center']),float(cert['initial_tip_chord_lower']),
            float(evidence['whole_initial_and_two_label_material_test']['reference_diameter_upper']))

def directions(n=8):
    # One positive face for each possible largest coordinate, using the sign symmetry of width.
    if n<2 or n&(n-1):raise ValueError('dyadic direction faces required')
    vals=(2*np.arange(n)+1)/n-1.
    centers=[]
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]
        for a in vals:
            for b in vals:
                v=np.ones(3);v[j]=a;v[k]=b;centers.append(v)
    v=np.asarray(centers)
    return v,root(total(Box(v).sq(),axis=1).clip(0.,np.inf)).lo,1.-1./(n*n)

def radius_rows(models,bounds,centers):
    parts=[];positions=[]
    for first in range(0,len(bounds),64):
        b=bounds[first:first+64]
        radii=[];xyz=[]
        for m,c in zip(models,centers,strict=True):
            y=m.evaluate(b)
            if np.any(y.lo>y.hi) or not np.isfinite(y.lo).all() or not np.isfinite(y.hi).all():
                raise ArithmeticError('invalid terminal position box')
            r=root(total((y-Box(c)).sq(),1).clip(0.,np.inf))
            radii.append(r.hi);xyz.append(np.stack((y.lo,y.hi),axis=2))
        parts.append(np.column_stack(radii));positions.append(np.stack(xyz,axis=1))
    if parts:return np.concatenate(parts),np.concatenate(positions)
    return np.empty((0,len(models))),np.empty((0,len(models),3,2))

def choose_direction_extrema(positions,goal,limit):
    # This ranks cells for subdivision. The final outward width scan supplies the actual diameter bound.
    V,normlo,coslo=directions()
    score=np.zeros(len(positions))
    for j in range(positions.shape[1]):
        lo,hi=positions[:,j,:,0],positions[:,j,:,1]
        mid=(lo+hi)*.5;rad=(hi-lo)*.5
        center=mid@V.T;err=rad@abs(V).T
        high=center+err;low=center-err
        w=(high.max(axis=0)-low.min(axis=0))/(normlo*coslo)
        for k in np.flatnonzero(w>goal):
            for support in (high[:,k],-low[:,k]):
                n=min(5,len(support));idx=np.argpartition(support,-n)[-n:]
                gap=np.maximum(0.,support.max()-support[idx])
                priority=(w[k]-goal)*np.maximum(5.e-5,err[idx,k])/(1.+50*gap)
                np.maximum.at(score,idx,priority)
    good=np.flatnonzero(score>0.)
    return good[np.argsort(-score[good])[:limit]]

def image_table(models,centers,cover,extra,goal=None):
    depths,boxes,_,chord,_=cover
    negative_exponential.fine=False
    R,positions=radius_rows(models,boxes,centers);spent=0
    while spent+2<=extra:
        bad=np.flatnonzero(R.max(axis=1)>=chord/2-.00015)
        limit=min(96,(extra-spent)//2)
        ids=bad[np.argsort(-R[bad].max(axis=1))[:limit]]
        if len(ids)==0 and goal is not None:ids=choose_direction_extrema(positions,goal,limit)
        if len(ids)==0:break
        kill=np.ones(len(boxes),dtype=bool);kill[ids]=False
        children=[];cd=[]
        for i in ids:
            b=boxes[i];j=longest_axis(b);l,h=b[j];mid=l+(h-l)/2
            if not l<mid<h:raise ArithmeticError('unresolved material box at machine resolution')
            for end in (0,1):
                child=b.copy();child[j,end]=mid;children.append(child);cd.append(depths[i]+1)
        children=np.array(children);cd=np.array(cd);spent+=len(cd)
        live=material_shell(children)
        rows,pos=radius_rows(models,children[live],centers)
        boxes=np.concatenate((boxes[kill],children[live]));depths=np.r_[depths[kill],cd[live]];R=np.vstack((R[kill],rows))
        positions=np.concatenate((positions[kill],pos))
    # XYZ was computed for the true physical field when bounding each occupied box. Use those same boxes.
    V,normlo,coslo=directions()
    widths=[]
    for j in range(len(models)):
        lo=positions[:,j,:,0];hi=positions[:,j,:,1]
        pp=Box(lo,hi)
        upper=[];lower=[]
        for v in V:
            dot=total(pp*Box(v),axis=1)
            upper.append(np.max(dot.hi));lower.append(np.min(dot.lo))
        widths.append(((Box(upper)-Box(lower))/Box(normlo)).hi)
    return depths,boxes,R,np.stack(widths,axis=1),coslo,spent

def component_supports(donor):
    result=[]
    for phase in ('selected','independent'):
        terminal=next(row for row in donor[phase] if row['time']==1.)
        for p in terminal['both_parities']['components']:
            mass=np.rint(np.array(p['weights'])*2**24).astype(int)
            result.append((p['parity'],None,p['material_labels'],mass.tolist()))
    return result

def cell_supports(donor):
    final=[v for v in donor.get('rotation_checks',()) if v['stage']=='final' and v['all_rotations_excluded']]
    if not final:return []
    chosen=min(final,key=lambda rec:sum(len(v['leaves']) for v in rec['proof_parts']))
    runs=[]
    for part,pf in zip(chosen['parts'],chosen['proof_parts'],strict=True):
        if pf['pending'] or part['parity']!=pf['parity']:raise ValueError('incomplete rigid-cell partition')
        supports={r['weight_index']:r for r in part['supports']}
        for axis,depth,index,key,method in pf['leaves']:
            d=supports[key]
            runs.append((pf['parity'],(axis,depth,tuple(index)),d['labels'],d['integer_masses']))
    return runs

def lower_on_cell(x,y,sign,cell,mass):
    scale,A,B=integer_coordinates(x,y)
    j=list(range(len(x)))
    def proves(v):
        H=matrix(A,B,scale,j,mass,Fraction(v,10**7),sign)
        return sylvester(H) or (cell is not None and min(controls(H,*cell))>0)
    a=0;b=10**7
    while b-a>1:
        u=(a+b)//2
        if proves(u):a=u
        else:b=u
    return Fraction(a,10**7)

def variance_upper(boxes0,boxes1,mass):
    if not any(mass):raise ValueError('zero support measure')
    base=Box(*boxes0);new=Box(*boxes1);d=new-base
    mid=(d.lo+d.hi)/2
    center=np.average(mid,axis=0,weights=mass)
    rr=total((d-Box(center)).sq(),1)
    weights=Box(np.asarray(mass,dtype=float))/sum(mass)
    return total(rr*weights,0).hi.item()

def material_rows(models,supports):
    cache={};out=[];negative_exponential.fine=True
    try:
        for sign,cell,labels,mass in supports:
            key=tuple(tuple(label) for label in labels)
            if key not in cache:cache[key]=[support_points(model,labels) for model in models]
            values=cache[key];h=[];direct=[]
            for j,(x,y,e0,e1,boxes) in enumerate(values):
                s=max(Fraction(0),lower_on_cell(x,y,sign,cell,mass)-Fraction(e0)-Fraction(e1))
                loss=0. if not j else variance_upper(values[0][-1]['terminal_boxes'],boxes['terminal_boxes'],mass)
                lower=s*s-Fraction(loss);v=float(lower)
                h.append(float(down(v)) if Fraction(v)>lower else v)
                direct.append(str(s))
            out.append(dict(parity=sign,cell=cell,labels=labels,masses=mass,affine_lower=h,direct_lower=direct))
    finally:negative_exponential.fine=False
    return out

class Endpoint:
    def __init__(self,cover,donor):
        self.cover=cover
        self.registration=donor['registration_basis_labels']
        self.disks=donor['normal_disk_centers']+donor['mobile_support_labels']
        self.global_supports=component_supports(donor);self.cells=cell_supports(donor)
        self.cache={}
    def model(self,coef):
        m=SignedDiskPosition(coef,self.registration,self.disks,{},'native')
        m.cached=self.cache
        return m
    def table(self,coefs,centers,budget,goal=None):
        models=[self.model(c) for c in coefs]
        d,b,R,width,coslo,spent=image_table(models,centers,self.cover,budget,goal)
        s=material_rows(models,self.global_supports+self.cells)
        return d,b,R,width,coslo,spent,s
    def strict(self,coef,center,budget,goal=None):
        d,b,R,width,coslo,spent,rows=self.table([coef],[center],budget,goal)
        chord=self.cover[3];diam=self.cover[4]
        root_lower={sign:max(Fraction(row['direct_lower'][0]) for row in rows if row['parity']==sign and row['cell'] is None) for sign in (-1,1)}
        for sign in (-1,1):
            c=[Fraction(row['direct_lower'][0]) for row in rows if row['parity']==sign and row['cell'] is not None]
            if c:root_lower[sign]=max(root_lower[sign],min(c))
        rad=R.max().item();amp=min(root_lower.values())
        diameter=min(2*Fraction(rad),Fraction(float(width.max()))/Fraction(coslo))
        delta=(Fraction(chord)-diameter)/2
        return dict(terminal_center=center.tolist(),terminal_radius_upper=rad,complete_revalued_leaves=len(d),
            additional_children=spent,diameter_upper=diam,initial_chord_lower=chord,image_lower=str(delta),
            terminal_diameter_upper=str(diameter),reversed_endpoint_registered_ratio_lower=str(amp/diameter),
            reversed_motion_sufficient_radius=str(diameter/10),reversed_endpoint_diameter_refinement_goal=goal,
            directional_width_upper=float(width.max()),direction_cosine_lower=coslo,
            material_lower=str(amp),material_ratio_lower=str(amp/Fraction(diam)),
            both_endpoint_tests=bool(delta>0 and 10*amp>3*Fraction(diam)),component_lowers={str(k):str(v) for k,v in root_lower.items()})
    def mix(self,coefs,centers,merit,budget):
        from itertools import product
        d,b,R,width,coslo,spent,rows=self.table(coefs,centers,budget)
        chord=self.cover[3];diam=self.cover[4]
        target=(Fraction(3,10)*Fraction(diam))**2
        scales=max(1.e-10,float(np.ptp(merit)));obj=(np.asarray(merit)-merit[0])/scales
        g={sign:[r for r in rows if r['parity']==sign and r['cell'] is None] for sign in (-1,1)}
        c={sign:[r for r in rows if r['parity']==sign and r['cell'] is not None] for sign in (-1,1)}
        options=lambda sign:[[r] for r in g[sign]]+([c[sign]] if c[sign] else [])
        best=None
        for left,right in product(options(-1),options(1)):
            H=np.array([r['affine_lower'] for r in left+right])
            for G,lim in ((R,chord/2),(width,coslo*chord)):
                U=np.vstack((G,-H))
                limits=np.r_[np.full(len(G),lim-2.e-7),np.full(len(H),-float(up(float(target)))-2.e-9)]
                fit=linprog(obj,A_ub=U,b_ub=limits,A_eq=np.ones((1,len(coefs))),b_eq=[1.],bounds=(0.,1.),method='highs')
                if fit.success and (best is None or fit.fun<best[0]):best=(fit.fun,fit.x)
        return (None if best is None else best[1],
                dict(material_rows=rows,leaf_count=len(d),additional_children=spent,
                     proposal_radius_uppers=R.max(axis=0).tolist(),on_diameter_upper=diam,on_initial_chord=chord),
                dict(depth=d,boxes=b,radii=R,centers=centers,directions=directions()[0],directional_widths=width,cosine_lower=coslo))
