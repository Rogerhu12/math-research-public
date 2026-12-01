"""All-angle, all-phase Gram on cells where the exact moving foot equals longitude."""
from importlib import import_module
from math import pi
from pathlib import Path
import argparse
import json
import numpy as np

F=import_module('3f95_strong_waist_finite_frenet_coefficients')
B=import_module('3f95_strong_waist_exact_foot_closed_return')
G=F.G
iv=G.iv


def norm_major(a):
    return np.linalg.norm(2*np.sum(np.max(abs(a.real)+abs(a.imag),axis=1),axis=(0,1)))*(1+1e-10)


def leak_norm(a, grid):
    # At an arbitrary phase fix each true Chebyshev weight. At the maximum
    # of the vector norm fix its unit supporting vector. The resulting
    # scalar trigonometric polynomial has degree <= the full input mode.
    # Its norming loss is therefore shared by all time weights and controls.
    bound=np.zeros((a.shape[1],grid.na))
    for row in a:
        bound+=np.linalg.norm(grid.synthesis(row),axis=-1)
    factor=1/(1-(iv.pi*(a.shape[2]-1)/grid.na)**2/2)
    return float(factor.b)*(float(bound.max())+2e-12*norm_major(a))*(1+3e-14)


def projected(a,grid):
    # e and n are even in body angle, t is odd. All omitted non-D3
    # coefficients are counted in the comparison error of this actual field.
    b=np.zeros_like(a)
    b[:,:,::3,0]=a[:,:,::3,0].real
    b[:,:,::3,1]=1j*a[:,:,::3,1].imag
    b[:,:,::3,2]=a[:,:,::3,2].real
    return b[:,:,::3],leak_norm(a-b,grid)


