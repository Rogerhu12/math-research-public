"""Native-span quadrature of the explicitly prescribed two-cap clamped preload.

Natural shape A. The writable cache holds the original R152 artifacts. Whole
upper-shoulder integrals are doubled by reflection. The entire cap lies in
the pointwise fixed region, so it contributes exactly zero. No minimization.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre

from q151_geometry import Q151Geometry,INNER,OUTER
from koiter import forms

D=(2.9798748+2.98005629)/2
WALL=.6
MODULUS=1300.
NU=.38
WIDTHS=(.025,.05,.1)
ANGLES=tuple(range(0,91,5))
FACES=('outer','inner')


def mask(s,shoulder_end,cap_length,width):
    width_model=width*D
    t=np.clip((shoulder_end+cap_length-s-.1*D)/width_model,0.,1.)
    w=t**3*(10+t*(-15+6*t))
    wp=-30*(t*(1-t))**2/width_model
    wpp=60*t*(1-t)*(1-2*t)/width_model**2
    return tuple(z[:,None,None] for z in (w,wp,wpp))


def blend(rest,phase,weights):
    w,wp,wpp=weights
    d=[b-a for a,b in zip(rest,phase)]
    y=[a+w*z for a,z in zip(rest,d)]
    y[1]+=wp*d[0]
    y[3]+=2*wp*d[1]+wpp*d[0]
    y[4]+=wp*d[2]
    return y


def rotate_shift(jets,n,turns):
    if not turns:
        return jets
    beta=turns*np.pi/4
    c,s=np.cos(beta),np.sin(beta)
    result=[]
    for vec in jets:
        v=np.roll(vec,turns*n//8,axis=1)
        x,y=v[...,0].copy(),v[...,1].copy()
        v[...,0],v[...,1]=c*x-s*y,s*x+c*y
        result.append(v)
    return result


def rule(geom,cap_length,order):
    # Source material distance on the shoulder equals L-s up to 5e-16.
    held=geom.L+cap_length-.1*D
    breaks=np.unique(np.r_[geom.rep.x,held,[held-d*D for d in WIDTHS]])
    assert len(breaks)>len(geom.rep.x)
    gx,gw=roots_legendre(order)
    centers=.5*(breaks[1:]+breaks[:-1])
    half=.5*np.diff(breaks)
    gauss=(centers[:,None]+half[:,None]*gx).ravel()
    weights=(half[:,None]*gw).ravel()
    # Zero-weight checks give the actual shared C2 source jets at every knot
    # and the contact-mask boundaries, including both ends of the shoulder.
    q=np.r_[gauss,breaks]
    w=np.r_[weights,np.zeros_like(breaks)]
    idx=np.argsort(q)
    return q[idx],w[idx],breaks


def strain_invariants(x,inv):
    a,b,c,detinv=inv
    tr=a*x[...,0,0]+2*b*x[...,0,1]+c*x[...,1,1]
    det=detinv*(x[...,0,0]*x[...,1,1]-x[...,0,1]**2)
    return tr,det


def empty_record(phase,width):
    faces={side:{'strain':{'value':0.,'hotspot':None},'vm':{'value':0.,'hotspot':None}}
           for side in FACES}
    return dict(phase_deg=phase,transition_width_over_D=width,Um_Nmm=0.,Ub_Nmm=0.,
                min_area_ratio=1.,faces=faces)


def calc(y,a0,b0,j0,inv,dA,q,n):
    a,b,jac,_=forms(y,orientation=-1.)
    eps=.5*(a-a0)
    db=b-b0
    tm,dm=strain_invariants(eps,inv)
    tb,dbdet=strain_invariants(db,inv)
    um=(MODULUS*WALL/(2*(1-NU**2)))*float(np.sum(dA*(tm**2-2*(1-NU)*dm)))
    ub=(MODULUS*WALL**3/(24*(1-NU**2)))*float(np.sum(dA*(tb**2-2*(1-NU)*dbdet)))
    maxima={}
    for side,sign in zip(FACES,(-1.,1.)):
        tr,det=strain_invariants(eps+sign*WALL/2*db,inv)
        gap=np.sqrt(np.maximum(0.,tr*tr-4*det))
        principal=.5*(tr+np.where(tr<0.,-gap,gap))
        strain=np.abs(principal)
        vm=.5*np.hypot(MODULUS/(1-NU)*tr,np.sqrt(3)*MODULUS/(1+NU)*gap)
        maxima[side]={}
        for name,field in (('strain',strain),('vm',vm)):
            i,j=np.unravel_index(np.argmax(field),field.shape)
            maxima[side][name]=dict(value=float(field[i,j]),
                                     hotspot=dict(s_model=float(q[i]),u_deg=j*(360./n),
                                                  xyz_mm=y[0][i,j].tolist(),
                                                  signed_strain=float(principal[i,j]) if name=='strain' else None))
    return um,ub,float(np.min(jac/j0)),maxima


def accumulate(record,new):
    um,ub,ratio,maxima=new
    record['Um_Nmm']+=um
    record['Ub_Nmm']+=ub
    record['min_area_ratio']=min(record['min_area_ratio'],ratio)
    for side in FACES:
        for name in ('strain','vm'):
            if maxima[side][name]['value']>record['faces'][side][name]['value']:
                record['faces'][side][name]=maxima[side][name]


def measure_level(geom,cap_length,n,order,checkpoint):
    scale=150/geom.height
    q,w,breaks=rule(geom,cap_length,order)
    angle=2*np.pi*np.arange(n)/n
    tag=f'n{n}_g{order}'
    save=checkpoint/(tag+'.json')
    version=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    records=[[empty_record(p,d) for p in ANGLES] for d in WIDTHS]
    start=0
    if save.exists():
        data=json.loads(save.read_text())
        if data['source']==version:
            records,start=data['records'],data['next_row']
    began=time.monotonic()
    for first in range(start,len(q),32):
        cur=q[first:first+32]
        qs=w[first:first+32]
        rest=tuple(x*scale for x in geom.jets('shoulder',cur,angle))
        a0,b0,j0,_=forms(rest,orientation=-1.)
        detinv=1/j0**2
        inv=(a0[...,1,1]*detinv,-a0[...,0,1]*detinv,a0[...,0,0]*detinv,detinv)
        dA=2*(2*np.pi/n)*qs[:,None]*j0
        masks=[mask(cur,geom.L,cap_length,d) for d in WIDTHS]
        flags=[('fixed' if np.all(m[0]==0.) else 'free' if np.all(m[0]==1.) else 'blend') for m in masks]
        if not all(flag=='fixed' for flag in flags):
            # At N=256,512 a 45-degree change is an exact integer rotation
            # of the periodic material grid (N/8 positions), and a rigid R_45.
            for remainder in range(9):
                group=range(remainder,len(ANGLES),9)
                phase=(rest if remainder==0 else
                       tuple(x*scale for x in geom.jets('shoulder',cur,angle,alpha=np.deg2rad(remainder*5))))
                for p in group:
                    if p==0:
                        continue
                    shifted=rotate_shift(phase,n,p//9)
                    common=None
                    for i,flag in enumerate(flags):
                        if flag=='fixed':
                            continue
                        if flag=='free':
                            if common is None:
                                common=calc(shifted,a0,b0,j0,inv,dA,cur,n)
                            result=common
                        else:
                            result=calc(blend(rest,shifted,masks[i]),a0,b0,j0,inv,dA,cur,n)
                        accumulate(records[i][p],result)
        done=first+len(cur)
        if (first//32)%12==0 or done==len(q):
            tmp=save.with_suffix('.partial')
            tmp.write_text(json.dumps(dict(source=version,next_row=done,records=records),
                                      separators=(',',':'),allow_nan=False))
            tmp.replace(save)
            print(tag,done,'/',len(q),f'{time.monotonic()-began:.1f}s',flush=True)
    return records,dict(angle_nodes=n,gauss_order=order,source_intervals=855,
                        integration_intervals=len(breaks)-1,quadrature_rows=(len(breaks)-1)*order,
                        additional_zero_weight_radial_rows=len(breaks))


def flat_row(rec,tag):
    result=dict(level=tag,alpha_deg=rec['phase_deg'],transition_width_over_D=rec['transition_width_over_D'],
                membrane_J=rec['Um_Nmm']/1000,bending_J=rec['Ub_Nmm']/1000,
                total_J=(rec['Um_Nmm']+rec['Ub_Nmm'])/1000,
                min_area_ratio=rec['min_area_ratio'])
    for name,quantity in (('strain','abs_principal_strain'),('vm','von_Mises_MPa')):
        for face in FACES:
            item=rec['faces'][face][name]
            prefix=f'{face}_{quantity}'
            result[prefix]=item['value']
            spot=item['hotspot']
            result[prefix+'_s_model']=spot['s_model'] if spot else ''
            result[prefix+'_u_deg']=spot['u_deg'] if spot else ''
            if name=='strain':
                result[prefix+'_signed']=spot['signed_strain'] if spot else ''
            for k,axis in enumerate('xyz'):
                result[prefix+'_'+axis+'_mm']=spot['xyz_mm'][k] if spot else ''
        result['max_'+quantity]=max(rec['faces'][f][name]['value'] for f in FACES)
    return result


def all_rows(records,tag):
    return [flat_row(rec,tag) for group in records for rec in group]


def check_reindex(geom):
    n=256
    u=2*np.pi*np.arange(n)/n
    q=np.r_[0.,.024,.325,1.79,geom.L]
    scale=150/geom.height
    def at(alpha):
        return tuple(x*scale for x in geom.jets('shoulder',q,u,alpha=np.deg2rad(alpha)))
    ans={}
    for k,p in ((1,15),(2,0)):
        direct=at(45*k+p)
        rebuilt=rotate_shift(at(p),n,k)
        ans[str(45*k+p)]=[float(np.max(abs(a-b))) for a,b in zip(direct,rebuilt)]
    return ans


def write_results(coarse,fine,meta,geom,cap_length,out):
    ca=all_rows(coarse,'G2_N256')
    fi=all_rows(fine,'G4_N512')
    with (out/'held_preload_phase_sweep.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(fi[0]))
        writer.writeheader()
        for row in ca+fi:
            writer.writerow({k:format(v,'.12g') if isinstance(v,float) else v for k,v in row.items()})
    differences={}
    for field in ('membrane_J','bending_J','total_J','max_abs_principal_strain','max_von_Mises_MPa'):
        absdiff=[abs(c[field]-r[field]) for c,r in zip(ca,fi)]
        rel=[d/abs(r[field]) if abs(r[field])>1e-15 else 0. for d,r in zip(absdiff,fi)]
        idx=int(np.argmax(absdiff)); w=fi[idx]
        differences[field]=dict(max_absolute=float(absdiff[idx]),max_relative_over_nonzero=float(max(rel)),
                                phase_at_max_absolute=w['alpha_deg'],width_at_max_absolute=w['transition_width_over_D'])
    bywidth=[]
    for width in WIDTHS:
        group=[r for r in fi if r['transition_width_over_D']==width]
        last=group[-1]
        peaks={}
        for f in ('total_J','max_abs_principal_strain','max_von_Mises_MPa'):
            r=max(group,key=lambda x:x[f])
            peaks[f]=dict(value=r[f],phase_deg=r['alpha_deg'])
        req=['membrane_J','bending_J','total_J','max_abs_principal_strain','max_von_Mises_MPa','min_area_ratio']
        bywidth.append(dict(width_over_D=width,at_90_deg={f:last[f] for f in req},
                            sampled_peak_over_19_phases=peaks))
    summary=dict(geometry='Original SHA-verified q151/M20. Natural shape A, 150 mm, h=.6 mm, E=1300 MPa, nu=.38.',
                 prescribed_state='X0+S(t)(F_alpha-X0), t=(s_end+cap_arc-s-0.1D)/(width*D), clipped. Original shoulder coordinates and exact first and second mask product rules.',
                 energy='Full original natural metric and curvature. Both shoulders evaluated by reflection. Both pole-centered balls and caps are exactly stationary. Report describes a prescribed preload, without minimizing its energy.',
                 hotspot_convention='Both face maxima are included for every phase and width. Coordinates are current upper-hemisphere laboratory mm; lower z-reflection also attains them. Curvature uses n dot X_ij; minus sign in face strain selects outer.',
                 diameter_model=D,cap_arc_length=cap_length,height_conversion_mm_per_model=150/geom.height,
                 cutoff_s_model=geom.L+cap_length-.1*D,
                 mask_free_below_s_model={str(d):geom.L+cap_length-(.1+d)*D for d in WIDTHS},
                 levels=meta,coarse_fine_differences=differences,summary_by_width=bywidth,
                 ells='Original shoulder material s agrees with physical arclength h(s) to published 2.3e-16 relative.',
                 exact_integer_shift_crosscheck_max_abs_by_jet=check_reindex(geom),
                 scope='Numerical quadrature and sampled maxima. All source knots and mask-join boundaries included in maxima. Branch stability and released equilibria are separate quantities.')
    (out/'held_preload_phase_audit.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
    print(json.dumps({'summary_by_width':bywidth,'convergence':differences}),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--checkpoint',type=Path)
    args=p.parse_args()
    store=args.checkpoint or args.cache/'held-preload-quad'
    store.mkdir(exist_ok=True,parents=True)
    args.out.mkdir(exist_ok=True,parents=True)
    geo=Q151Geometry.from_cache(args.cache)
    dc=quad(lambda r:np.sqrt(geo.target('cap',[r])[0].item()),0,geo.R,
            points=[INNER,OUTER],epsabs=1.e-13)[0]
    coarse,cm=measure_level(geo,dc,256,2,store)
    fine,fm=measure_level(geo,dc,512,4,store)
    write_results(coarse,fine,[cm,fm],geo,dc,args.out)
