"""Evaluate both sides of the actual offset tests on complete material caps.

Signed dihedrals and a mixed star are measured on the given triangles only.
A separate rational direction cover proves a necessary movement for any
smooth realization retaining the specified marked positions near each cloud.
"""
from pathlib import Path
from fractions import Fraction
import argparse,json
import numpy as np
from scipy.spatial import ConvexHull,QhullError
import r940_bound_the_true_spatial_displacement_needed_to_round_three_large_terminal_positive_stadium_caps_to_the_required_normal_radius as directed

def length(a):return np.linalg.norm(a,axis=-1)
def unit(a):return a/np.maximum(length(a)[...,None],1e-30)
def normal_cloud(x,area_normal):
    normals=[];score=[];r=float(directed.R)
    for i in range(len(x)):
        d,ids=directed.chords(x,i)
        p=2*r*d/np.maximum(np.sum(d*d,axis=1)[:,None],1e-30)
        n=area_normal[i];c=float(np.max(abs(p@n),initial=0))
        if len(p)>=3:
            try:
                h=ConvexHull(np.vstack((p,-p)));raw=h.equations[:,:3];ds=-h.equations[:,3]/length(raw)
                j=np.argmin(ds);n=unit(raw[j]);c=ds[j]
            except QhullError:
                U,S,V=np.linalg.svd(p,full_matrices=True);n=V[-1];c=float(np.max(abs(p@n),initial=0))
        elif len(p)>0:
            U,S,V=np.linalg.svd(p,full_matrices=True);n=V[-1];c=float(np.max(abs(p@n),initial=0))
        if n@area_normal[i]<0:n=-n
        normals.append(n);score.append(c)
    return np.array(normals),np.array(score)

def ordered(x,n):
    d=x[None,:,:]-x[:,None,:];sq=np.sum(d*d,axis=-1);R=float(directed.R)
    result={}
    for a in (-1,1):
        v=sq+2*a*R*np.sum(d*n[:,None,:],axis=-1);np.fill_diagonal(v,np.inf)
        ij=np.unravel_index(np.argmin(v),v.shape);result[f'ordinary_{a}']=[float(v[ij]),list(map(int,ij))]
        v=np.sum((d+a*R*(n[:,None,:]+n[None,:,:]))**2,axis=-1)-4*R**2
        np.fill_diagonal(v,np.inf);ij=np.unravel_index(np.argmin(v),v.shape)
        result[f'opposite_{a}']=[float(v[ij]),list(map(int,ij))]
    return result

def rough(x,faces):
    v=x[faces];cr=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);fn=unit(cr)
    area=np.zeros_like(x);angles=np.zeros(len(x));edges={};badstar=[set() for p in x]
    for j in range(3):
        np.add.at(area,faces[:,j],cr)
        a=v[:,(j+1)%3]-v[:,j];b=v[:,(j+2)%3]-v[:,j]
        np.add.at(angles,faces[:,j],np.arctan2(length(np.cross(a,b)),np.sum(a*b,axis=1)))
        for f,(i,k,o) in enumerate(faces[:,[j,(j+1)%3,(j+2)%3]]):
            edges.setdefault(tuple(sorted((i,k))),[]).append((f,o))
    bd=set();records=[]
    for (i,k),adj in edges.items():
        if len(adj)==1:bd|={i,k};continue
        if len(adj)!=2:raise ValueError('edge incidence')
        (a,o),(b,p)=adj
        side=fn[a]@(x[p]-x[i]);angle=np.arctan2(length(np.cross(fn[a],fn[b])),fn[a]@fn[b])
        sign=(1 if side<0 else -1) if angle>1e-6 else 0
        if sign:badstar[i].add(sign);badstar[k].add(sign)
        records.append((i,k,a,b,sign*angle,side))
    pos=np.array([i for i in range(len(x)) if i not in bd and 2*np.pi-angles[i]>1e-6],int)
    return unit(area),np.array(records),pos,np.array([len(badstar[i])==2 for i in pos])

def run(path,out):
    z=np.load(path);x=z['x'];old=z['x0'];f=z['faces'];name=path.name[:-len('-material-continued.npz')]
    area,di,pos,mixed=rough(x,f);initial_area,initial_di,initial_pos,initial_mixed=rough(old,f)
    n,score=normal_cloud(x,area);n0,c0=normal_cloud(old,initial_area)
    info=dict(name=name,vertices=len(x),marks=z['marks'].tolist(),
        max_clearance=float(max(score)),initial_max_clearance=float(max(c0)),failed_any_direction=int(np.sum(score>1+1e-8)),
        initial_failed_any_direction=int(np.sum(c0>1+1e-8)),face_estimate=ordered(x,area),best_ordinary_directors=ordered(x,n),
        positive_stars=len(pos),mixed_positive=int(sum(mixed)),initial_mixed_positive=int(sum(initial_mixed)),
        min_signed_dihedral=float(di[:,4].min()),max_signed_dihedral=float(di[:,4].max()))
    top=np.argsort(score)[-min(50,len(x)):]
    best=(0.,-1)
    for i in top:
        if score[i]<=1:continue
        d,_=directed.chords(x,i);lo=0.;hi=.4
        for _ in range(22):
            mid=(lo+hi)/2
            if directed.clearance(d,mid)>1:lo=mid
            else:hi=mid
        best=max(best,(lo,int(i)))
    if best[1]>=0:
        for scale in (.85,.7,.5,.25):
            delta=Fraction(int(best[0]*scale*1e7),10**7)
            try:proof=directed.rational_box(x,best[1],delta,name,out);break
            except ValueError:
                if scale==.25:raise
        info.update(verified_delta=float(delta),witness_vertex=int(best[1]),proof=proof)
    np.savez_compressed(out/(name+'-all-ordered-geometry.npz'),x=x,ids=z['ids'],n=n,score=score,area_normals=area,
        dihedrals=di,positive_material_vertices=pos,mixed=mixed,initial_dihedrals=initial_di,initial_n=n0,initial_score=c0)
    return info
def main(args):
    args.out.mkdir(parents=True,exist_ok=True);rows=[]
    files=sorted(args.inputs.rglob('*-material-continued.npz'))
    if len(files)!=4:raise ValueError(('need all four material fields',len(files)))
    for f in files:
        v=run(f,args.out);rows.append(v)
        print('TRUE_MATERIAL_CAP_GEOMETRY',json.dumps(v),flush=True)
        (args.out/'four-true-material-cap-balls-and-stars.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--inputs',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    main(p.parse_args())
