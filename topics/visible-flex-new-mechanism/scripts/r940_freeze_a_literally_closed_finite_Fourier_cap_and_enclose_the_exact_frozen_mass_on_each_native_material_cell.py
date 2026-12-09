"""Freeze one finite-Fourier, C2 Hermite closed cap on the K20 material and rigorously enclose the original material mass."""
import sys,json,time,hashlib
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.fft import dct
from flint import arb,ctx,fmpq
from numpy.polynomial import chebyshev as ch
import r940_reprice_the_frozen_radial_quotient_in_extended_precision_and_resolve_the_full_radial_frequency_of_the_closed_cartesian_cap as wide
import r940_enclose_a_free_cylindrical_waist_and_its_inverse_designed_polar_height_mode as rigorous
ctx.prec=150
def A(x):
    n,d=float(x).as_integer_ratio();return arb(n)/d
def rup(x):
    a=float(x.upper())
    while A(a)<x.upper():a=np.nextafter(a,np.inf)
    return a
def qval(q):return arb(q.numerator)/q.denominator
def nc(n):
    rows=[[Fraction(i,n)**k for i in range(n+1)]+[Fraction(1,k+1)] for k in range(n+1)]
    for i in range(n+1):
        m=next(j for j in range(i,n+1) if rows[j][i]);rows[i],rows[m]=rows[m],rows[i]
        q=rows[i][i];rows[i]=[a/q for a in rows[i]]
        for k in range(n+1):
            if i!=k:
                q=rows[k][i];rows[k]=[a-q*b for a,b in zip(rows[k],rows[i])]
    return [qval(row[-1]) for row in rows]
def verify_mass(co,beta,controls=None):
    # The NC degree-12 bound uses |j_s|<1000 on complex disks of radius 1/32 about [0,1].
    # For y disks of radius 1/160, |s-s0|<0.026, whence |m|<1e15 whenever the checked real center m<10.
    generalized=controls is not None
    cc=[A(c) for c in controls] if generalized else [arb(0)]*6
    if len(cc)!=6:raise ValueError("six real radial controls are required")
    # |s-s_center|<.026 and |s(1-s)|<.28 throughout the complex material disk.
    weight=abs(A(beta))+A(1.1)*abs(cc[0])+A(1.5)*abs(cc[1])+A(1.7)*sum(abs(c) for c in cc[2:5])
    large=(arb(10)**15*(arb(28)/100*weight+abs(cc[5])).exp()) if generalized else arb(10)**15
    parts,deg=co.shape[0],co.shape[1]-1;weights=nc(12);ws=1+sum(abs(v) for v in weights)
    pi=arb.pi();t=[(1+(pi*k/deg).cos())/2 for k in range(deg+1)];t[0]=arb(1);t[-1]=arb(0)
    Ct=[[((pi*k*j)/deg).cos() for j in range(deg+1)] for k in range(deg+1)]
    I=arb(0);current=arb(0);worst=arb(0);max_mass=arb(0);max_err=arb(0);b=A(beta);sum_quad=arb(0)
    for j in reversed(range(parts)):
        coeff=[A(v) for v in co[j]]
        for k,tk in enumerate(t):
            y=(arb(j)+tk)/parts;s=1-y**4;ds=s-current
            if k:
                Q=arb(0)
                for l,w in enumerate(weights):
                    x=current+ds*l/12;Q+=w*rigorous.functions(x,"pole" if x.mid()<.5 else "waist")[3]
                q=16*abs(ds)
                if not q<.25:raise ArithmeticError("quadrature disk too narrow")
                err=abs(ds)*ws*1000*q**13/(1-q);sum_quad+=err;I+=ds*Q+arb(0,err.upper())
            current=s;g,_,_,_,a=rigorous.functions(s,"pole" if s.mid()<.5 else "waist")
            base=rigorous.MU*(g+I).exp()/a**8
            if not base>0 or not base<10:raise ArithmeticError("failed real base mass enclosure")
            x=2*s-1;chi=s*(1-s);terms=(chi*x,chi*(x*x-arb(1)/3),chi*(2*pi*s).sin(),chi*(4*pi*s).sin(),chi*(6*pi*s).sin(),arb(1))
            m=base*(b*chi+sum(a0*t0 for a0,t0 in zip(cc,terms))).exp()
            if not m>0:raise ArithmeticError("failed positive mass enclosure")
            max_mass=max(max_mass,m.upper());mfit=sum(v*c for v,c in zip(coeff,Ct[k]));worst=max(worst,abs(mfit-m).upper())
        # The geometric Taylor tail on this real cell is uniform. The discrete Chebyshev-Lobatto
        # interpolation operator has sup norm <=2*deg+1 from its DCT-I coefficients.
    ratio=arb(80)/parts;
    if not ratio<1:raise ValueError("material cells are wider than the complex Taylor disk")
    tail=large*ratio**(deg+1)/(1-ratio);max_err=(2*deg+1)*worst+(2*deg+2)*tail
    if not generalized and not max_err<arb(1)/10**8:raise ArithmeticError(("mass polynomial achieved",str(max_err),str(worst),str(sum_quad)))
    return dict(disk_absolute_mass_upper=rup(large),material_definition="free-waist-base-six-smooth-controls-v1",beta=float(beta),controls=[float(x) for x in cc],complete_mass_absolute_error=rup(max_err),actual_node_error=rup(worst),global_quadrature_allowance=rup(sum_quad),largest_node_mass=rup(max_mass),complex_tail=rup(tail))
