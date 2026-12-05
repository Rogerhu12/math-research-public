"""Enclose the upper spherical-metric hard disk, its inner support, and the physical support cutoffs on both hard charts."""
import sys,json,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from flint import arb,ctx
from r939_enclose_cartesian_shared_hermite_cells_in_their_actual_nonuniform_periodic_parameter import I,DOWN,UP,controls2,hull,stack

def arf(x):
    return I(DOWN(float(x.lower())),UP(float(x.upper())))
def join(v):
    return I(np.array([float(w.l) for w in v]),np.array([float(w.h) for w in v]))
def between(a,b):
    return I(min(float(a.l),float(b.l)),max(float(a.h),float(b.h)))
def short_left(row,t):
    saved=[row[0]]
    for _ in range(row.l.shape[0]-1):
        row=(I(1)-t)*row[:-1]+t*row[1:];saved.append(row[0])
    return stack(saved)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4]);op=cfg['disk'];start=time.perf_counter();records=[]
    def emit(kind,**kw):
        r=dict(kind=kind,seconds=time.perf_counter()-start,**kw);records.append(r)
        (out/'summary.json').write_text(json.dumps(records,allow_nan=False))
        print('REGISTERED_HARD_DISKS',kind,json.dumps(r,allow_nan=False),flush=True)
    ctx.prec=112;r=I(57)/I(160)
    budget=I(op['initial_radius']);width=I(op['gauge_width']);lim=(I(1)-width)/(I(1)+width)
    with np.load(src/'bounded-reference-endpoint-0.npz') as z:
        t=z['knots'];active=np.flatnonzero(np.any(z['coeff'].reshape(-1,int(z['angular']),3)!=0,axis=(1,2)))+3
        lo=float(t[active.min()]);hi=float(t[active.max()+6])
    with np.load(src/op['source']) as z:
        w=SimpleNamespace(table=np.moveaxis(z['native_nodes'],3,2),angle=z['native_grid'],grid=z['native_rad'],count=len(z['native_grid'])-1)
    meta=json.loads((src/op['source'].replace('.npz','.json')).read_text())
    stop=float(meta['domain_lower_material'])
    lower_z=-np.inf;lower_g=np.inf;lower_R=0.;nl=0
    for i in np.flatnonzero(w.grid[:-1]<stop):
        for first in range(0,w.count,192):
            js=np.arange(first,min(first+192,w.count));c,ref,ds,du=controls2(w,i,js)
            if stop<w.grid[i+1]:c=short_left(c,(I(stop)-I(w.grid[i]))/ds)
            X=hull(c)+ref;z=X[...,2];xy2=X[...,0].sq()+X[...,1].sq()
            guard=lim.sq()*(budget.sq()-z.sq())-xy2
            lower_z=max(lower_z,z.h.max());lower_g=min(lower_g,guard.l.min())
            lower_R=max(lower_R,(xy2+z.sq()).sqrt().h.max());nl+=len(js)
    emit('lower_cutoffs',cells=nl,last_radial_material=stop,last_height=float(lower_z),field_active_range=[lo,hi],
         squared_polar_gauge_gap=float(lower_g),radius_upper=float(lower_R),
         hard_identification=bool(lower_g>0 and lower_z<lo))
    with np.load(src/op['potential']) as z:t=[I(float(v)) for v in z['theta']]
    Axy,off,Ayy,Azz,bx,by=t
    n=op['n'];S,h,H,cut=[I(op[k]) for k in ('S','initial_h','H','cut')]
    angles=[arb(op['cut'])*i/n for i in range(n+1)]
    s=[arf(v.sin()) for v in angles];c=[arf(v.cos()) for v in angles]
    sw=[arf((v/arb(op['initial_h'])).sin()) for v in angles];cw=[arf((v/arb(op['initial_h'])).cos()) for v in angles]
    D=[(I(1)-(h*v).sq()).sqrt() for v in s]
    width_eta=cut/I(n);integral=[I(0)]
    for i in range(n):integral.append(integral[-1]+width_eta*between(D[i+1],D[i]))
    # Both physical squared-distance and signed flow are invariant under the separate charts' endpoint conventions.
    # Split azimuth and latitude signs explicitly since the selected quadratic may contain off-diagonal terms.
    s0=join([between(a,b) for a,b in zip(s[:-1],s[1:])])[...,None];c0=join([between(a,b) for a,b in zip(c[:-1],c[1:])])[...,None]
    d0=join([between(a,b) for a,b in zip(D[:-1],D[1:])])[...,None];e0=join([between(a,b) for a,b in zip(integral[:-1],integral[1:])])[...,None]
    s1=join([between(a,b) for a,b in zip(sw[:-1],sw[1:])]);c1=join([between(a,b) for a,b in zip(cw[:-1],cw[1:])])
    mask=(c0*join([between(a,b) for a,b in zip(c[:-1],c[1:])])).h>=c[-1].l
    z=H-S*h+S*h*c0*c1;nz=d0*c1
    kmax=max(float((d0/(S*h*c0)).h.max()),float((h*c0/(S*d0)).h.max()))
    minflow=np.inf;upper_g=np.inf;upper_R=0.;upper_lo=float(z.l[mask].min())
    for a1 in (-1,1):
        for a2 in (-1,1):
            x=S*e0*a1;y=S*h*c0*s1*a2
            nx=h*s0*a1;ny=d0*s1*a2
            xx=x-r*nx;yy=y-r*ny;zz=z-r*nz
            flow=nx*(Axy*xx+off*yy-bx)+ny*(off*xx+Ayy*yy-by)+nz*Azz*zz
            g=lim.sq()*(budget.sq()-z.sq())-x.sq()-y.sq()
            upper_g=min(upper_g,float(g.l[mask].min()));minflow=min(minflow,float(flow.l[mask].min()))
            upper_R=max(upper_R,float((x.sq()+y.sq()+z.sq()).sqrt().h[mask].max()))
    ok=bool(kmax<float((I(1)/r).l) and minflow>0 and upper_lo>hi and upper_g>0 and lower_g>0 and lower_z<lo)
    emit('upper_disk',independent_latitude_azimuth_and_sign_boxes=int(4*mask.sum()),principal_curvature_upper=kmax,
         lower_inner_support=minflow,upper_polar_gauge_squared_gap=upper_g,radius_upper=upper_R,
         lower_height=upper_lo,active_height_end=hi,all_actual_hard_parts_and_cutoffs_verified=ok)
    if not ok:raise ArithmeticError('At least one hard geometry enclosure remains open')
if __name__=='__main__':main()
