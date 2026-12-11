"""Prove the actual spherical material map is smoothly connected to the identity and price its two physical signs."""
import sys,json,math
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_enclose_the_full_hersch_centered_charts_and_their_physical_area_on_the_two_integral_spherical_endpoints as cert
import r940_restore_the_exact_area_and_mean_curvature_through_the_forty_two_physical_sphere_changes as restored
import r940_reselect_the_complete_macroscopic_configuration_under_both_intrinsic_distance_windows_before_a_joint_physical_step as release

initial=restored.initial
mass=cert.mass
dy=mass.dy


def polynomials(L):
    ps=[[arb(1)],[arb(0),arb(1)]]
    for l in range(1,L):
        z=[arb(0)]+[(2*l+1)*v for v in ps[l]]
        for j,v in enumerate(ps[l-1]):z[j]-=l*v
        ps.append([v/(l+1) for v in z])
    out=[]
    for l,coeff in enumerate(ps):
        for m in range(l+1):
            factor=((-1)**m)*(arb((2*l+1)*(2 if m else 1))*math.factorial(l-m)/math.factorial(l+m)).sqrt()
            out.append((m,coeff,factor));coeff=[j*v for j,v in enumerate(coeff) if j]
    return out


def mapped(n,cc,bank):
    x,y,z=n;real=[arb(1)];imag=[arb(0)]
    for _ in range(max(m for m,_,_ in bank)):
        a=real[-1];b=imag[-1];real.append(x*a-y*b);imag.append(y*a+x*b)
    k=0;res=[arb(0) for _ in range(3)]
    for m,co,fac in bank:
        t=arb(0)
        for v in co[::-1]:t=t*z+v
        for w in ([real[m]] if not m else [real[m],imag[m]]):
            for h in range(3):res[h]+=fac*t*w*cc[k][h]
            k+=1
    return initial.e.unit(res)


def det(a,b,c):
    return np.sum(a*np.cross(b,c),axis=-1)


def bernstein_values(X,Y):
    A,B,C=np.split(X,3,axis=2);D,E,F=np.split(Y,3,axis=2)
    return np.stack((det(A,B,C),(det(D,B,C)+det(A,E,C)+det(A,B,F))/3,
                     (det(A,E,F)+det(D,B,F)+det(D,E,C))/3,det(D,E,F)),axis=2)


def complete(X,Y,L,n,sub):
    # The signed determinant in two true spherical directions is cubic in time,
    # degree at most 3L in either torus argument. Bound all four Bernstein coefficients.
    assert 3*L<32 and max(abs(X).max(),abs(Y).max())<6
    ks=np.arange(-3*L,3*L+1);N=64
    cs=np.array([mass.sm((2*arb.pi()*z/N).cos()) for z in range(N)])
    sn=np.array([mass.sm((2*arb.pi()*z/N).sin()) for z in range(N)])
    ix=(-ks[:,None]*np.arange(N))%N;D=(cs[ix]+1j*sn[ix])/N
    cs=np.array([mass.sm((arb.pi()*z/n).cos()) for z in range(2*n)])
    sn=np.array([mass.sm((arb.pi()*z/n).sin()) for z in range(2*n)])
    ix=(np.arange(2*n)[:,None]*ks[None])%(2*n);T=cs[ix]+1j*sn[ix]
    KK=ks[:,None]**2+ks[None,:]**2;lo=1e12
    for j in range(sub):
        a=j/sub;b=(j+1)/sub
        v=bernstein_values((1-a)*X+a*Y,(1-b)*X+b*Y)
        coeff=np.einsum('gi,ijv->gjv',D,v,optimize=True)
        coeff=np.einsum('pj,gjv->gpv',D,coeff,optimize=True)
        # True node fields have individual absolute rounding error <2e-15.
        # This covers their affine combinations, three products, DFT/dot and twiddles.
        assert np.max(abs(v))<400
        delta=6e-10
        M=np.sum((abs(coeff)+delta)*KK[:,:,None],axis=(0,1))*(1+3e-10)+1e-7
        fy=np.einsum('bj,ajv->abv',T,coeff,optimize=True)
        corners=np.einsum('ia,ajv->ijv',T[:n+1],fy,optimize=True).real
        err=delta*(len(ks)**2)+1e-7
        low=corners.min(axis=(0,1))-M*(np.pi/n)**2/8-err
        lo=min(lo,float(low.min()))
    return lo


