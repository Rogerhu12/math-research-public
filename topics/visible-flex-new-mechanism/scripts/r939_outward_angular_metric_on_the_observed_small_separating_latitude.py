"""Enclose the original 27-angle R935 frozen G at one material circle for every possible positive mass calibration."""
import argparse,hashlib,json,time
from fractions import Fraction as Q
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import I,interval,PI
from r930_directed_full_orbit_gram_and_corrected_curvatures import ZERO,ONE,union
from r933_directed_shared_hermite_and_fourier_density import (
    Piecewise,scalar,real,total,product,composition,coefficient_row,fourier)
from r935_analytic_hard_Hermite_data_on_the_R937_core import exact_density
from r935_directed_area_on_the_shared_r937_core import original
from r935_directed_common_material_disk_interpolant import spline
from r935_direct_public_search_on_the_shared_open_wings import PublicRun
from r935_two_true_hard_wings_and_one_calibrated_core_metric import World
from r935_fixed_determinant_angular_disk_centers import FrozenTarget
from r885_complete_named_scientific_operands import raw,sha,put

SOURCE='c4b5a3a3a4109eaeddb24d070fd106d21df53a52e909f1209d41f6c2d0fa5216'
LIMIT=Q(3,1000)


def window(a,b,e):
    s={(3,0):real(10),(4,0):real(-15),(5,0):real(6)}
    if b<=e:return composition(s,a/e,(b-a)/e)
    if a>=1-e:return composition(s,(1-a)/e,-(b-a)/e)
    return scalar(1)


def table(W,y):
    data=W.density_data();delta=Q(float(W.rule['delta']))
    V=exact_density(dict(cuts=data['uncalibrated_cuts'],receipt=data['receipt']),delta)
    e=Q(float(data['calibration']['epsilon']));h=Q(float(W.rule['edge_window']))
    if not 0<y<h:raise ValueError('selected circle is outside the original entry window')
    cuts=sorted(set(V.cuts)|{e,1-e,h,1-h})
    V=V.refined(cuts);U=[[],[],[]];M=[[],[],[]];B=[[],[],[]]
    for a,b,f in zip(cuts[:-1],cuts[1:],V.fields,strict=True):
        w=window(a,b,e);sel=window(a,b,h);ow=total(scalar(1),{k:(-x,-z) for k,(x,z) in w.items()})
        v=total(f,scalar(-delta))
        vals=[total(scalar(delta),product(v,product(ow,ow))),product(v,product(ow,w)),product(v,product(w,w))]
        for u,m,bb,z in zip(U,M,B,vals,strict=True):
            row=coefficient_row(z)
            u.append(z);m.append(row);bb.append(product(row,sel))
    radial=interval(y);out=[]
    for u,m,b in zip(U,M,B,strict=True):
        f=Piecewise(cuts,u);m=Piecewise(cuts,m);b=Piecewise(cuts,b)
        weight=b.column[0][0]
        if weight.lo<=0:raise ArithmeticError('positive global calibration basis integral unresolved')
        col={k:z for k,z in f.column.items() if k}
        out.append(dict(U=f,m=m.at(radial,ZERO,'integral'),b=b.at(radial,ZERO,'integral'),col=col,W=weight))
    z=y/h
    return out,z**3*(10+z*(-15+6*z))


def ratio(nums,dens,weights):
    terms=[n/d for n,d in zip(nums,dens,strict=True) if d.lo>0]
    hull=union(terms) if len(terms)==len(nums) else None
    den=sum((a*b for a,b in zip(weights,dens,strict=True)),ZERO)
    if den.lo>0:
        k=sum((a*b for a,b in zip(weights,nums,strict=True)),ZERO)/den
        if hull is None:return k
        return I(max(hull.lo,k.lo),min(hull.hi,k.hi))
    if hull is None:raise ArithmeticError('basis denominator remains unresolved')
    return hull