def radial_second(first,spacing):
    out=np.zeros_like(first);n=len(first)
    for i in range(n):
        j=min(max(i-3,0),n-7);x=np.arange(j,j+7)-i
        a=np.vstack([x**q for q in range(7)]);v=np.zeros(7);v[1]=1
        out[i]=np.linalg.solve(a,v)@first[j:j+7]/spacing
    return out
def freeze_position(position,closed,beta,controls,out,parts=512,horizontal_max=85,shape_angles=512):
    """Freeze one C2 finite world from a position and its centered angular primitive; independently certify this exact beta/control mass."""
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    controls=np.asarray(controls,float);K=len(position.k)-1
    if controls.shape!=(6,) or not np.isfinite(controls).all() or not np.isfinite(beta) or parts<=80 or horizontal_max%2!=1 or shape_angles<=2*horizontal_max:
        raise ValueError("invalid material or world sampling specification")
    y=np.arange(parts+1)/parts;th=2*np.pi*np.arange(shape_angles)/shape_angles;nu=np.arange(-horizontal_max,horizontal_max+1,2)
    av=[];dav=[]
    for yy in np.array_split(y,max(1,(len(y)+15)//16)):
        f=position.fields(yy,th);v,dv=closed.angular(yy,th)
        T=1j*np.exp(1j*(th+v));L=np.sqrt(f['L'])
        for dst,vec in ((av,L*T),(dav,(f['Ly']/(2*L)+1j*L*dv)*T)):
            fc=np.fft.fft(vec,axis=1)/len(th)
            dst.append((fc[:,nu%len(th)]/(1j*nu)).real)
    av=np.concatenate(av);av[:,nu==1]-=1;dav=np.concatenate(dav);av[-1]=0;dav[0]=0
    add=radial_second(dav,1/parts);add[0]=0
    s,W,U,Uy,AN,ANy=position.wave(y);Z=np.column_stack((W[0],AN[1:].T))
    dv0=np.empty(len(y));dv0[0]=Uy[0,0]/8;dv0[1:]=(U[0,1:]-7*W[0,1:])/y[1:]
    dZ=np.column_stack((dv0,ANy[1:].T));Z[-1,2:]=0;ddZ=radial_second(dZ,1/parts)
    degree=40;cz=np.cos(np.pi*np.arange(degree+1)/degree);yy=((np.arange(parts)[:,None]+(1+cz)/2)/parts).ravel()
    m=position.mass(yy).reshape(parts,-1);co=dct(m,axis=1,type=1)/degree;co[:,0]*=.5;co[:,-1]*=.5
    path=out/'frozen-closed-polynomial-cap-and-mass.npz'
    np.savez_compressed(path,H=np.stack((av,dav,add),axis=1),Z=np.stack((Z,dZ,ddZ),axis=1),mass=co,horizontal_modes=nu,beta=beta,controls=controls)
    stat=verify_mass(co,beta,controls)
    stat.update(parts=parts,material_degree=degree,height_modes=K,horizontal_mode_range=[int(nu[0]),int(nu[-1])],real_coefficients_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    (out/'certified-frozen-mass.json').write_text(json.dumps(stat,allow_nan=False,separators=(',',':')))
    return path,stat

def main():
    begin=time.perf_counter();root,out=map(Path,sys.argv[1:3]);out.mkdir(exist_ok=True)
    f,=root.rglob('fixed-integral-K20.npz')
    if hashlib.sha256(f.read_bytes()).hexdigest()!="1cb33155ab26ba212962d67243f12a7fbfd2631b341a5873d6041eee474d561f":raise ArithmeticError("wrong K20 coefficient input")
    with np.load(f) as a:z=np.r_[a['integral_parameters'].ravel(),a['beta']]
    p=wide.frozen.original.Profile();w=wide.Wide(p,z,20,288);closed=wide.frozen.HalfTurn(p,z,20,288,position=w)
    parts=512;y=np.arange(parts+1)/parts;th=2*np.pi*np.arange(512)/512;nu=np.arange(-85,86,2)
    av=[];dav=[]
    for yy in np.array_split(y,30):
        f=w.fields(yy,th);v,dv=closed.angular(yy,th);T=1j*np.exp(1j*(th+v));L=np.sqrt(f['L'])
        for dst,vec in ((av,L*T),(dav,(f['Ly']/(2*L)+1j*L*dv)*T)):
            fc=np.fft.fft(vec,axis=1)/len(th)
            dst.append((fc[:,nu%len(th)]/(1j*nu)).real)
    av=np.concatenate(av);av[:,nu==1]-=1;dav=np.concatenate(dav);av[-1]=0;dav[0]=0
    add=radial_second(dav,1/parts);add[0]=0
    s,W,U,_,AN,ANy=w.wave(y);Z=np.column_stack((W[0],AN[1:].T));dv0=ch.chebval(2*y.astype(np.longdouble)-1,w.expanded[1][0])
    dZ=np.column_stack((np.asarray(dv0,float),ANy[1:].T));Z[-1,2:]=0;ddZ=radial_second(dZ,1/parts)
    degree=40;cz=np.cos(np.pi*np.arange(degree+1)/degree);yy=((np.arange(parts)[:,None]+(1+cz)/2)/parts).ravel()
    m=w.mass(yy).reshape(parts,-1);co=dct(m,axis=1,type=1)/degree;co[:,0]*=.5;co[:,-1]*=.5
    path=out/'frozen-closed-polynomial-cap-and-mass.npz';np.savez_compressed(path,H=np.stack((av,dav,add),axis=1),Z=np.stack((Z,dZ,ddZ),axis=1),mass=co,horizontal_modes=nu,beta=z[-1])
    stat=verify_mass(co,z[-1]);stat.update(parts=parts,material_degree=degree,horizontal_mode_range=[int(nu[0]),int(nu[-1])],real_coefficients_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),elapsed=time.perf_counter()-begin)
    (out/'certified-frozen-mass.json').write_text(json.dumps(stat,allow_nan=False,separators=(',',':')))
    print('CERTIFIED COMPLETE FROZEN POLYNOMIAL MASS',json.dumps(stat,separators=(',',':')),flush=True)
if __name__=='__main__':main()
