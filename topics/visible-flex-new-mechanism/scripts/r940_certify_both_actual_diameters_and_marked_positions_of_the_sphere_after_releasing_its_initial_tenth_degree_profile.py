"""Independent degree-ten real and complex enclosures for the actual changed initial and terminal spheres."""
from pathlib import Path
import json,sys
import numpy as np
from numba import njit
from flint import arb,ctx
import r940_jointly_release_the_initial_diameter_and_both_ends_of_the_high_degree_fold_corrected_spherical_movie as change
import r940_certify_the_positive_common_parallel_of_the_changed_full_tensor_sphere_at_all_material_and_physical_times as prior
import r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie as mass
from r940_enclose_both_integrals_and_the_scale_and_offset_over_every_time_of_the_analytic_spheres import dy
price=prior.initial.price
def legendre(degree,z):
    """Differentiate the three-term recurrence directly through degree ten."""
    prev=(arb(1),arb(0),arb(0))
    if degree==0:return prev
    curr=(z,arb(1),arb(0))
    for k in range(1,degree):
        f,g,h=curr
        curr,prev=( ((2*k+1)*z*f-k*prev[0])/(k+1),
                    ((2*k+1)*(f+z*g)-k*prev[1])/(k+1),
                    ((2*k+1)*(2*g+z*h)-k*prev[2])/(k+1)),curr
    return curr

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def rounded(x,tol):
    z=float(x.mid());assert abs(x-dy(z))<tol;return z
