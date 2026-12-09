"""Enclose all three relative Gram entries on every material cell of one literal Hermite/Fourier sphere. Numerical grids are used only through explicit polynomial norm inequalities."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=150
def ex(x):
    n,d=float(x).as_integer_ratio();return arb(n)/d
def out(x):
    a=float(x.upper())
    while ex(a)<x.upper():a=np.nextafter(a,np.inf)
    return a
def low(x):
    a=float(x.lower())
    while ex(a)>x.lower():a=np.nextafter(a,-np.inf)
    return a
def upward(x):return np.nextafter(x,np.inf)
tiny=1e-290
class I:
    __array_priority__=1000
    def __init__(self,a,r=0.):self.a=np.asarray(a);self.r=np.asarray(r)
    def __add__(x,y):
        if not isinstance(y,I):y=I(y)
        m=x.a+y.a;b=x.r+y.r
        return I(m,(b+2e-15*(abs(x.a)+abs(y.a)+b)+tiny)*(1+2e-15))
    __radd__=__add__
    def __neg__(x):return I(-x.a,x.r)
    def __sub__(x,y):return x+(-y if isinstance(y,I) else -np.asarray(y))
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        if not isinstance(y,I):y=I(y)
        m=x.a*y.a;b=abs(x.a)*y.r+x.r*abs(y.a)+x.r*y.r
        return I(m,(b+4e-15*(abs(m)+b)+tiny)*(1+4e-15))
    __rmul__=__mul__
    def absmax(x):return float(np.max(upward(abs(x.a)+x.r)))
def bil(a,b):return a[0]*b[0]+a[1]*b[1]
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def midpoint(x):
    v=float(x.mid());return v,out(abs(x-ex(v)))
def lookup(n):
    a=[midpoint((2*arb.pi()*j/n).cos()) for j in range(n)]
    b=[midpoint((2*arb.pi()*j/n).sin()) for j in range(n)]
    err=max(max(e for v,e in a),max(e for v,e in b))
    if err>3e-16:raise ArithmeticError(("angle lookup",err))
    return np.array([v for v,e in a]),np.array([v for v,e in b])
def angular(co,k,table,n,angular_derivative=0):
    # Accepted binary64 evaluation has at most 2*len(k)+O(1) arithmetic stages per dot product.
    ix=(k[:,None]*np.arange(n)[None,:])%n;f=table[ix]
    weights=np.ones(len(k)) if not angular_derivative else angular_derivative*k
    w=co*weights
    center=np.zeros(w.shape[:-1]+(n,))
    for i in range(len(k)):center+=w[...,i,None]*f[i]
    rad=(np.sum(abs(w),axis=-1,keepdims=True)*(1+1e-12)+tiny)*1e-13+tiny
    return center,rad
def aweights(v,scale,deriv):
    c=[[1,0,0,-10,15,-6],[0,0,0,10,-15,6],[0,1,0,-6,8,-3],[0,0,0,-4,7,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,.5,-1,.5]]
    weights=[]
    for poly,pow0 in zip(c,(0,0,1,1,2,2)):
        if deriv:poly=[i*p for i,p in enumerate(poly)][1:]
        t=arb(0)
        for x in reversed(poly):t=t*v+ex(x)
        weights.append(t*scale**(pow0-deriv))
    return weights
def decode(P,d,n):
    pi=arb.pi();u=[(1-(pi*i/d).cos())/2 for i in range(d+1)];u[0]=arb(0);u[-1]=arb(1)
    M=[];Mr=[]
    for order in (0,1):
        a=[[midpoint(t) for t in aweights(v,arb(1)/P,order)] for v in u]
        M.append(np.array([[v for v,e in row] for row in a]));Mr.append(np.array([[e for v,e in row] for row in a]))
    xyz=[[midpoint((pi*(d-i)*k/d).cos()) for k in range(n+1)] for i in range(d+1)]
    if max(e for a in xyz for _,e in a)>3e-16:raise ArithmeticError("material Chebyshev lookup")
    cc=np.array([[v for v,e in a] for a in xyz])
    return M,Mr,u,cc
def evaluate(field,j,M,Mr):
    mid,rad=field;n=mid.shape[-1];rows=np.stack((mid[j,0],mid[j+1,0],mid[j,1],mid[j+1,1],mid[j,2],mid[j+1,2]))
    er=np.stack((rad[j,0],rad[j+1,0],rad[j,1],rad[j+1,1],rad[j,2],rad[j+1,2]))
    cen=np.zeros((len(M),rows.shape[1]));rr=np.zeros_like(cen);s=np.zeros_like(cen)
    for i in range(6):
        m=M[:,i,None];mr=Mr[:,i,None];u=rows[i];b=er[i]
        cen+=m*u;s+=abs(m)*abs(u);rr+=abs(m)*b+mr*(abs(u)+b)
    return I(cen,(rr+3e-14*s+tiny)*(1+3e-14))
def material_layout(path,z,mass):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=mass['real_coefficients_sha256']:
        raise ValueError("coefficient file does not match the directed material certificate")
    H=z['H'];Z=z['Z'];co=z['mass'];k=z['horizontal_modes'];P=len(co);K=Z.shape[-1]-1
    if K<1 or P<8 or co.shape!=(P,41) or Z.shape!=(P+1,3,K+1) or H.shape!=(P+1,3,len(k)):
        raise ValueError("inconsistent material array shapes")
    if not np.issubdtype(k.dtype,np.integer) or not len(k) or np.any(k%2==0) or len(set(k.tolist()))!=len(k):
        raise ValueError("horizontal modes must be distinct odd integers")
    if not all(np.isfinite(a).all() for a in (H,Z,co,k)) or np.any(H[-1,0]) or np.any(H[0,1:]) or np.any(Z[-1,0,2:]):
        raise ValueError("the actual coefficient file fails a pole or waist jet identity")
    if 'controls' in z.files:
        if mass.get('material_definition')!='free-waist-base-six-smooth-controls-v1' or not np.array_equal(z['controls'],mass['controls']) or float(z['beta'])!=mass['beta']:
            raise ValueError("material control mismatch")
    err=mass['complete_mass_absolute_error']
    if not np.isfinite(err) or err<0:raise ValueError("invalid mass enclosure")
    hmax=int(max(abs(k)));gdeg=2*max(hmax,2*K,1);sdeg=max(2*hmax+2*K,gdeg)
    nt=1<<(max(64,(49*int(sdeg)+9)//10)-1).bit_length()
    return P,K,gdeg,sdeg,nt

def table(path,split,parts,checkpoint):
    z=np.load(path);H=z['H'];Z=z['Z'];co=z['mass'];k=z['horizontal_modes'];P=len(co)
    mass=json.loads((path.parent/'certified-frozen-mass.json').read_text());P,K,gdeg,sdeg,angles=material_layout(path,z,mass)
    start,stop=(P*split)//parts,(P*(split+1))//parts;dep=176
    c,s=lookup(angles);E=(I(c[None,:],3e-16),I(s[None,:],3e-16));Et=(-E[1],E[0])
    hz=(angular(H,k,c,angles),angular(H,k,s,angles));ht=(angular(H,k,s,angles,-1),angular(H,k,c,angles,+1))
    jj=2*np.arange(1,K+1);B=angular(Z[:,:,1:],jj,c,angles);Bt=angular(Z[:,:,1:],jj,s,angles,-1)
    V=(Z[:,:,:1],np.zeros_like(Z[:,:,:1]));M,Mr,u,cm=decode(P,dep,40)
    me=mass['complete_mass_absolute_error']
    # Along a cell affine z=cos(v) change, a degree-64 radial polynomial becomes a bounded degree-64 trigonometric polynomial.
    # Maximal sampling distances are pi/(2*dep) and pi/angles. Bounding successively gives the product constant.
    pi=arb.pi()
    def factor(angular_degree):
        # The derivative is zero at a real scalar absolute extremum. Apply Bernstein twice and Taylor once.
        return out(1/((1-(pi*64/(2*dep))**2/2)*(1-(pi*angular_degree/angles)**2/2)))
    fac=factor(gdeg);facs=factor(sdeg);qtime=time.perf_counter()
    hlo=arb(1)/40;hhi=arb(1)/40;rows=[];worst=[0,0,0];max_sample=0.;support=np.inf;diam=0.;maxr=0.;imax=0;unit_support=np.inf
    for j in range(stop):
        norm=sum(abs(ex(a)) for a in co[j,1:]);mn=ex(co[j,0])-norm-ex(me);mx=ex(co[j,0])+norm+ex(me)
        if not mn>0:raise ArithmeticError(("mass lower",j))
        hl=hlo;hu=hhi+2*mx/P;hlo+=2*mn/P;hhi=hu
        if j<start:continue
        yl=arb(j)/P;yr=arb(j+1)/P;den=yl**6+(1-yr**4)*mn**2
        exacty=[(j+t)/P for t in u];yy=[midpoint(t) for t in exacty];y=I(np.array([a for a,b in yy])[:,None],np.array([b for a,b in yy])[:,None])
        y2=y*y;y3=y*y2;y4=y2*y2;y6=y3*y3;y7=y6*y;s0=1-y4
        m0=np.zeros(len(cm))
        for k0,a0 in enumerate(co[j]):m0+=cm[:,k0]*a0
        mcerr=(sum(abs(co[j]))*(1+1e-12)+tiny)*1e-13+me
        # This single interval contains the values of both polynomial endpoints mfit +/- me; all target formulas below are affine in m.
        mf=I(m0[:,None],mcerr*(1+1e-13)+tiny);h=I((low(hl)+out(hu))/2,(out(hu)-low(hl))*.5+3e-14)
        ev=lambda ff,dd=0:evaluate(ff,j,M[dd],Mr[dd])
        H0=tuple(ev(a) for a in hz);Hy=tuple(ev(a,1) for a in hz);Ht=tuple(ev(a) for a in ht)
        Dz=tuple(-y3*a+s0*b*.5 for a,b in zip(H0,Hy))
        b=ev(B);bt=ev(Bt);zz=ev(V)+s0*b;zu=7*zz+y*(ev(V,1)-4*y3*b+s0*ev(B,1))
        e11=-2*y3*bil(E,Dz)+bil(Dz,Dz)+s0*y6*(mf*zu+.25*y6*zu*zu)
        e12=-y3*bil(E,Ht)+bil(Dz,Et)+bil(Dz,Ht)+s0*y7*(mf+.5*y6*zu)*bt
        e22=2*bil(Et,Ht)+bil(Ht,Ht)+s0*y7*y7*bt*bt
        bounds=[out(ex(fac)*ex(q.absmax())/d) for q,d in zip((e11,e12,e22),(den,den.sqrt(),arb(1)))]
        smax=max(float(abs(q.a).max())/dd for q,dd in zip((e11,e12,e22),(low(den),low(den.sqrt()),1.)))
        dL=-y3*det(E,Ht)+det(Dz,Et)+det(Dz,Ht);da=det(E,Ht)+det(H0,Et)+det(H0,Ht)
        daL=det(E,Dz)-y3*det(H0,E)+det(H0,Dz)
        diff=y3*y7*zz-(h+y7*zz)*dL+s0*mf*da+.5*s0*y6*zu*(1+da)-s0*y7*bt*daL
        slb=low(hl*yl**3+(1-yr**4)*mn-ex(facs)*ex(diff.absmax()))
        d2=s0*(2*bil(E,H0)+bil(H0,H0))+2*h*y7*zz+y7*y7*zz*zz
        db=out(2*(1-yl**4+hu**2+ex(facs)*ex(d2.absmax())).sqrt())
        total=out(ex(bounds[1])+max(ex(bounds[0]),ex(bounds[2])))
        if total>maxr:maxr=total;imax=j
        support=min(support,slb);den_hi=yr**6+(1-yl**4)*mx**2
        if slb>0:unit_support=min(unit_support,low(ex(slb)/(den_hi.sqrt()*(1+ex(total)))))
        else:unit_support=min(unit_support,slb)
        diam=max(diam,db);max_sample=max(max_sample,smax);worst=np.maximum(worst,bounds).tolist()
        if not np.isfinite([total,slb,db,smax]).all():raise ArithmeticError(("nonfinite actual cell",j))
        rows.append([j,*bounds,total,slb,db])
        if j%16==15:
            checkpoint.write_text(json.dumps(rows,separators=(",",":"),allow_nan=False));print("COMPLETE SPATIAL GRAM CELL",j,maxr,support,diam,flush=True)
    return dict(cells=[start,stop],count=len(rows),new_material_slices=P,covered_fraction=len(rows)/P,component_bounds=worst,maximum_relative_Gershgorin=maxr,maximum_cell=imax,
       maximum_sampled_component=max_sample,minimum_unnormalized_radial_support=support,minimum_positive_unit_radial_support=unit_support,centered_D_upper=diam,norm_factors=[fac,facs],mesh_per_cell=[dep+1,angles],mass_error=me,elapsed=time.perf_counter()-qtime),rows
def main():
    root,out=map(Path,sys.argv[1:3]);split,parts=map(int,sys.argv[3:5]);out.mkdir(exist_ok=True);p,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz')
    st,rows=table(p,split,parts,out/("certified-prefix-"+str(split)+".json"));(out/('complete-spatial-gram-'+str(split)+'.json')).write_text(json.dumps(dict(summary=st,rows=rows),separators=(',',':'),allow_nan=False));print('COMPLETE SPATIAL THREE-GRAM AND RADIAL COVER',json.dumps(st,separators=(',',':')),flush=True)
if __name__=='__main__':main()
