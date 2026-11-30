"""Initial diameter, material triple and distinguished marker chords of the complete rolled waist."""
import argparse,hashlib,importlib.util,json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np

def load(n):
    s=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
B=load('3f95_strong_waist_cooriented_full_bounds');S=B.S;I,rat=S.I,S.rat
r0=Q(51,50);rb=Q(267,250);eps=Q(1,64);inside=Q(12,25);outside=Q(36,25)
def mag(i):return I(np.maximum(-i.l,i.h))
def square_norm(z):return sum((q.square() for q in z),I(0))
def bound(c,endpoint):
    z=c[-1:] if endpoint else c
    out=I(np.zeros(z.shape[:2]+(3,)))
    for k in range(z.shape[2]):
        v=z[:,:,k]
        out=out+(1 if k==0 else 2)*(I(abs(v.real))+I(abs(v.imag)))
    norms=square_norm([out[:,:,i] for i in range(3)]).sqrt()
    return [I(x) for x in np.max(norms.h,axis=0)]
def base_constants():
    kmin=1+2*eps**2-12*eps**4;kmax=1+2*eps**2+eps**4/12
    wm=1-eps**2/2;wp=1+9*eps**2/2;lam=Q(313,10000);beta=Q(404,100)
    diff=Q(22,21)*(wp/kmin-wm/kmax)
    # Chord accumulated to the center of a +/-2pi/3 arc uses D3 equivariance;
    # the remaining longitude to its nearest such center is at most pi/3.
    xy=r0*(eps**2/2+diff)*(Q(44,21)*Q(3,5)+Q(22,21))
    zz=r0*eps*wp/(3*kmin)
    gamma=rat(xy**2+zz**2).sqrt()
    normal=(3*eps/wm)**2+3*eps**2/wm+3*eps/wm+diff
    e=rat(1-1/kmax+normal+lam)
    a=rat(lam*beta**2/r0)
    return gamma,e,a
def hermite(d,scale,v):
    # In positive form, apart from the sign of the first derivative weight.
    w=1-d
    return (S.powi(w,3)*(1+3*d+6*d.square())*v[0]
           +rat(scale)*d*S.powi(w,3)*(1+3*d)*v[1]
           +rat(scale**2/2)*d.square()*S.powi(w,3)*v[2])
