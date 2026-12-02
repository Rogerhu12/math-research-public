"""Read two true-rim addresses in the returned physical shoulder and estimate the intrinsic curvature jet."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path
import time

import numpy as np


EXPECTED = {
    'cloud': '2d41d7d918d4fde56076d3cf0e2777ba607b1da60c10bd403883f9b371706732',
    'shoulder_return': '66bf6184d83ce8cfe1d0201f6ed497f76e518e759ae72a587dda923e1d43dd4b',
    'shoulder': '0f1745c67501d25016609307555d9942a12c00d83ecbc5fb23523a38770a903d',
    'graft': '8adf343032fc4a71349952752478d94bcb91944b8d55abb6cadeb169d57a55c8',
}


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def true_chord_lower(path,row):
    ids=row['diameter_sources']['true_extreme_node_pair']
    with np.load(path,allow_pickle=False) as z:
        ns=int(z['ns']);nu=int(z['nu']);U=int(z['grid_denominator'])
        C=z['centers_grid'].reshape(ns,nu,3);n=z['normals_grid'].reshape(ns,nu,3)
        r=Fraction.from_float(float(z['support_radius']));w=Fraction(*map(int,z['halfwidth_fraction']))
        inner=Fraction(row['protected_true_width']);d=int(z['error_denominator'])
        err=(int(z['center_node_error_numerator'])+r*int(z['normal_node_error_numerator']))/d
        if not (0<inner<=w and len(ids)==2 and all(0<=i<2*ns for i in ids) and err>=0):
            raise ValueError('Invalid protected diameter addresses')
        X=[]
        for i in ids:
            j=i%ns;u=inner if i<ns else -inner
            left=(1-u/w)/2
            X.append([(left*(int(C[j,0,k])+r*int(n[j,0,k]))+
                       (1-left)*(int(C[j,-1,k])+r*int(n[j,-1,k])))/U for k in range(3)])
    sq=sum((a-b)**2 for a,b in zip(*X))
    scale=1<<70
    lower=Fraction(isqrt((sq.numerator*scale**2)//sq.denominator),scale)-2*err
    if lower<=0:raise ValueError('Protected chord lower is not positive')
    return lower


def fixed_rim_bounds(data,inner,outer,diameter):
    rows=[]
    select={name:np.flatnonzero(np.abs(data['u'])==w) for name,w in [('protected',inner),('outer',outer)]}
    xyz=data['x'];s=data['s'];u=data['u'];normal=data['normal']
    for sources,A in select.items():
        for targets,B in select.items():
            dx=xyz[B][None,:,:]-xyz[A][:,None,:]
            ds=np.einsum('abc,abc->ab',dx,dx)
            normalA=normal[A]/np.linalg.norm(normal[A],axis=1)[:,None]
            nproj=np.abs(np.einsum('abc,ac->ab',dx,normalA))
            R=np.full_like(ds,np.inf)
            mask=(ds>0)&(nproj>0)&(A[:,None]!=B[None,:])
            np.divide(ds,2*nproj,out=R,where=mask)
            ia,ib=np.unravel_index(np.argmin(R),R.shape)
            if not np.isfinite(R[ia,ib]):raise ValueError('No nontrivial frozen two-point chord')
            a,b=int(A[ia]),int(B[ib])
            rows.append(dict(source=sources,target=targets,addresses=[a,b],s=list(map(float,s[[a,b]])),
                u=list(map(float,u[[a,b]])),physical_points=xyz[[a,b]].tolist(),source_normal=normalA[ia].tolist(),
                distance_squared=float(ds[ia,ib]),absolute_normal_projection=float(nproj[ia,ib]),
                sampled_federer_upper=float(R[ia,ib]),ratio_to_true_protected_Dlower=float(R[ia,ib]/float(diameter))))
    same=[]
    for sign in (-1,1):
        A=np.flatnonzero(u==sign*inner);B=np.flatnonzero(u==sign*outer)
        A=A[np.argsort(s[A])];B=B[np.argsort(s[B])]
        if len(A)!=len(B) or not np.array_equal(s[A],s[B]):raise ValueError('Unmatched physical shoulder stations')
        z=data['z'][B];val=np.full_like(z,np.inf)
        np.divide(((outer-inner)**2+z*z)*np.sqrt(1+inner*inner),2*abs(z),out=val,where=z!=0)
        j=int(np.argmin(val))
        same.append(dict(side=sign,s=float(s[A[j]]),addresses=[int(A[j]),int(B[j])],outer_z=float(z[j]),
                         sampled_true_column_formula=float(val[j]) if np.isfinite(val[j]) else None))
    return dict(all_oriented_classes=rows,minimum_sample=min(rows,key=lambda row:row['sampled_federer_upper']),
                paired_true_column_sources=same,applicability='Any shoulder preserving the protected and outer positions and tangent planes has the Federer restriction at the true addresses. The listed frozen chords and normals are floating and require independent directed restoration for a rigorous exclusion.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in EXPECTED:
        parser.add_argument('--'+name.replace('_','-'), required=True)
    parser.add_argument('--output',required=True)
    args=parser.parse_args()
    start=time.perf_counter_ns()
    for key, expected in EXPECTED.items():
        if digest(getattr(args,key))!=expected:
            raise ValueError('Unexpected input '+key)
    sh=json.loads(Path(args.shoulder_return).read_text())
    gr=json.loads(Path(args.graft).read_text())
    if sh['source_graft_sha256']!=EXPECTED['graft']:
        raise ValueError('Shoulder belongs to another surface')
    records=[x for x in sh['rows'] if x['state_sha256']==EXPECTED['shoulder']]
    if len(records)!=1:
        raise ValueError('Expected a single actual physical stage')
    rec=records[0]
    i,w,b=rec['protected_width'],rec['width'],rec['profile_bias']
    def rational_float(x):
        return float(Fraction(x))
    match=[q for q in gr['exact_true_ribbon_replacement']
           if q['genuine_C2_closed_torus_exactly_contains_marked_ribbon'] and
           rational_float(q['protected_true_width'])==i and rational_float(q['shoulder_width'])==w]
    if len(match)!=1 or not 0<i<w:
        raise ValueError('Ambiguous genuine seam')
    if gr['input_addresses']['cloud']!=EXPECTED['cloud']:
        raise ValueError('True diameter cloud belongs to another graft')
    diam=true_chord_lower(args.cloud,match[0])
    cubic=(-60+6*b)/(w-i)**3
    output=dict(inputs=EXPECTED,protected=i,outer=w,profile_bias=b,cubic=cubic,rows=[])
    output['true_protected_chord_Dlower']=str(diam)
    with np.load(args.shoulder,allow_pickle=False) as data:
        output['fixed_rim_federer']=fixed_rim_bounds(data,i,w,diam)
        for sign in (-1,1):
            ids=np.flatnonzero(data['u']==sign*i)
            if len(ids)!=rec['ns'] or len(np.unique(data['s'][ids]))!=len(ids):
                raise ValueError('Missing addressed genuine-rim row')
            ids=ids[np.argsort(data['s'][ids])]
            if (np.max(np.abs(data['cutoff_value'][ids]-1))>1.e-14 or
                np.max(np.abs(data['z'][ids]))>1.e-11):
                raise ValueError('Source rows are not protected jet endpoints')
            g=data['entropy_vertical_at_root'][ids]
            if np.min(g)<=0:
                raise ValueError('Nonpositive physical root gradient')
            p=data['entropy_at_true_point'][ids]
            kap=data['IIss'][ids]/np.sqrt(1+i*i)
            jumps=cubic*kap*p/(g*(1+i*i))
            endpoints=[]
            for j in [int(np.argmin(jumps)),int(np.argmax(jumps))]:
                endpoints.append(dict(index=int(ids[j]),s=float(data['s'][ids[j]]),u=sign*i,
                    spline_curvature=float(kap[j]),entropy_value=float(p[j]),vertical_gradient=float(g[j]),
                    intrinsic_K_jump=float(jumps[j])))
            output['rows'].append(dict(sign=sign,n=len(ids),extreme_witnesses=endpoints,
                range=float(np.ptp(jumps)),min_g=float(g.min()),max_protected_root_offset=float(np.max(abs(data['z'][ids])))))
    output.update(scope='Floating physical stored jets in the source spline frame. This does not certify the absence of a Killing action or change the actual shape.',science_ns=time.perf_counter_ns()-start)
    dst=Path(args.output);dst.mkdir(parents=True,exist_ok=True)
    (dst/'return.json').write_text(json.dumps(output,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n')
    print('ACTUAL_RIM_KILLING_JET_RETURN '+json.dumps(output,sort_keys=True),flush=True)


if __name__=='__main__':
    main()