def sample_controls(ctrl,grid):
    out=np.empty((len(ctrl),ctrl.shape[1],grid.na//2+1,3))
    # The symmetry projection is exact in the comparison field. Working
    # with its physical Gram restricts the circle to 0<=theta<=pi/3.
    for j,point in enumerate(ctrl):
        out[j]=grid.synthesis(point)[:,:grid.na//2+1]
    return out


def radial(x):
    s=iv.sqrt(2-x*x);y=-x*s
    r=1+G.fraction(3,4)*y+G.fraction(1,5)*y**6
    rp=-2*(1-x*x)/s*(G.fraction(3,4)+G.fraction(6,5)*y**5)
    z=G.fraction(5,4)*(x*x-G.fraction(9,200)*x+G.fraction(2,7)*G.fraction(9,200)**2)
    zp=G.fraction(5,4)*(2*x-G.fraction(9,200))
    return r,rp,z,zp


def polygon(c,i,scale,grid):
    p,v,a=np.moveaxis(c[:,i],1,0)
    q,w,b=np.moveaxis(c[:,i+1],1,0)
    h=1./scale
    px=np.stack((p,p+h*v/5,p+2*h*v/5+h*h*a/20,q-2*h*w/5+h*h*b/20,q-h*w/5,q),axis=1)
    vx,ux,V,U=G.controls(c,i,scale)
    ps,lp=projected(px,grid);vs,lv=projected(vx,grid)
    freq=np.arange(px.shape[-2])
    us=ps*(1j*3*np.arange(ps.shape[-2])[:,None])
    raw=np.zeros_like(ux)
    raw[:,:,::3]=us
    lu=leak_norm(ux-raw,grid)
    return ps,vs,us,lp,lv,lu,norm_major(px),norm_major(vx),norm_major(ux),V,U


def certify(field,cached,args):
    wing=B.StoredFoot(field, cached)
    c=wing.c;td=wing.time_degree;scale=wing.divisor
    if args.start*50<3*scale or args.end>wing.last or not args.start<args.end:
        raise ValueError('only cells entirely beyond straight-foot trace are covered')
    opts=args.grid;g=G.Grid(*opts,td,wing.modes//3)
    # Products of radial Taylor7, radial quintics, time T16 and degree7
    # shooting, and Fourier with the explicitly certified gate/native cutoffs.
    ar=1-(14*iv.pi/(2*g.nr))**2/2
    da=2*(wing.modes//3 + (args.gate+args.native+2)//3+1)
    aa=1-(da*iv.pi/g.na)**2/2
    at=1-(2*(td+7)*iv.pi/(2*g.nt))**2/2
    if min(float(q.a) for q in (ar,aa,at))<=0:
        raise ValueError('inadequate joint norming grid')
    norm=float((1/(ar*aa*at)).b)*(1+1e-14)
    angular,lam,radii=F.angular_nodes(3*g.na,g.na//2+1)
    gate_tail,base_tail,dl,dc=F.angular_remainder(args.gate,args.native)
    # Exact b_P uses the opposite Chebyshev orientation to the stored field.
    clock=g.clock[:,1]
    bhat=np.polynomial.chebyshev.chebval(-clock,F.CP)
    floor=.15-.05*clock
    # Both use |z-center|<=1/5 in v: |r|<11 and |r'|<128 as in R455.
    ratio=5*G.fraction(1,2*scale)
    radial_tail=float((128*ratio**8/(1-ratio)).b)*(1+1e-14)
    upper=0.;raw_peak=0.;worst=None
    for i in range(args.start,args.end):
        cell=iv.mpf([G.fraction(i,scale).a,G.fraction(i+1,scale).b])
        cellr,rp,zcell,zp=radial(cell)
        eg,gg=G.radial_target(cell,False)
        e0=np.nextafter(float(eg.a),-np.inf)
        g0=np.nextafter(float(gg.a),-np.inf)
        rr=np.array([[G.scalar(x) for x in radial((i+zz)/scale)] for zz in g.z])
        E=np.sum(rr[:,[1,3]]**2,axis=1);GG=rr[:,0]**2
        # Remove the target E,G with the same degree-seven Taylor comparator
        # used for r,r' in the columns. z,z' here are quadratic and linear.
        target_tail=radial_tail*(2*max(float(abs(cellr).b),float(abs(rp).b))+radial_tail)
        ps,vs,us,lp,lv,lu,A,Vn,Un,V,U=polygon(c,i,scale,g)
        vp,ap,up=[sample_controls(q,g) for q in (vs,ps,us)]
        maximum=0.
        for start in range(0,g.na//2+1,args.chunk):
            block=slice(start,min(start+args.chunk,g.na//2+1))
            def evaluate(a,basis):
                sl=a[:,:,block]
                timed=(g.clock@sl.reshape(td+1,-1)).reshape(len(clock),sl.shape[1],-1)
                return (basis@timed).reshape(len(clock),len(basis),sl.shape[2],3)
            a=evaluate(ap,g.bs[1]);v=evaluate(vp,g.bs[0]);u=evaluate(up,g.bs[1])
            t0,gs,lg=angular[:,block]
            curve=(t0+bhat[:,None]*gs)[:,None,:]
            slope=(lam+(floor[:,None]-1)*lg)[:,None,:]
            # v and u are the true derivatives of one finite correction.
            # All entries are in the exact orthogonal Frenet frame.
            v[...,0]+=rr[None,:,None,1];v[...,2]+=rr[None,:,None,3]
            axial=rr[None,:,None,2]+a[...,2]
            dx=rr[None,:,None,0]-1.02+a[...,0]
            u[...,0]+=-a[...,1]-curve*axial
            u[...,1]+=rr[None,:,None,0]+a[...,0]-slope*axial
            u[...,2]+=curve*dx+slope*a[...,1]
            ee=(np.sum(v*v,axis=-1)-E[None,:,None])/e0
            ff=np.sum(v*u,axis=-1)/np.sqrt(e0*g0)
            gg=(np.sum(u*u,axis=-1)-GG[None,:,None])/g0
            spec=.5*(abs(ee+gg)+np.hypot(ee-gg,2*ff))
            maximum=max(maximum,float(spec.max()))
        # True-vs-comparison as well as node-vs-comparison interval.  In
        # the latter only the degree truncation and arithmetic are incurred,
        # since the evaluation uses the actual gate and the polynomial b_P.
        # Using the full dc including the true b-b_P bound in both is conservative.
        tube=max(float(abs(zcell).b),float(abs(cellr-iv.mpf('1.02')).b))+A
        sm=(dl+dc)*(2*tube+2e-12)+2*radial_tail
        # Scalar FFT and Hermite arithmetic have the R455 absolute operation
        # bound of 1e-12 times each control majorant.  Seventeen time terms,
        # six radial terms, 13 positive DFT stages, plus the nine real Frenet
        # combinations and independently enclosed midpoint coefficients.
        arithmetic=2e-11*(1+A+V+U)
        delta_node=np.hypot(arithmetic+radial_tail,arithmetic+sm)/min(np.sqrt(e0),np.sqrt(g0))
        delta_body=np.hypot(lv+radial_tail+arithmetic,lu+1.4*lp+sm+arithmetic)/min(np.sqrt(e0),np.sqrt(g0))
        # For any two tangent matrices whose difference has norm d, the
        # Gram difference is <=(2||X||+d)d. Physical norm in the fixed
        # cell normalization also includes changes of the exact target there.
        maxg=max(float(eg.b)/e0,float(G.radial_target(cell,False)[1].b)/g0)*(1+2e-14)
        tn=np.sqrt(maxg+maximum)+delta_node
        change_node=(2*tn+delta_node)*delta_node + target_tail/min(e0,g0)
        comp=norm*(maximum+change_node)
        change_body=(2*np.sqrt(maxg+comp+target_tail/min(e0,g0))+delta_body)*delta_body+target_tail/min(e0,g0)
        bound=(comp+change_body)*(1+2e-14)
        if bound>upper:upper,worst=bound,i
        raw_peak=max(raw_peak,maximum)
        print(json.dumps(dict(stage='straight-foot-comparison-cell',cell=i,upper=bound,grid_peak=maximum,
            norming=norm,material_leak=[lp,lv,lu],tangent_comparison=[delta_node,delta_body],
            arithmetic=arithmetic)),flush=True)
    print(json.dumps(dict(stage='material-longitude-continuous-cover',physical_archive=wing.sha,g=wing.g,
           first=args.start,end=args.end,scale=scale,upper=upper,worst=worst,grid_peak=raw_peak,
           frame_truncation=[gate_tail,base_tail,dl,dc],grid=opts,node_error=radii.tolist(),
           consumer=G.archived(Path(__file__)),angular_consumer=G.archived(Path(F.__file__)))),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('field',type=Path);p.add_argument('--cache',type=Path)
    p.add_argument('--start',type=int,default=24);p.add_argument('--end',type=int,default=25)
    p.add_argument('--grid',type=int,nargs=3,default=[32,8192,73])
    p.add_argument('--gate',type=int,default=1536);p.add_argument('--native',type=int,default=288)
    p.add_argument('--chunk',type=int,default=32)
    q=p.parse_args();certify(q.field,q.cache,q)