def exact_position(ray,c,ax,s,d):
    u,g=initial.e.sphere_field(ray,ax,c);w=(u*u+sum(q*q for q in g)).sqrt()
    return [s*x/u+d*(u*x+y)/w for x,y in zip(ray,g)]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=176
    get=lambda f:np.load(next(root.rglob(f)))
    z=np.load(next((root/'object').rglob('actual-material-map-and-surface-on-the-connected-two-integral-sphere.npz')))
    ch=json.loads(next(root.rglob('a-concrete-initial-mass-station-and-two-physical-macro-marks.json')).read_text())['chosen']
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    station=get('recentered-stokes-mass-levels-and-independent-orientation-crosschecks.npz')['stations']
    ax=z['axes'];axis=[[dy(q) for q in row] for row in ax];new=z['physical'][-1];cc=z['angular'][-1]
    L=math.isqrt(len(cc))-1;assert (L+1)**2==len(cc)
    # The linear degree-one part defines a literal orientation-preserving linear transformation.
    cbase=np.zeros_like(cc);cbase[1:4]=cc[1:4]
    lin=np.array([-cbase[2],-cbase[3],cbase[1]]);l=[[dy(x) for x in row] for row in lin]
    dg=sum(l[0][j]*(l[1][(j+1)%3]*l[2][(j+2)%3]-l[1][(j+2)%3]*l[2][(j+1)%3]) for j in range(3));assert dg>0
    tables=[];a,b=cert.table(L,cbase),cert.table(L,cc)
    for n,sub in cfg['grids']:
        lower=complete(a,b,L,n,sub);tables.append([n,sub,lower])
        print('COMPLETE MATERIAL ISOTOPY AT THE ACTUAL SPECTRAL ENDPOINT',L,tables[-1],flush=True)
        if lower>0:break
    # Complete endpoint and both displacement evaluations still make sense if the straight material homotopy has folds.
    end=complete(b,b,L,512,1);coef=[[dy(v) for v in row] for row in cc]
    j=ch['interval'];t=dy(ch['local_time']);beta=dy(ch['beta'][0]).union(dy(ch['beta'][1]))
    C=[(1-t)*dy(x)+t*dy(y)+beta*dy(q) for x,y,q in zip(old['coeff'][j],old['coeff'][j+1],old['donor'])]
    Xin=mass.build_samples(ax,np.vstack((old['coeff'],old['donor'])));_,ref,_,_,_,_,_=initial.e.endpoint(Xin,0,station[0,3:5],1536,32)
    X=mass.build_samples(ax,new[None])[:,:,0];(A,M),quad,er=initial.price.true_moments(X)
    scale=(ref[1]/(M*M-4*arb.pi()*A)).sqrt();offset=dy(float(bal['offset']))+(ref[0]-scale*M)/(4*arb.pi())
    vdir=z['initial'];w=z['weights'];bank=polynomials(L);R=[[dy(v) for v in row] for row in vdir]
    rays=[initial.e.unit(v) for v in R];now=[mapped(v,coef,bank) for v in rays]
    xa=[exact_position(v,C,axis,arb(ch['s']),arb(ch['d'])) for v in rays]
    co=[dy(v) for v in new];xb=[exact_position(v,co,axis,scale,offset) for v in now]
    # Choose another finite distribution only on the very same computed physical material points.
    xx=np.array([[float(q.mid()) for q in row] for row in xa]);yy=np.array([[float(q.mid()) for q in row] for row in xb])
    wt=[release.free.weights(xx,yy,k,400) for k in (1,-1)]
    reports=[[str(initial.price.signed(xa,xb,ww,sg)) for ww,sg in zip(weights,(1,-1))] for weights in (w,wt)]
    di,H=initial.price.raw_diam(X,cfg['diameter']);du=scale*di.upper()+2*abs(offset)
    im=(arb(ch['initial_chord']).lower()-du)/2
    print('LITERAL NEW PHYSICAL ENDPOINT, TWO O3 SIGNS, DIAMETER AND IMAGE',end,str(scale),str(offset),reports,str(du),str(im),flush=True)
    np.savez_compressed(out/'complete-material-isotopy-and-signed-physical-endpoint-witness.npz',linear=cbase,angular=cc,physical=new,axes=ax,weights=wt,marked=vdir)
    (out/'certified-change-of-world-and-material-endpoint.json').write_text(json.dumps(dict(steps=len(z['physical'])-1,degree=L,linear_det=str(dg),isotopy=tables,endpoint=end,signs=reports,diameter_upper=str(du),image_gap=str(im),quadrature=quad,quad_error=er,scale=str(scale),offset=str(offset))))
if __name__=='__main__':main()