def run(file,nrad):
    digest=hashlib.sha256(Path(file).read_bytes()).hexdigest()
    if digest!='8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42':raise ValueError('rolled archive')
    with np.load(file,allow_pickle=False) as data:
        c=data['coeff'];radii=data['radii']
    if c.shape!=(97,3,109,3) or not np.isfinite(c).all():raise ValueError('rolled coefficients')
    whole=bound(c,False);last=bound(c,True)
    rr=[Q(float(v)) for v in radii];rr[0],rr[-1]=r0,rb
    spans=[v-u for u,v in zip(rr,rr[1:])];assert min(spans)>0
    span=max(spans);L=rb-r0;g,e,a=base_constants()
    full=whole[0]+rat(2*span/5)*whole[1]+rat(span**2/20)*whole[2]
    assert np.max(abs(radii-np.linspace(float(r0),float(rb),97)))<2e-15
    # The source uses the actual radius tables to evaluate the rational uniform mesh.
    f=S.flat(rat((rb-r0)*10));sheet=[mag(v)*rat(S.eps*(Q(707,1000)+Q(1,40))*10**i) for i,v in enumerate(f[9:12])]
    left=[g,e,a];right=[g+rat(L)*e+rat(L**2/2)*a+last[0]+sheet[0],e+rat(L)*a+last[1]+sheet[1],a+last[2]+sheet[2]]
    root=S.F.Bound();cut=sorted({Q(i,nrad) for i in range(nrad+1)}|{S.d,Q(1,6),Q(21,100),Q(706,1000),Q(906,1000),Q(1,10),Q(1,4),Q(1,2),Q(3,4)})
    maxima={};hom_height=100.;hom_rho=100.
    for kind in ('outer','flat','inner'):
        best=0.
        for l,h in zip(cut,cut[1:]):
            v=S.box(l,h)
            if kind=='flat':
                raw=1+rat(Q(3,25))*v
                if h<=Q(1,6):
                    rad,z,ac,bc,zc=raw,rat(S.c*S.fz),I(0),I(0),I(0)
                else:
                    native=S.flat((raw-rat(r0))*10)
                    rad,z,ac,bc,zc=[t[0] for t in B.coeff('flat',v,native,(False,False))]
            else:
                if kind=='outer':p,b=[S.box(*x) for x in root.enclose(l,h)]
                else:p=b=I(0)
                native=S.physical(v,p,b,kind=='outer',h<=S.d)
                raw=native[0]
                rad,z,ac,bc,zc=[t[0] for t in B.coeff(kind,v,native,(h<=Q(21,100),kind=='outer' and l>=Q(706,1000) and h<=Q(906,1000)))]
            # 13b coefficient ac=-3bc makes the squared norm convex in cos(3theta).
            def native_norm(sign):return ((rad+sign*ac).square()+(z+sign*zc).square()).sqrt()
            nb=I(max(float(native_norm(-1).h),float(native_norm(1).h)))
            add=I(0);active=False
            for edge,end,dv in [(r0,inside,left),(rb,outside,right)]:
                d=(raw-rat(edge))*rat(1/(end-edge))
                if d.h<0 or d.l>1:continue
                active=True
                val=hermite(I(max(0.,float(d.l)),min(1.,float(d.h))),abs(end-edge),dv)
                if val.h>add.h:add=I(val.h)
            if raw.h>=rat(r0).l and raw.l<=rat(rb).h:
                # The whole shoulder has no native vertical displacement other than the flat reference height.
                direct=(raw.square()+rat(S.c*S.fz).square()).sqrt()+g+rat(L)*e+rat(L**2/2)*a+full
                best=max(best,float(direct.h))
                joint=g+rat(L)*e+rat(L**2/2)*a+full
                hom_height=min(hom_height,float((rat(S.c*S.fz)-joint-rat(Q(1,10**7))).l))
                hom_rho=min(hom_rho,float((raw-joint).l))
                # The unchanged part of a cell straddling a joint is still enclosed by nb+add below.
            if active:
                hom_height=min(hom_height,float((z-mag(zc)-add-rat(Q(1,10**7))).l))
                hom_rho=min(hom_rho,float((rad-mag(ac)-add).l))
            val=nb+add+(rat(Q(1,10**7)) if kind=='flat' else I(0))
            best=max(best,float(val.h))
        maxima[kind]=best
    D=2*I(max(maxima.values()))
    p,b=[S.box(*x) for x in root.enclose(Q(1),Q(1))]
    ref=S.physical(I(1),p,b,True,False);material=-6*rat(S.eps)*ref[6]
    # At each endpoint the upper/lower fiducials of exponents 1/6,4/6
    # have identical horizontal projections and opposite heights.
    x=Q(1,54);h0=(1-x)**3*(1+3*x+6*x*x);h1=x*(1-x)**3*(1+3*x);L0=r0-inside
    kg=1+2*eps**2+eps**4/12
    delta_gamma=r0*(1-eps**2/2)*(eps-eps**3/6)*Q(2,3)/kg
    gap=h0*delta_gamma-L0*h1*6*eps
    if not(gap>Q(95,10000)):raise ArithmeticError('marker span')
    # e_u=T at these special longitudes, A=A_u=0, and gamma_u=r0*T.
    # The transverse derivative is therefore exactly 1.01 e_theta. Bound
    # the horizontal radial derivative using the same gamma/e enclosures.
    hp=30*x*x*(1-x)**2/L0
    h1p=1-18*x*x+32*x**3-15*x**4
    radial=1-rat(hp)*g-rat(abs(h1p))*e
    zh=rat(S.c*S.fz)-g-rat(L0*h1)*e
    if min(radial.l,zh.l)<=0:raise ArithmeticError('fiducial rank or height')
    return dict(field=digest,radial=nrad,norm_upper=maxima,D_upper=float(D.h),material_lower=float(material.l),
                ratio_lower=float((material/D).l),gamma_norm=float(g.h),homotopy_changed_min_Z=hom_height,homotopy_changed_min_rho=hom_rho,e_sub_radial_norm=float(e.h),a_norm=float(a.h),
                marker_vertical_chord_difference_lower=float(rat(2*gap).l),minimum_marker_height=float(zh.l),
                minimum_marker_horizontal_radial_derivative=float(radial.l),full_time_normal_tube=False)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('field');p.add_argument('--radial',type=int,default=1024)
    o=p.parse_args();out=run(o.field,o.radial);print(json.dumps(out),flush=True)
    if out['D_upper']>=3.70 or out['ratio_lower']<=.05 or min(out['homotopy_changed_min_Z'],out['homotopy_changed_min_rho'])<=0:raise SystemExit(1)
