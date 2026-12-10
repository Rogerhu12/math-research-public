"""Directed 1 ppm compression screening with two independently anchored true shortest material routes and one common spatial support."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from flint import arb,ctx
from r940_check_every_analytic_fifth_cap_cell_for_a_nonflat_point_before_spatially_bending_its_only_open_flat_waist import q,low,weights
from r940_test_the_actual_macro_waist_witness_against_a_continuous_path_in_the_same_fifth_material import up,prim
ctx.prec=150
def maximum(a,b):return a if a.lower()>=b.upper() else (b if b.lower()>=a.upper() else arb.union(a,b))
def main():
    root,out=map(Path,sys.argv[1:3]);out.mkdir(exist_ok=True);p,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz')
    if hashlib.sha256(p.read_bytes()).hexdigest()!='6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae':raise ValueError('wrong original sphere')
    v=np.load(p);H,Z,M,modes=(v[k] for k in ('H','Z','mass','horizontal_modes'));n=len(M);h=arb(1)/n
    em=q(json.loads((p.parent/'certified-frozen-mass.json').read_text())['complete_mass_absolute_error'])
    e0,e1,e2=[sum(abs(q(x))*abs(int(k))**j for x,k in zip(H[0,0],modes)) for j in range(3)]
    D=2*abs(1+sum(q(x) for x in H[0,0]));radius=arb(20114)/100000
    if not 10*radius<D:raise ArithmeticError('reach radius assumption')
    # Uniform for every Euclidean-normalized live six-mode load, including both signs through the finite endpoint.
    file,=root.rglob('waist-response-41-19.npz');hcoef=np.load(file)['load'];hn=sum(q(a)**2 for a in hcoef).sqrt()
    A=(arb(2)**2+arb(4)**2+arb(6)**2).sqrt()*hn;B=(arb(2)**4+arb(4)**4+arb(6)**4).sqrt()*hn;t=arb(1)/500
    ratio=(1+(t*A/(1-e1))**2).sqrt();scale=1/ratio
    angle_shift=2*arb.pi()*(1+e1)*(ratio-1)/(1-e1)
    normal_error=(e2**2+(t*B)**2).sqrt()+e1/(1-e1)
    if not normal_error<1:raise ArithmeticError('waist normal angle enclosure failed')
    def meridian_and_height(Y):
        end=int(float(Y)*n);ell=arb(0);height=arb(0)
        for j in range(end+1):
            y0=arb(j)/n;y1=Y if j==end else arb(j+1)/n;delta=y1-y0;c=[q(x) for x in M[j]]
            height+=h/2*prim(c,2*delta/h-1);mmax=sum(abs(b) for b in c)+em
            ell+=2*delta*(mmax**2+y1**6/(1-y1**4)).sqrt()
        return ell,arb(1)/40+2*(height+arb(0,(em*Y).upper()))
    def price(Y,th0,th1):
        ell,height=meridian_and_height(Y);j=int(float(Y)*n);W=weights(Y*n-j,h,0);s=1-Y**4;r=s.sqrt()
        def ev(z,k):
            x0,x1=z[j,:,k],z[j+1,:,k];return sum(a*q(b) for a,b in zip(W,(x0[0],x1[0],x0[1],x1[1],x0[2],x1[2])))
        X=[]
        for sg,th in enumerate((th0,th1)):
            xx=th.cos();yy=th.sin();vz=ev(Z,0)
            for k,f in enumerate(modes):
                c=ev(H,k);xx+=c*(int(f)*th).cos();yy+=c*(int(f)*th).sin()
            for k in range(1,Z.shape[-1]):vz+=s*ev(Z,k)*(2*k*th).cos()
            X.append([r*xx,r*yy,(-1)**sg*(height+Y**7*vz)])
        d0=sum((a-b)**2 for a,b in zip(*X)).sqrt();half=((th0-th1)/2).sin().__abs__()
        # half=sin(min angular separation/2); delta/2 recovered in [0,pi/2].
        alpha=half.asin()-normal_error.asin();delta=scale*(2*half-2*e0)
        L=(1+arb(1)/1000000).sqrt()*(ell+arb(1)/40+angle_shift)
        if not alpha>0 or not L>radius*alpha:raise ArithmeticError('use short-route support formula separately')
        # Replacing actual route length with its upper estimate is safe as endpoint integrated projection is monotone in its duration.
        projection=L-radius*(alpha-alpha.sin())
        safe=delta-2*projection
        blw=2*radius if d0*( (1-arb(1)/1000000)/(1+arb(121)/1000000000) ).sqrt()>arb.pi()*radius else arb(0)
        floor=max(low(safe),low(blw),0);wanted=d0-3*D/5
        return dict(y=float(Y),theta=[float(th0),float(th1)],initial_chord=[low(d0),up(d0)],meridian_path_upper=up(L),anchor_chord_projection_lower=low(delta),tangent_angle_lower=low(alpha),new_chord_lower=floor,macroscopic_compression_requires_at_most=up(wanted),compression_witness_impossible=bool(floor>up(wanted)))
    y=np.r_[0.,(np.arange(71)+.411)/71,1.];th=(np.arange(91)+.391)*2*np.pi/91;rows=[]
    for rad,u in ((.76,.1),(.85,.8),(.91,1.5)):
        i=int(np.argmin(abs(y-rad)));js=[int(np.argmin(abs(np.angle(np.exp(1j*(th-a)))))) for a in (u,u+np.pi)]
        rows.append(price(q(y[i]),q(th[js[0]]),q(th[js[1]])))
    val=dict(rows=rows,centerline_normal_sine_error_upper=up(normal_error),material_angle_shift_upper=up(angle_shift),scale_lower=low(scale),r=float(radius))
    print('TWO ANCHORED ROUTES OF THREE NEW PAIRS',json.dumps(val,separators=(',',':')))
    (out/'all-three-compression-supports.json').write_text(json.dumps(val,separators=(',',':')))
if __name__=='__main__':main()