def cell(data,y,s,p,z,count,disk):
    weights=[z.sq(),2*z*(ONE-z),(ONE-z).sq()]
    w=[v['W'] for v in data]
    def col(kind):return ratio([fourier(v['col'],p,kind) for v in data],w,weights)
    value=col('value');der=col('angle_derivative')
    alpha=p+s*col('angle_primitive')/(2*PI)
    ids=[j for j in range(count) if
         -((alpha.lo-Q(j,count)).numerator//-(alpha.lo-Q(j,count)).denominator)
         <= (alpha.hi-Q(j,count)).numerator//(alpha.hi-Q(j,count)).denominator]
    if not ids:return [],None
    n_over_m=ONE+s*value
    if n_over_m.lo<=0:raise ArithmeticError('angular derivative needs subdivision')
    # Every U is a nonnegative scalar multiple of the same three stored polynomial bases.
    # Weighted ratio and independent basis hulls are both valid over this complete parameter interval.
    target=[a['m']+value*a['b'] for a in data]
    def difference(x):
        return [d['U'].at(interval(x),p,'integral')-t for d,t in zip(data,target,strict=True)]
    def sign_range(diffs):
        h=union(diffs)
        total_weight=sum(weights,ZERO)
        if total_weight.lo<=0:return h
        avg=sum((a*b for a,b in zip(weights,diffs,strict=True)),ZERO)/total_weight
        return I(max(h.lo,avg.lo),min(h.hi,avg.hi))
    a=y/16;b=4*y
    if sign_range(difference(a)).hi>=0 or sign_range(difference(b)).lo<=0:
        raise ArithmeticError('positive one-sided radial bracket unresolved')
    lo=a;hi=b
    for _ in range(10):
        v=(lo+hi)/2
        if sign_range(difference(v)).hi<0:lo=v
        else:hi=v
    xmin=lo;lo=a;hi=b
    for _ in range(10):
        v=(lo+hi)/2
        if sign_range(difference(v)).lo>0:hi=v
        else:lo=v
    x=I(xmin,hi)
    dx=ratio([d['b']*der-d['U'].at(x,p,'integral','angle_derivative') for d in data],
             [d['U'].at(x,p) for d in data],weights)
    S=original(x,p)
    g=sum(((S[2][j]+dx*S[1][j]).sq() for j in range(3)),ZERO)/(n_over_m.sq()*disk)
    return ids,g


def source(path):
    with ZipFile(path) as z:
        names=[n for n in z.namelist() if n.split('/')[-1]=='summary.json']
        if len(names)!=1:raise ValueError('ambiguous source')
        s=z.read(names[0])
    if hashlib.sha256(s).hexdigest()!=SOURCE:raise ValueError('wrong parent')
    return json.loads(s)


def run(cfg,path):
    out=Path(cfg['output']);out.mkdir(parents=True,exist_ok=True)
    old=source(path);fixed=old['frozen'];material=old['frozen_sha256']
    if sha(raw(fixed))!=material:raise ValueError('wrong frozen identity')
    literal=old['stages'][3]['true_all_Gram'][0]
    y=Q(float(literal['location'][0]));taken=Q(float(literal['physical_at_worst']['M'][1][1]))
    st=dict(target=material,y=str(y),literal_G=str(taken),literal_below_limit=taken<=LIMIT,
            analytic_exclusion=False,levels=[],calibration_domain='all positives 1+lambda, including limiting endpoints')
    save=lambda:put(out/'summary.json',st)
    save()
    book=PublicRun(cfg['seconds']+60,500);start=time.monotonic()
    ref={k:v for k,v in fixed.items() if k!='material_disk_selection'}
    if any(ref['q']) or any(ref['area']) or ref['fit_rule']['winding'] or ref['fit_rule']['target_angles']!=27:
        raise ValueError('this proof requires the actual zero spatial/redistribution/twist and 27-angle reference')
    W=World(book,ref);d=fixed['material_disk_selection']
    oldM=np.asarray(literal['physical_at_worst']['M'],float)
    L=np.linalg.cholesky(FrozenTarget(W,d).reference(np.array([float(y)]))['M'][0]);replayed=L@L.T
    if not np.array_equal(replayed,oldM):
        st.update(status='public numeric reconstruction differed from original circle',original_M=oldM.tolist(),replayed_M=replayed.tolist());save();return
    st['original_material_circle_reproduced_bitwise']=True;save()
    data,s=table(W,y);disk=spline(interval(y),d['knots'],d['v_ratio'])
    if disk.lo<=0:raise ValueError('nonpositive frozen material ratio')
    st['disk_ratio']=[str(disk.lo),str(disk.hi)];save()
    for nang,nz in cfg['subdivisions']:
        runs=[];complete=True
        for i in range(nz):
            z=I(Q(i,nz),Q(i+1,nz));hi=[None]*27;errors=[]
            for j in range(nang):
                if time.monotonic()-start>cfg['seconds']:
                    st['status']='time budget at parameter and angle cell';st['pending']=[nang,nz,i,j];save();return
                rawp=I(Q(j,nang),Q(j+1,nang))
                try:ids,g=cell(data,y,s,rawp,z,27,disk)
                except (ValueError,ArithmeticError) as ex:
                    errors.append([j,str(ex)]);continue
                for index in ids:hi[index]=g.hi if hi[index] is None else max(hi[index],g.hi)
            ok=not errors and all(x is not None for x in hi)
            upper=sum(hi,Q(0))/27 if ok else None
            runs.append(dict(parameter=i,angular_errors=errors,individual=[str(v) if v is not None else None for v in hi],
                             mean_upper=str(upper) if ok else None,passes=bool(ok and upper<=LIMIT)))
            complete=complete and runs[-1]['passes']
            st['current']=[nang,nz,i,runs[-1]];save()
        st['levels'].append(dict(angle_cells=nang,calibration_cells=nz,parameters=runs,complete=complete));save()
        print('directed level',nang,nz,'complete',complete,'upper',[z['mean_upper'] for z in runs],flush=True)
        if complete:st['analytic_exclusion']=True;break
    st['status']='all programmed partitions completed';save()
    print('source material',material,'y',str(y),'literal',str(taken),'analytic_exclusion',st['analytic_exclusion'],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True);p.add_argument('--archive',type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_bytes()),a.archive)
