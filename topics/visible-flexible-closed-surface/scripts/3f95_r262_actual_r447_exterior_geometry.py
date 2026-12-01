"""Pay the four exterior charts of a truly fitted R447 native exterior on all phases."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec,spec_from_file_location
import json
from pathlib import Path

import numpy as np


def module(name):
    path=Path(__file__).with_name(name+'.py')
    spec=spec_from_file_location(name,path)
    value=module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


B=module('3f95_short_waist_cooriented_child_cover')
M=module('3f95_short_waist_cooriented_correlated').M
T,S,I,rat=B.T,B.S,B.I,B.rat
TUBE=Q(59,160)
DIAM=10*TUBE
KCAP=Q(267,100)
AXIS=Q(69,80)
NAMES=('curvature_sylvester','support','offset_factor','position_squared',
       'rho','signed_radial_component','second_derivative_material')
MINIMUM=(True,True,False,False,True,True,False)


def extrema(old,v):
    if old is None:return list(v)
    return [(min if low else max)(a,b) for a,b,low in zip(old,v,MINIMUM)]


def per_row(values):
    return np.array([np.min(v.l,axis=1) if lower else np.max(v.h,axis=1)
                     for v,lower in zip(values,MINIMUM)]).T


def geometry(phys,alpha,sgn,delta):
    cn,sn=alpha
    r,rv,rvv,z,zv,zvv,b,bv,bvv,c,cv,cvv=phys
    ep=rat(S.eps)
    raw=((r-3*ep*b*cn,ep*b*sn,z+ep*c*cn),
         (rv-3*ep*bv*cn,ep*bv*sn,zv+ep*cv*cn),
         (8*ep*b*sn,r,-3*ep*c*sn),
         (rvv-3*ep*bvv*cn,ep*bvv*sn,zvv+ep*cvv*cn),
         (8*ep*bv*sn,rv,-3*ep*cv*sn),
         (24*ep*b*cn-r,8*ep*b*sn,-9*ep*c*cn))
    p,v,u,a,m,l=[B.H.plus(x,y) for x,y in zip(raw,delta)]
    normal=S.cross(u,v)
    area=S.norm2(normal).sqrt()
    normal=[sgn*item/area for item in normal]
    e,g,f=S.norm2(v),S.norm2(u),S.dot(v,u)
    ll,mm,nn=[S.dot(t,normal) for t in (a,m,l)]
    k=rat(KCAP)
    gates=[]
    for sign in (-1,1):
        d0,d1,cross=k*e+sign*ll,k*g+sign*nn,k*f+sign*mm
        gates.extend([d0,d0*d1-cross.square()])
    curvature=I(np.minimum.reduce([entry.l for entry in gates]),
                np.maximum.reduce([entry.h for entry in gates]))
    rho=S.norm2(p[:2]).sqrt()
    support=S.dot(p,normal)-rat(AXIS)*S.dot(p[:2],normal[:2])/rho
    offset=rat(AXIS)*(p[0]*normal[1]-p[1]*normal[0]).square()/S.powi(rho-rat(TUBE),3)
    # Coordinates s,u, where s is bare meridian arclength; fix the scale
    # r at the evaluation point in the smooth angular coordinate. This is
    # an ambient Hessian bound for the perturbation comparison, not II.
    speed=(rv.square()+zv.square()).sqrt()
    speed_v=(rv*rvv+zv*zvv)/speed
    ss=[aa/speed.square()-vv*speed_v/S.powi(speed,3) for aa,vv in zip(a,v)]
    su=[mm/(speed*r) for mm in m]
    uu=[vv/r.square() for vv in l]
    mag=lambda y:S.norm2(y).sqrt()
    mixed=mag(su)
    pp,qq=mag(ss),mag(uu)
    hess=I(np.maximum(pp.l,qq.l),np.maximum(pp.h,qq.h))+mixed
    return per_row((curvature,support,offset,S.norm2(p),rho,p[0],hess))


def run(field,rad0,angle0,arc,levels):
    with np.load(field,allow_pickle=False) as z:
        if (str(z['physical_parent'])!='13b7ec9a' or str(z['target'])!='R395-original-angular-mean'
                or int(z['equator_multiplicity'])!=3):
            raise ValueError('foreign fitted native exterior')
    if rad0%1000 or angle0%2 or arc<rad0 or levels<1:
        raise ValueError('initial mesh must include all branch cuts')
    mat=B.W.compute(field)
    co=T.Coeff(field,arc)
    # A partial original arclength cell is covered with the true speed.
    M.exact_at(co.arc)
    if co.sha!=mat['field']:raise ValueError('material and shape archives differ')
    root=S.F.Bound()
    hmax=float(rat((DIAM/2)**2).l)
    rmin=float(rat(TUBE).h)
    axis=float(rat(AXIS).h)
    pending={(j,half):list(range(rad0)) for j in range(4) for half in range(2)}
    paid_stats=None;mass=Q();history=[];points=0
    for lev in range(levels):
        rad,n=rad0*2**lev,angle0*2**lev
        next_rows={};paid_here=0;failed_stats=None
        for (j,half),rows in pending.items():
            up,flat=j in (0,2),j>=2
            sign=-1 if up else 1
            az=T.angle_table(n,co.ks,half,0)
            angles=tuple(S.D.trig_table(n,3,cos)*((-1)**(half*3)) for cos in [True,False])
            groups={}
            for i in rows:
                lo,hi=Q(i,rad),Q(i+1,rad)
                groups.setdefault((hi<=S.d,hi<=Q(21,100),lo>=Q(706,1000) and hi<=Q(906,1000)),[]).append(i)
            for (early,low,cap),ids in groups.items():
                for off in range(0,len(ids),8):
                    batch=ids[off:off+8]
                    sub=[(Q(i,rad),Q(i+1,rad)) for i in batch]
                    v=S.rows([S.box(l,h) for l,h in sub])
                    if flat:phys=list(S.flat(v))
                    else:
                        bounds=[root.enclose(l,h) for l,h in sub]
                        y,b=[S.rows([S.box(*z) for z in data]) for data in zip(*bounds)]
                        phys=list(S.physical(v,y,b,True,early))
                    if not up:
                        for k in (3,4,5,9,10,11):phys[k]=-phys[k]
                    entering=T.jets(co.params(sub,phys,up,flat),az)
                    base=B.physical(B.extra(phys,v,flat,low,cap),*angles)
                    stats=geometry(phys,angles,sign,[B.H.plus(a,b) for a,b in zip(entering,base)])
                    points+=len(batch)*n
                    for i,w in zip(batch,stats):
                        if not np.isfinite(w).all():
                            raise ArithmeticError('nonfinite native shape enclosure')
                        if w[0]>0 and w[1]>rmin and w[2]<2 and w[3]<hmax and w[4]>rmin and w[5]>axis:
                            mass+=Q(1,rad)
                            paid_here+=1
                            paid_stats=extrema(paid_stats,w)
                        else:
                            next_rows.setdefault((j,half),[]).extend((2*i,2*i+1))
                            failed_stats=extrema(failed_stats,w)
        bad_count=sum(len(x) for x in next_rows.values())//2
        if mass+Q(bad_count,rad)!=8:raise ArithmeticError('exterior half-circle partition lost mass')
        item=dict(level=lev,rad=rad,angle_cells_per_half=n,paid_rows=paid_here,
                  remaining_rows=bad_count,paid_mass=str(mass),failed_extrema=failed_stats)
        history.append(item);print(json.dumps(dict(stage='fitted-native-shape-partition',**item)),flush=True)
        pending=next_rows
        if not pending:break
    return dict(field=co.sha,native_archive=mat['archive'],source=sha256(Path(__file__).read_bytes()).hexdigest(),
        complete_active_exterior=not pending,complete_width=str(mass),total_tests=points,
        exterior_bounds=dict(zip(NAMES,paid_stats)) if paid_stats is not None else None,
        tube_radius=str(TUBE),native_curvature_ceiling=str(KCAP),diameter_cap=str(DIAM),
        triangle_rms_lower=mat['triangle_rms_lower'],triangle_pass=Q(mat['triangle_rms_lower'])>DIAM/20,
        all_phases_by_native_rotation=True,history=history)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--exterior',required=True,type=Path)
    p.add_argument('--rad',type=int,default=1000)
    p.add_argument('--angles',type=int,default=192)
    p.add_argument('--arc',type=int,default=16000)
    p.add_argument('--levels',type=int,default=5)
    a=p.parse_args()
    out=run(a.exterior,a.rad,a.angles,a.arc,a.levels)
    print(json.dumps(out,sort_keys=True,allow_nan=False),flush=True)
    if not out['complete_active_exterior'] or not out['triangle_pass']:
        raise SystemExit(1)