def kernel(num,mid,half):
    den=4*num;assert den%32==0
    co=[(2*arb.pi()*i/den).cos() for i in range(den)]
    rad=arb('1.2e-16')
    card=np.array([rounded((1+2*sum(co[(i*d)%den] for i in range(1,16))+co[(16*d)%den])/32,rad) for d in range(den)])
    ix=(2*np.arange(num)+int(mid))*(1 if half else 2)
    M=card[(ix[:,None]-np.arange(32)[None,:]*(den//32))%den]
    assert np.max(np.sum(abs(M),axis=1))<3.99999
    return M
def grid(F,T,P):
    left=(T@F.reshape(32,-1)).reshape(len(T),32,6)
    return np.ascontiguousarray((P@left.transpose(1,0,2).reshape(32,-1)).reshape(len(P),len(T),6).transpose(2,1,0))
def native_coefficients(state,seed):
    mode=change.prior.HigherModes(int(state['degrees'][-1]))
    assert np.array_equal(mode.degrees,state['degrees'])
    A0=seed['axes'];ax=np.concatenate([A0]+[b[1] for b in mode.basis.blocks])
    degrees=np.concatenate(([int(np.sqrt(i)) for i in range(len(A0))],mode.degrees))
    C=np.zeros((len(mode.degrees),len(mode.degrees)))
    k=0
    for pol,axes,b in mode.basis.blocks:
        level=int(mode.degrees[k])
        assert np.all(mode.degrees[k:k+len(b)]==level)
        test=np.linspace(-1,1,2*level+3)
        assert np.max(abs(pol(test)-np.polynomial.Legendre.basis(level)(test)))<1e-13
        C[k:k+len(b),k:k+len(b)]=b
        k+=len(b)
    assert k==len(C)
    out=[]
    for i,j in ((0,0),(1,-1)):
        raw=state['physical'][i];h=state['corrections'][j];v=state['new_polynomial_directions'][i]
        zz=[dy(float(a))+dy(float(b)) for a,b in zip(h,v)]
        vec=[dy(float(a)) for a in raw]+[sum(dy(float(a))*b for a,b in zip(row,zz) if a) for row in C]
        out.append(vec)
    return ax,degrees,out,C
def samples(axes,ell,ends):
    co=[[dy(float(x)) for x in a] for a in axes];X=np.zeros((len(ends),32,32,6))
    ang=[2*arb.pi()*i/32 for i in range(32)]
    for i,v in enumerate(ang):
        st,ct=v.sin(),v.cos()
        for j,w in enumerate(ang):
            sf,cf=w.sin(),w.cos();n=(st*cf,st*sf,ct);E=(ct*cf,ct*sf,-st);G=(-sf,cf,arb(0))
            vals=[[arb(0)]*6 for _ in ends]
            for ax,l,vs in zip(co,ell,zip(*ends)):
                z=dot(n,ax);f,g,h=legendre(int(l),z);a=dot(E,ax);b=dot(G,ax);s=f-z*g
                jet=(f,g*a,g*b,s+h*a*a,h*a*b,s+h*b*b)
                for k,c in enumerate(vs):
                    for q in range(6):vals[k][q]+=c*jet[q]
            for k,row in enumerate(vals):X[k,i,j]=[rounded(q,arb('4.6e-16')) for q in row]
    assert np.max(abs(X))<4
    return X
def geomlimits(F,n,D=10):
    rx=kernel(2*n,False,False);g=grid(F,rx,rx);h=np.pi/n
    # Linear interpolation in each coordinate and the one-variable Bernstein inequality for degree D.
    # Each projected real vector has the same scalar bound, giving the identical estimate in Euclidean norm.
    fac=D**2*h*h/4+1e-13;upper=np.max(abs(g),axis=(1,2))/(1-fac)+3e-10
    low=float(g[0].min()-fac*upper[0]-3e-10)
    W=float(np.sqrt((g[:3]**2).sum(axis=0)).max()/(1-fac)+3e-10)
    A=float(np.sqrt(g[3]**2+2*g[4]**2+g[5]**2).max()/(1-fac)+3e-10)
    return g,upper,low,W,A
def fejer_average(n):
    # First Fejer rule on [-1,1], divided by 2 so that the weights sum to 1.
    # Each cosine is enclosed before rounding. The sum of the positive cosine
    # coefficients is below 1, so the aggregate l1 weight error is below 3 n eps.
    c=np.array([rounded((2*arb.pi()*i/(4*n)).cos(),arb('1.2e-16')) for i in range(4*n)])
    k=np.arange(1,n//2);a=2./(4.*k*k-1.)
    w=np.array([(1.-a@c[(2*(2*j+1)*k)%(4*n)])/n for j in range(n)])
    assert w.min()>0 and abs(w.sum()-1)<2e-12
    return w

def moments(F,low,W,A,D=10):
    choices=[]
    for h in np.arange(.005,.045,.0005):
        z=D*h;u=low-W*(np.cosh(z)-1);v=u*u-(W*np.sinh(z))**2
        if min(u,v)<=.0005:continue
        b=W*np.exp(z);val=max(b/u**3,A*np.exp(z)*(2+b*b/v)/(2*u*u))
        n=32*int(np.ceil(np.log(4*np.pi*8*val/(1-np.exp(-h))/2e-7)/h/32))
        choices.append((n,h))
    n,h=min(choices);assert n<=8192
    z=D*dy(h);u=dy(low)-dy(W)*(z.cosh()-1);v=u*u-(dy(W)*z.sinh())**2;assert v>0 and u>0
    b=dy(W)*z.exp();mx=max(b/u**3,dy(A)*z.exp()*(2+b*b/v)/(2*u*u))
    tail=4*arb.pi()*8*mx*(-n*dy(h)).exp()/(1-(-dy(h)).exp())
    L=max(np.sqrt(3)/low**3+3*W/low**4,(2+W**2/low**2)/low**2+
          (2+W**2/low**2)*A/low**3+2*np.sqrt(3)*A*(W/low**4+W**3/low**6))
    mag=max(W/low**3,A*(2+W**2/low**2)/(2*low**2))
    # Two length-32 dot products have <=1e-12 total input error: row 1-norm <4,
    # data <4 with 4.6e-16 errors and weights with 1.2e-16 errors, including both rounds.
    error=tail+dy(4*np.pi*(1.3e-12*L+(9e-15*n+2e-12)*mag)+5e-8)
    T=kernel(n,True,True);P=kernel(n,False,False);weights=fejer_average(n)
    val=np.zeros(2)
    for i in range(0,n,32):
        u,p,q,a,b,c=grid(F,T[i:i+32],P);w2=u*u+p*p+q*q
        area=np.sqrt(w2)/u**3
        mean=(a+c-(p*p*a+2*p*q*b+q*q*c)/w2)/(2*u*u)
        val+=weights[i:i+32]@np.column_stack((area.mean(axis=1),mean.mean(axis=1)))
    return [4*arb.pi()*dy(float(x))+arb(0,1)*error for x in val],n,error
@njit
def cell_geometry(g,bounds,n,s,off):
    h=np.pi/n;minarea=1e20;support=1e20;H=0.
    for i in range(n):
        for j in range(2*n):
            a=g[:,i,j];b=g[:,i+1,j];c=g[:,i,(j+1)%(2*n)];d=g[:,i+1,(j+1)%(2*n)]
            rad=(25*h*h+2e-13)*bounds+8e-11
            v=np.empty((6,2))
            for k in range(6):v[k]=mass.outward(min(a[k],b[k],c[k],d[k])-rad[k],max(a[k],b[k],c[k],d[k])+rad[k])
            u,p,q,A,B,C=v;assert u[0]>.08
            sq=mass.add(mass.add(mass.sq(u),mass.sq(p)),mass.sq(q));inv=mass.outward(1/sq[1],1/sq[0]);w=mass.outward(np.sqrt(sq[0]),np.sqrt(sq[1]))
            pp=mass.mul(A,mass.sq(p));pq=mass.scale(mass.mul(B,mass.mul(p,q)),2.)
            tr=mass.sub(mass.add(A,C),mass.mul(inv,mass.add(mass.add(pp,pq),mass.mul(C,mass.sq(q)))))
            A0=mass.mul(w,mass.outward(u[1]**-3,u[0]**-3));ts=mass.mul(tr,mass.outward(u[1]**-2,u[0]**-2))
            ga=mass.mul(mass.mul(u,mass.det(v)),mass.outward(sq[1]**-1.5,sq[0]**-1.5))
            area=mass.add(mass.add(mass.mul(mass.sq(s),A0),mass.mul(mass.mul(s,off),ts)),mass.mul(mass.sq(off),ga))
            hu=mass.add(mass.mul(s,mass.outward(1/w[1],1/w[0])),off);minarea=min(minarea,area[0]);support=min(support,hu[0])
            vals=np.maximum(np.abs(v[:,0]),np.abs(v[:,1]));l=u[0];grad=np.hypot(vals[1],vals[2]);S=max(vals[3],vals[5])+vals[4]
            H=max(H,1/l+(2*grad+S+u[1])/(l*l)+2*grad**2/l**3)
    return minarea,support,H*(1+1e-12)+2e-7
def diam(F,H,n):
    Z=kernel(2*n,False,False);u=(Z@F[:,:,0]@Z.T)[:n+1]
    a=np.pi*np.arange(2*n)/n;st=np.sin(a);ct=np.cos(a)
    x=np.stack(np.broadcast_arrays(st[:n+1,None]*ct,st[:n+1,None]*st,ct[:n+1,None]+np.zeros((1,2*n))),axis=-1)/u[:,:,None]
    hi,lo,_,_=price.e.diam_grid(x.reshape(-1,3))
    # At farthest points the supporting height is stationary. A grid point is at
    # spherical distance <= h/sqrt(2) via the coordinate path of constant speed bound.
    return (lo-arb('1e-7')).union(hi+dy(H)*arb.pi()**2/(2*n*n)+arb('1e-7'))
def point(n,axes,ell,c,s,d):
    u=arb(0);g=[arb(0)]*3
    for a,l,b in zip(axes,ell,c):
        z=dot(a,n);f,h,_=legendre(int(l),z);u+=b*f
        for i in range(3):g[i]+=b*h*a[i]
    gg=dot(n,g);v=[x-y*gg for x,y in zip(g,n)];w=(u*u+dot(v,v)).sqrt()
    return [s*y/u+d*(u*y+x)/w for y,x in zip(n,v)]
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    get=lambda f:np.load(next(root.rglob(f)))
    Q=get('actual-fold-sphere-with-both-endpoints-and-own-initial-diameter-released.npz');seed=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    frozen=get(cfg.get('frozen_material_reference','frozen-full-tensor-parallel-physical-and-material-movie.npz'));orig=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    axes,ell,C,bank=native_coefficients(Q,seed);X=samples(axes,ell,C)
    np.savez_compressed(out/'literal-physical-tenth-degree-mode-axes-and-support-basis.npz',axes=axes,degrees=ell,mode_matrix=bank,
        physical=Q['physical'],corrections=Q['corrections'],times=Q['times'],new_polynomial_directions=Q['new_polynomial_directions'])
    raw=mass.build_samples(seed['axes'],orig['coeff'][[0]])[:,:,0];(a0,m0),_,_=price.true_moments(raw);ref=m0*m0-4*arb.pi()*a0
    offset=dy(float(bal['offset']))+dy(float(frozen['offset']))
    ax=[[dy(float(q)) for q in v] for v in axes];dirs=[prior.initial.e.unit([dy(float(y)) for y in v]) for v in frozen['marked']]
    mats=[[[dy(float(y)) for y in v] for v in ar] for ar in frozen['field'][:2]]
    harm=prior.angular.polynomials(int(np.sqrt(len(mats[0])))-1)
    pts=[];dd=[];details=[]
    for j,F in enumerate(X):
        grid0,U,l,w,A=geomlimits(F,cfg['shape_grid']);(a,m),ng,er=moments(F,l,w,A)
        scale=(ref/(m*m-4*arb.pi()*a)).sqrt();off=offset+(m0-scale*m)/(4*arb.pi())
        asbox=lambda z:(float(z.lower())-2e-12,float(z.upper())+2e-12)
        print('DIRECTED RAW HIGHER SECTION MOMENTS',j,ng,str(a),str(m),str(scale),str(off),flush=True)
        (out/f'directed-moment-bounds-section-{j}.json').write_text(json.dumps(dict(area=asbox(a),mean=asbox(m),scale=asbox(scale),offset=asbox(off))))
        J,Hs,H=cell_geometry(grid0,U,cfg['shape_grid'],asbox(scale),asbox(off));assert J>0 and Hs>0
        size=scale*diam(F,H,cfg['diameter_grid'])+2*off
        dd.append(size);pts.append([point(prior.angular.mapped(v,mats[j],harm),ax,ell,C[j],scale,off) for v in dirs])
        details.append(dict(diameter_lower=str(size.lower()),diameter_upper=str(size.upper()),
             diameter_bounds=[float(np.nextafter(float(size.lower()),-np.inf)),float(np.nextafter(float(size.upper()),np.inf))],scale=str(scale),offset=str(off),
             area_factor_lower=J,radial_support_lower=Hs,raw_position_second_upper=H,integral_grid=ng,integral_error=str(er)))
        print('TRUE RELEASED HIGHER-DEGREE ENDPOINT',j,details[-1],flush=True)
    signs=[price.signed(pts[0],pts[1],w,sg) for w,sg in zip(frozen['weights'],(1,-1))]
    target=3*dd[0].upper()/10;gap=(dd[1].lower()-dd[0].upper())/2
    report=dict(sections=details,signed=[str(q) for q in signs],required=str(target),hausdorff_lower=str(gap),passes=[bool(q>target) for q in signs])
    print('TRUE BOTH SIGNS INITIAL DIAMETER AND UNMARKED GAP',report['signed'],report['required'],report['hausdorff_lower'],report['passes'],flush=True)
    (out/'directed-higher-degree-physical-initial-and-terminal-diameter-and-macro.json').write_text(json.dumps(report))
if __name__=='__main__':main()
