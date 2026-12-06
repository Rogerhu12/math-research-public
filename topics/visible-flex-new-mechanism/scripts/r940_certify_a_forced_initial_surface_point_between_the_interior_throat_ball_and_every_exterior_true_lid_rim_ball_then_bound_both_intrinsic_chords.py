"""Two independently enclosed hard material points and one forced free point; no repeated radial integration."""
import json,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=150
def num(v):
    return arb(str(v)).union(arb(float(v)))
def hull(a):
    return arb(float(a[0])).union(arb(float(a[1])))
def norm(*u):
    return sum(x*x for x in u).sqrt()
def bounds(v):
    return [float(np.nextafter(float(v.lower()),-np.inf)),float(np.nextafter(float(v.upper()),np.inf))]
def radius(x,z,nx,nz,ell,low):
    dx=x+ell;dz=z+low;nn=nz+1
    aa=dx*dx+dz*dz;bb=dx*nx+dz*nn
    return aa/((bb*bb+(64-nx*nx-nn*nn)*aa).sqrt()+bb)
def cost(name,a,weak_y,weak_z,strong_x,strong_z,nx,nz,ell,low,records):
    R=radius(strong_x,strong_z,nx,nz,ell,low)
    # An explicitly smaller decimal suffices for the whole initial normal tube and both arcs.
    d=num((int(1000*bounds(R)[0])-1)/1000)
    assert 2*d<=a<3*d and d<R and strong_z>0
    lo=(d*d-(a-2*d)**2).sqrt();hi=a-d
    l1=norm((weak_y-lo).abs_upper().max((weak_y-hi).abs_upper()),weak_z-d)
    l2=norm(a-lo,d)
    assert l1<2*d and l2<2*d
    U=2*d*((l1/(2*d)).asin()+(l2/(2*d)).asin())
    terminal=norm(strong_x-a,strong_z)
    eps=(terminal**2-U**2)/(terminal**2+U**2)
    assert eps>num('.000001')
    row=dict(name=name,a=bounds(a),necessary_radius=bounds(R),test_radius=bounds(d),forced_rho=[bounds(lo)[0],bounds(hi)[1]],
             initial_weak_y=bounds(weak_y),initial_weak_z=bounds(weak_z),initial_chords=[bounds(l1)[1],bounds(l2)[1]],
             intrinsic_upper=bounds(U)[1],terminal_lower=bounds(terminal)[0],relative_error_lower=bounds(eps)[0])
    records.append(row)
    print('FORCED_INITIAL_PAIR',json.dumps(row,separators=(',',':')),flush=True)
def run(base,sector,new,out):
    S=10000000
    L0=list(map(num,[2.5151701053012676,2.5198036025709607]));H0=list(map(num,[4.615744093951264,4.6029509614521595]))
    aa=[2.0060486146134133,2.006083777284908]
    additions=json.loads(next(Path(new).rglob('new-aperture-results.json')).read_text())
    records=[]
    for k in (0,1):
        raw=json.loads(next(Path(base).rglob(f'case-{k}.json')).read_text())
        strong=raw['initial_high_xyz'];weak=raw['initial_low_xyz']
        x=hull(strong[0])/L0[k];z=(hull(strong[2])-H0[k])/L0[k]
        y=hull(weak[1])/L0[k];w=(hull(weak[2])-H0[k])/L0[k]
        with np.load(next(Path(sector).rglob('source.npz'))) as src:
            row=np.flatnonzero(src['polar_index']==0)[0];j=int(src['cut_count'][k])-1
            vals=src['scaled_local_xyz_n'][row,j];err=int(src['scaled_radius_errors'][row,j,1]);p=int(src['price_radius'][j])
            angle=arb.pi()/(4*int(src['angular_quadrant_count']))
        en=arb(err)/S+num('2.415662')*arb(p)/S*angle
        nx=-(angle.cos()*int(vals[3])-angle.sin()*int(vals[4]))/S+(-en).union(en)
        nz=arb(int(vals[5]))/S+(-en).union(en)
        candidates=[('original',L0[k],H0[k],num(aa[k]))]
        for row in additions:
            if row['cut_index']==k+2:
                name=f"aperture-{row['new_hole']}-ecc-{row['eccentricity']}"
                candidates.append((name,num(row['scale']),num(row['height']),num(row['new_hole'])))
        for nm,L,H,a in candidates:
            cost(f'd025-{k}-{nm}',a,L*y,H+L*w,L*x,H+L*z,nx,nz,a+num('.004'),
                 num('2.005').union(num('2.0056')),records)
    for code,qr,hr,ar,er,rs,side in [('small','.8352','2.0048','.9416','.9426','.47005','.0004'),
                                      ('large','.865766','2.15','1.04','1.041','.5002','.002')]:
        q,H,a,ell,g,e=map(num,[qr,hr,ar,er,rs,side])
        x=q-q**3/3
        cost('Enneper-'+code,a,x,H-q*q,x,H+q*q,-2*q/(1+q*q),(1-q*q)/(1+q*q),ell,
             (2*g+e).union(2*g+e+num('.001')),records)
    assert len(records)==24
    path=Path(out);path.mkdir(parents=True,exist_ok=True)
    (path/'twenty-four-forced-weak-mark-certificates.json').write_text(json.dumps(records,separators=(',',':')))
if __name__=='__main__':run(*sys.argv[1:])
