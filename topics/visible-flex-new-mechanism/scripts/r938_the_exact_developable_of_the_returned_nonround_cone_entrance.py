"""The exact developable of one registered space curve on the real material cone."""
from math import factorial
from fractions import Fraction as Q
import numpy as np
from flint import acb,arb,ctx
import r938_enclose_the_continuous_curvature_budget_of_one_frozen_Codazzi_potential as bd


def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(a,s):return tuple(x*s for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def sqrt(a):return a.sqrt() if isinstance(a,arb) else np.sqrt(a)
def positive(x):return bool(x>0) if isinstance(x,arb) else bool(np.all(x>0))
def horizontal(a,b):return a[0]*b[1]-a[1]*b[0]


def square(x):
    # A repeated interval multiplication need not preserve nonnegativity.
    if not isinstance(x,arb):return x*x
    a=abs(x)
    lo=a.lower().max(arb(0));hi=a.upper()
    return bd.joined((lo*lo).lower(),(hi*hi).upper()).nonnegative_part()


def squared_norm(x):
    return sum((square(a) for a in x),0)


def unit_sine(x):
    # t/sqrt(1+t²) is strictly increasing. Its endpoints also give a
    # useful range if the original interval contains both tangent signs.
    if not isinstance(x,arb):return x/np.sqrt(1+x*x)
    def endpoint(t):return t/sqrt(1+square(t))
    return bd.joined(endpoint(x.lower()),endpoint(x.upper()))


def require_finite(fields):
    for name,val in fields.items():
        for z in val if isinstance(val,tuple) else (val,):
            if isinstance(z,arb) and not z.is_finite():
                raise ArithmeticError("Nonfinite directed field: "+name)
    return fields


def darbou(x,v):
    P,P1,P2,P3=x
    length2=squared_norm(P)
    if not positive(length2):raise ArithmeticError("Unit tangent denominator unresolved")
    length=sqrt(length2);e=mul(P,1/length)
    r1=dot(e,P1);e1=mul(sub(P1,mul(e,r1)),1/length)
    r2=(squared_norm(P1)+dot(P,P2)-square(r1))/length
    e2=mul(sub(sub(P2,mul(e1,2*r1)),mul(e,r2)),1/length)
    r3=(3*dot(P1,P2)+dot(P,P3)-3*r1*r2)/length
    e3=mul(sub(sub(sub(P3,mul(e2,3*r1)),mul(e1,3*r2)),mul(e,r3)),1/length)
    a2=squared_norm(e1)
    if not positive(a2-square(v)):raise ArithmeticError("True spatial curvature does not resolve the tangent plane")
    a=sqrt(a2);L=sqrt(a2-square(v));a1=dot(e1,e2)/a
    a2der=(squared_norm(e2)+dot(e1,e3)-square(a1))/a;L1=a*a1/L
    g=mul(e1,1/a);b=cross(e,g);T=add(mul(g,-v/a),mul(b,L/a));N=cross(T,e)
    tor=dot(cross(e,e1),e2)/a2
    tor1=dot(cross(e,e1),e3)/a2-2*a1*tor/a
    fm=v*a1/(a*L)-tor
    fm1=v/(a*L)*(a2der-a1*(a1/a+L1/L))-tor1
    den=square(L)+square(fm)
    if not positive(den):raise ArithmeticError("Nonpositive Darboux square denominator")
    ratio=-fm/L
    c=1/sqrt(1+square(ratio));s=unit_sine(ratio)
    theta1=(-fm1*L+fm*L1)/den;d=add(mul(T,c),mul(e,s))
    return require_finite(dict(e=e,T=T,N=N,d=d,L=L,c=c,s=s,w=v+theta1,a=a,norm=length))


def freeze(seed):
    n=len(seed["u"])
    if n%4 or tuple(seed["angular_X_six_jets"].shape)!=(6,n,3):
        raise ValueError("Genuine full entrance-circle six jets required")
    # coefficients are the dyadic amplitudes in sum c_k cos(ku)+s_k sin(ku).
    # Project every Cartesian component into its exact material symmetry.
    raw=seed["angular_X_six_jets"][2]/seed["p"][0]
    z=np.fft.rfft(raw,axis=0)*(2/n);z[0]*=.5;z[-1]*=.5
    modes=np.arange(len(z));cs=np.zeros((len(z),3));sn=np.zeros_like(cs)
    odd=modes%2!=0
    sn[odd,0]=-z[odd,0].imag;cs[odd,1]=z[odd,1].real;sn[~odd,2]=-z[~odd,2].imag
    sn[0]=0;sn[-1]=0
    return dict(cosine=cs,sine=sn,mean_z=np.mean(seed["angular_X_six_jets"][0,:,2]),
                native_angles=n,uniform_material=seed["p"],B=seed["t"])


def sampled(definition,count):
    C=definition["cosine"];S=definition["sine"];m=np.arange(len(C))[:,None]
    if count<=2*(len(C)-1):raise ValueError("Angular reading must oversample original frequencies")
    def derivative(j):
        spec=np.zeros((count//2+1,3),complex)
        spec[:len(C)]=(C-1j*S)*(1j*m)**j*count/2;spec[0]*=2
        return tuple(np.fft.irfft(spec,n=count,axis=0).T)
    p0,v,_=definition["uniform_material"]
    f=darbou([derivative(j) for j in range(4)],v);e=np.stack(f["e"],axis=1)
    E=np.fft.rfft(e,axis=0);E[0]=0;E[-1]=0;E[1:]/=1j*np.arange(1,len(E))[:,None]
    X=p0*np.fft.irfft(E,n=count,axis=0);X[:,2]+=definition["mean_z"]
    return f,X


def numerical(f,X,p0,v,s):
    u=np.arange(len(X))*(2*np.pi/len(X));p=p0+v*s
    c=f["c"];ss=f["s"];rho0=p0*c
    h=p0*ss;rho=np.sqrt((p-h)*(p+h));dr=(s*v)*(p+p0)/(rho+rho0);lam=dr/v
    j=p0*c+lam*f["w"];y=u+np.arctan2(h*dr,h*h+rho*rho0)/v
    if np.min(j)<=0:return None,dict(s=float(s),min_j=float(j.min()),regular=False)
    co=(p0+v*lam*c)/p;si=v*lam*ss/p
    T=add(mul(f["T"],co),mul(f["e"],si));e=sub(mul(f["e"],co),mul(f["T"],si))
    k=f["L"]/(c*j);ct=co*c+si*ss;st=si*c-co*ss
    ell=k*ct**2;m=k*ct*st;n=k*st**2
    jets=np.stack((X+lam[:,None]*np.stack(f["d"],axis=1),np.stack(T,axis=1),
                   np.stack(mul(e,p),axis=1),np.stack(mul(f["N"],n),axis=1),
                   np.stack(add(mul(e,v),mul(f["N"],p*m)),axis=1),
                   np.stack(add(mul(T,-p*v),mul(f["N"],p*p*ell)),axis=1)))
    return dict(x=u,y=y,jets=jets,N=np.stack(f["N"],axis=1),shape=np.stack((ell,m,n),axis=1)),dict(
        s=float(s),regular=True,min_j=float(j.min()),min_material_derivative=float(np.min(j/rho)),
        true_maximum_principal_sample=float(np.max(k)),worst_label=int(np.argmax(k)))


def physical_constants(controls,parts):
    # Exact original angle law plus the exact 1/128 radial integration of
    # the polynomial shutdown. Numerical seed values never certify p0 or v.
    old=bd.ExactMeridian(*controls);A=old.joins[3];d=Q(1,128);pA=arb(1)
    for lo,hi in zip(old.joins[:3],old.joins[1:4],strict=True):
        h=(hi-lo)/parts
        for j in range(parts):
            v,_=old.vdd(lo+j*h,lo+(j+1)*h);pA+=bd.aq(h)*v
    angle=bd.aq(old.peak*old.sums[3]/old.unit);base=arb(21)/100
    vA=base*angle.sin();acc=base*angle.cos()*bd.aq(old.peak/(old.unit*old.T))
    polynomial=bd.poly_mul([1,0,0,-10,15,-6],[1,0,0,-10,15,-6])
    I=sum((Q(x,i+1) for i,x in enumerate(polynomial)),Q(0))
    II=sum((Q(x,(i+1)*(i+2)) for i,x in enumerate(polynomial)),Q(0))
    return pA+bd.aq(d)*vA+bd.aq(d*d*II)*acc,vA+bd.aq(d*I)*acc


def cover_terms(definition,count,order):
    C=definition["cosine"];S=definition["sine"];K=len(C)-1;N=4*count
    if N<=2*K:raise ValueError("Interval DFT grid must oversample the actual finite curve")
    alljets=[];l1=[]
    for a in range(3):
        # mode +k is (C_k-i S_k)/2. Conjugate supplies the -k coefficient.
        freq=[acb(arb(float(c)), -arb(float(s)))/2 for c,s in zip(C[:,a],S[:,a],strict=True)]
        freq[0]*=2
        rows=[];top=[]
        for j in range(4+order):
            if j<3+order:
                spec=[acb(0) for _ in range(N)];spec[0]=N*freq[0]
                for k in range(1,K+1):
                    z=N*freq[k];spec[k]=z;spec[-k]=z.conjugate()
                vals=acb.dft(spec,inverse=True)
                rows.append([v.real for v in vals[:count+1]])
            top.append((abs(freq[0])+2*sum((abs(z) for z in freq[1:]),arb(0))).upper())
            for k in range(K+1):freq[k]*=acb(0,k)
        alljets.append(rows);l1.append(top)
    return alljets,l1


def first_legacy_nonfinite(x,v,p0):
    """Classify the former natural-interval expression on these same boxes at s=0."""
    P,P1,P2,P3=x
    length=sqrt(dot(P,P))
    if not length.is_finite() or not length>0:return "tangent_norm"
    e=mul(P,1/length);r1=dot(e,P1);e1=mul(sub(P1,mul(e,r1)),1/length)
    r2=(dot(P1,P1)+dot(P,P2)-r1*r1)/length
    e2=mul(sub(sub(P2,mul(e1,2*r1)),mul(e,r2)),1/length)
    a2=dot(e1,e1);a=sqrt(a2);L=sqrt(a2-v*v)
    if not a.is_finite() or not L.is_finite() or not L>0:return "angular_shape"
    a1=dot(e1,e2)/a;tor=dot(cross(e,e1),e2)/(a*a)
    fm=v*a1/(a*L)-tor;den=L*L+fm*fm;root=sqrt(den)
    if not root.is_finite() or not root>0:return "signed_square_in_Darboux_denominator"
    c=L/root;s=-fm/root;h=p0*s;rho=sqrt((p0-h)*(p0+h))
    if not rho.is_finite():return "difference_of_radial_squares"
    if not (rho+p0*c)>0:return "initial_ruling_length_denominator"
    return None

def encode_lower(v):
    # encode a rational lower as the negative of a rational upper for -v.
    ans=bd.encoded_upper(-v)
    if "numerator" not in ans:return dict(finite=False,display_lower=None)
    return dict(numerator=str(-int(ans["numerator"])),power_of_ten=ans["power_of_ten"],
                display_lower=-ans["display_upper"])


def certify(definition,controls,counts,widths,bits=140,order=4):
    oldprec=ctx.prec;ctx.prec=bits
    try:
        q=counts;p0,v=physical_constants(controls,max(256,q//2))
        if not (p0>0 and v>0):raise ArithmeticError("Unresolved true material at cone entrance")
        rows,l1=cover_terms(definition,q,order)
        rad=arb.pi()/(4*q);dx=2*rad;z=bd.joined(-rad,rad)
        g=[];pt=[];bad=[];legacy={}
        for i in range(q+1):
            boxes=[];points=[]
            for j in range(4):
                comp=[];cent=[]
                for a in range(3):
                    ctr=rows[a][j][i];cent.append(ctr)
                    last=l1[a][j+order]*rad**order/factorial(order)
                    value=arb(0)
                    for k in range(order-1,-1,-1):
                        value=rows[a][j+k][i]/factorial(k)+z*value
                    comp.append(value+bd.joined(-last,last))
                boxes.append(tuple(comp));points.append(tuple(cent))
            why=first_legacy_nonfinite(boxes,v,p0)
            if why:
                stats=legacy.setdefault(why,dict(count=0,first_sector=i));stats["count"]+=1
            try:g.append(darbou(boxes,v));pt.append(darbou(points,v))
            except (ValueError,ArithmeticError) as exc:
                bad.append(dict(index=i,error=str(exc)));g.append(None);pt.append(None)
        if bad:return dict(all_cells_regular=False,old_nonfinite_at_entrance=legacy,unresolved_count=len(bad),first_data=bad[:8],quarter_count=q,bits=bits)
        # Physical x-extent follows from the exact half-turn and mirror
        # primitive. End cells on the quarter have half the interior length.
        lengths=[(rad if j==0 or j==q else dx) for j in range(q+1)]
        exint=sum((h*f["e"][0] for h,f in zip(lengths,g)),arb(0))
        A=-p0*exint;Dlow=(2*abs(A)).lower();X0=A;Y0=arb(0);xy=[]
        for h,f in zip(lengths,g,strict=True):
            incx=h*p0*f["e"][0];incy=h*p0*f["e"][1]
            xy.append((X0+bd.joined(arb(0),incx),Y0+bd.joined(arb(0),incy)))
            X0+=incx;Y0+=incy
        out=[]
        for dyadic in widths:
            ds=bd.aq(Q(*dyadic));p=p0+v*ds;lo_j=None;lo_rad=None;lo_star=None;lo_height=None;lo_degree=None
            focal=[];thin=[]
            for i,(f,fc,(X,Y)) in enumerate(zip(g,pt,xy,strict=True)):
                def at_end(f):
                    rho0=p0*f["c"]
                    if not positive(rho0):raise ArithmeticError("Nonpositive entrance radial projection at sector "+str(i))
                    # p(s)² - h² = (p0 cos(theta))² + vs(2p0+vs),
                    # so the denominator remains positive on every true sector.
                    progress=v*ds
                    rho=sqrt(square(rho0)+progress*(2*p0+progress))
                    if not positive(rho+rho0):raise ArithmeticError("Unresolved ruling length at sector "+str(i))
                    lam=ds*(2*p0+progress)/(rho+rho0);endj=rho0+lam*f["w"]
                    require_finite({"lambda":lam,"j":endj})
                    return lam,endj
                lam,j=at_end(f);_,jc=at_end(fc)
                # Entire time strip by affine j(lambda), including t=0.
                jt=bd.joined(p0*f["c"],j);rad_t=f["c"]*jt/f["L"]
                lj=jt.lower();lr=rad_t.lower()
                lo_j=lj if lo_j is None else lo_j.min(lj)
                lo_rad=lr if lo_rad is None else lo_rad.min(lr)
                if jc<0:focal.append(i)
                rc=fc["c"]*jc/fc["L"]
                if jc>0 and rc<Dlow/10:thin.append(i)
                lam_all=bd.joined(arb(0),lam)
                Z=(X+lam_all*f["d"][0],Y+lam_all*f["d"][1],arb(0))
                # p e_new=(p0+v lambda cos(theta))e-v lambda sin(theta)T.
                pe=sub(mul(f["e"],p0+v*lam_all*f["c"]),mul(f["T"],v*lam_all*f["s"]))
                star=horizontal(Z,pe).lower()
                height=(-Z[0]*f["N"][0]-Z[1]*f["N"][1]).lower()
                angle=bd.joined((2*i-1)*rad,(2*i+1)*rad)
                degree=(Z[0]*angle.cos()+Z[1]*angle.sin()).lower()
                try:require_finite(dict(j=lj,radius=lr,star=star,height=height,degree=degree))
                except ArithmeticError as error:raise ArithmeticError(f"width {dyadic}, sector {i}: {error}") from error
                lo_star=star if lo_star is None else lo_star.min(star)
                lo_height=height if lo_height is None else lo_height.min(height)
                lo_degree=degree if lo_degree is None else lo_degree.min(degree)
            immersion=bool(lo_j>0);embedded=bool(immersion and lo_star>0 and lo_height>0 and lo_degree>0)
            out.append(dict(width=dyadic,all_time_all_angle_immersed=immersion,whole_strip_embedded=embedded,
                relative_Gram_exact_identity_on_regular_strip=immersion,
                all_interval_j_lower=encode_lower(lo_j),all_principal_radius_lower=encode_lower(lo_rad),
                star_lower=encode_lower(lo_star),radial_normal_lower=encode_lower(lo_height),
                azimuth_degree_lower=encode_lower(lo_degree),first_proved_focal_tag=(focal[0] if focal else None),
                first_proved_too_thin_tag=(thin[0] if thin else None),sample_tag_denominator=4*q,
                global_normal_tube_certified=False))
        return dict(all_cells_regular=True,old_nonfinite_at_entrance=legacy,bits=bits,quarter_count=q,taylor_order=order,
            p0=str(p0),v=str(v),entrance_chord_lower=encode_lower(Dlow),
            tangent_norm_lower=encode_lower(min(f["norm"].lower() for f in g)),cut_angular_curvature_lower=encode_lower(min(
                f["a"].lower() for f in g)),analytic_inner_width_exists=True,inner_width_quantified=False,widths=out)
    finally:ctx.prec=oldprec
