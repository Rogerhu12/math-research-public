"""Realize the corrected complete periodic seam on both sides of the saved 75th world, then reprice the registered disk."""
from pathlib import Path
from fractions import Fraction
import json,time
import r940_bound_every_increment_of_the_two_gamma20_material_shears_on_all_cartesian_knot_spans_by_linear_bernstein_rows as certificate
import numpy as np
from scipy.interpolate import CubicSpline
import r940_replace_the_frozen_gamma20_boundary_jet_by_exact_arclength_and_gauss_codazzi_compatible_circle_data as exact
import r940_project_exact_target_gram_frames_onto_clamped_cartesian_quintic_positions_of_the_actual_nonplanar_gamma20_disk as fit
import r940_join_the_exact_gamma20_product_waist_to_the_canonical_cap_through_one_complete_frozen_two_jet_negative_annulus as neck
OUT="actual-gamma20-complete-corrected-circle-and-seventy-fifth-cap"
WIDTH=exact.WIDTH
class Corrected:
    def __init__(self,raw,jet,shift=0):
        self.raw=raw;self.jet=jet;self.shift=shift
    def __getattr__(self,k):return getattr(self.raw,k)
    def field(self,s,u):
        s=np.asarray(s);u=np.asarray(u);return self.raw.field(s,u)+self.jet.call(s-self.shift,u)

class Clock:
    def __init__(self,C):
        self.C=C;prev=None
        for n in (16384,32768):
            k=np.arange(len(C))
            c=np.zeros((n//2+1,3),complex);c[:len(C)]=.5*n*C[:,0]*(1j*k[:,None])
            vel=np.linalg.norm(np.fft.irfft(c,n=n,axis=0),axis=1)
            radius=float(vel.mean());f=np.fft.rfft(vel/radius-1)
            p=np.zeros_like(f);p[1:]=f[1:]/(1j*np.arange(1,len(f)));p[-1]=0
            y=np.fft.irfft(p,n=n);y-=y[0];grid=2*np.pi*np.arange(n+1)/n
            q=CubicSpline(grid,np.r_[y,y[:1]],bc_type="periodic")
            if prev is not None:
                u=grid[:-1]+np.pi/(3*n)
                self.agreement=[float(abs(radius-prior_R)),float(max(abs(q(u)-prev(u)))),float(max(abs(q(u,1)-prev(u,1))))]
            prev=q;prior_R=radius
        self.q=q;self.radius=radius
    def read(self,a):
        a=np.mod(a,2*np.pi);return self.q(a),self.q(a,1)
def cutoff(s):
    # A true plateau gives the exact target on an open collar for the analytic continuation.
    t=np.clip((s-WIDTH/3)/(2*WIDTH/3),0,1);g=1-t**3*(10-15*t+6*t*t)
    d=-30*t*t*(1-t)**2/(2*WIDTH/3)
    return g,d
def restore():
    orig,sh,H,_,q0,q1,_,_,reg,_=fit.restore()
    [f]=list(Path("actual-stiefel").rglob(fit.OUT+".npz"))
    with np.load(f) as z:
        w=fit.ActualWorld(fit.latest.World(orig,z["curvature_repair68_centers"]),z["stiefel_clamped_cap_coefficients"])
        x=np.r_[z["world"],z["quintic_world"],z["latest_curvature_coefficients"],z["curvature_repair68_coefficients"],z["stiefel_amplitudes"]]
        if len(x)!=w.n:raise ArithmeticError("incomplete saved physical parent")
        return w,H,x,q0,q1,z["second_pair_disk_shears"],z["target"],reg
def actual_rim():
    [f]=list(Path("canonical").rglob("*.npz"))
    with np.load(f) as z:return z["hard"].copy()

def sleeve():
    [f]=list(Path("sleeve").rglob(neck.OUT+".npz"))
    with np.load(f) as z:
        cp=json.loads(str(z["curve_parameters"]));cfg=json.loads(str(z["radial_profile_parameters"]))
        curve=neck.waist.NewCircularSeatWaist(cp);h=float(Fraction(cp["central_half_height"]))
        return neck.Sleeve(z["ell"],z["jet"],z["initial_fourier"],z["canonical_edge_fourier"],curve,h),cfg
def gram_price(ev,x,q,h,clk,K,apply=True):
    before=ev.evaluate(x,q,h);P,Q,D,z,A,B,ap,bp,e,S,lams,v=ev.data
    if not apply:return before
    r=ev.r;ang=ev.u
    # The preceding material map fixes the complete boundary two-jet: its global
    # Cartesian source fields are clamped there, its regional fields vanish on a
    # collar, and the two previously applied shear pairs each have a cubic rim gate.
    # A postcomposition leaving radius unchanged and with strictly positive
    # angular derivative is therefore sufficient; no interpolation of disk maps.
    pre=Q
    norm=np.linalg.norm(pre,axis=1);theta=np.arctan2(pre[:,1],pre[:,0]);ur=pre/norm[:,None];ut=np.column_stack((-ur[:,1],ur[:,0]))
    dr=np.einsum("nij,nj->ni",D,ur);rdu=np.einsum("nij,nj->ni",D,ut)
    sq=ev.w.S*(1-norm);w,dw=cutoff(sq);shift,ds=clk.read(theta)
    J=np.stack((dr,(1+w*ds)[:,None]*rdu+(-ev.w.S*norm*dw*shift)[:,None]*dr),axis=-1)
    aa,bb,_,_=ev.target.read(np.minimum(norm*norm,1.),h,False)
    c=clk.radius*(1-float(exact.KG)*sq-float(K)*sq**2/2)
    aa=(1-w)*np.exp(aa)+w*ev.w.S**2;bb=(1-w)*np.exp(bb)+w*(c/norm)**2
    HH=(J*np.column_stack((aa,bb))[:,None,:])@J.swapaxes(-1,-2)
    W=np.linalg.inv(np.linalg.cholesky(HH));G=P@P.swapaxes(-1,-2)
    Y=W@G@W.swapaxes(-1,-2);L=np.log(np.linalg.eigvalsh((Y+Y.swapaxes(-1,-2))/2));m=np.argmax(abs(L))//2
    return dict(ordinary_min_log=float(L.min()),ordinary_max_log=float(L.max()),max_abs_log=float(abs(L).max()),
       rms=float(np.sqrt(np.mean(L*L))),sampled_chart_jacobian=float(np.linalg.det(J).min()),worst_r_u=[float(r[m]),float(ang[m])])
def reference(w,x,s,u):
    return np.concatenate([w.C.field(s[I],u[I])+np.einsum("njkc,c->njk",w.fields(s[I],u[I]),x)
                for I in np.array_split(np.arange(len(s)),max(1,(len(s)+419)//420))])
def two_geometry(w,x,sh,edge):
    # The physical convex-body diameter upper estimator sweeps both complete mirror copies.
    caps=np.unique(np.r_[np.linspace(.0001,w.S-.0001,163),w.C.s,WIDTH*np.linspace(0,1,37)])
    ns=239;th=np.arange(ns)*2*np.pi/ns
    def cloud(s,who,angles):
        S=np.repeat(s,len(angles));U=np.tile(angles,len(s));F=who(S,U)
        G,N,K,A=neck.prices(F.reshape(len(s),len(angles),6,3))
        score=1.01*abs(K);m=np.unravel_index(score.argmax(),score.shape)
        return F.reshape(len(s),len(angles),6,3),N,dict(max_focal=float(score[m]),where=[float(s[m[0]]),float(angles[m[1]])],
                centered_diameter=float(2*np.linalg.norm(F[:,0],axis=1).max()),min_parametric_area=float(A.min()))
    cf,cn,cap=cloud(caps[caps<w.S],lambda s,u:reference(w,x,s,u),th)
    rad=np.unique(np.r_[sh.s,(sh.s[:-1]+sh.s[1:])/2,sh.S-WIDTH*np.linspace(0,1,37)])
    hf,hn,shoulder=cloud(rad,sh.field,th)
    # The identical angular correction extends through the negative annulus and
    # dies before the true weak waist. Both sides use one radial metric at the seam.
    signed=rad-sh.S;cg,dw=cutoff(-signed);dw=-dw;shift,dshift=edge.clock.read(th)
    cold=neck.radial_C(rad,sh.metric_cfg,sh.curve)
    cnew=edge.clock.radius*(1-float(exact.KG)*signed-float(edge.K)*signed**2/2)
    radius2=(1-cg)*cold**2+cg*cnew**2
    dtheta=np.stack((dw[:,None]*shift[None,:],1+cg[:,None]*dshift[None,:]),axis=-1)
    comp=radius2[:,None,None,None]*dtheta[:,:,:,None]*dtheta[:,:,None,:];comp[:,:,0,0]+=1.
    phys=hf[:,:,[1,2]];G=phys@phys.swapaxes(-1,-2);LL=np.linalg.inv(np.linalg.cholesky(comp));M=LL@G@LL.swapaxes(-1,-2)
    eig=np.linalg.eigvalsh((M+M.swapaxes(-1,-2))/2)
    shoulder["complete_angular_registered_negative_gram_finite_relative"]=float(abs(eig-1).max())
    shoulder["registered_negative_log_spectrum"]=[float(np.log(eig).min()),float(np.log(eig).max())]
    # Include the pole and the central product exactly once in the material cloud.
    q=np.arange(104)*2*np.pi/104;ua=np.tile(q,17);za=np.repeat(np.linspace(0,sh.height,17,endpoint=False),len(q))
    g,t,_=sh.curve(sh.curve.R*ua);g[:,1]+=za;t/=np.linalg.norm(t,axis=1)[:,None];up=np.zeros_like(t);up[:,1]=1
    centerN=np.cross(t,up)
    cp=cf[::4,::4,0].reshape(-1,3);cN=cn[::4,::4].reshape(-1,3)
    hp=hf[::3,::4,0].reshape(-1,3);hN=hn[::3,::4].reshape(-1,3)
    # Use a coarser complete cloud for contact search and keep joint samples disjoint.
    # The last shoulder row (common rim) belongs to cap only.
    hi=np.arange(0,len(hf)-1,3);hp=hf[hi,::4,0].reshape(-1,3);hN=hn[hi,::4].reshape(-1,3)
    cx=np.concatenate((g, hp,cp));nn=np.concatenate((centerN,hN,cN));m=np.array([1.,-1.,1.])
    # Exclude the waist equator once when reflecting it. The original normals use T x meridional.
    ii=np.flatnonzero(abs(cx[:,1])>1.e-10);xyz=np.r_[cx,cx[ii]*m];norm=np.r_[nn,nn[ii]*m]
    return dict(cap=cap,negative=shoulder,total_world_sites=len(xyz),four_sampled_ball_ratios=neck.sampled_balls(xyz,norm,xyz,norm,True)["ratios"],
         sampled_centered_diameter=float(max(cap["centered_diameter"],shoulder["centered_diameter"],2*np.linalg.norm(g,axis=1).max(),2*np.linalg.norm(reference(w,x,np.array([w.S]),np.array([0.]))[0,0]))))

def exact_circle_clock(C):
    from flint import fmpz_poly,arb
    n=len(C)-1;X=[]
    for j in range(3):
        # These are Laurent coefficients of the actual angle derivative, at k=-n..n.
        a=[(Fraction(0),Fraction(0)) for _ in range(2*n+1)]
        for k in range(1,n+1):
            z=C[k,0,j];rr=-k*Fraction(float(z.imag))/2;ii=k*Fraction(float(z.real))/2
            a[n+k]=(rr,ii);a[n-k]=(rr,-ii)
        X.append(a)
    den=max(v.denominator for row in X for pair in row for v in pair)
    R=fmpz_poly([]);I=fmpz_poly([])
    for a in X:
        p=fmpz_poly([int(v*den) for v,w in a]);q=fmpz_poly([int(w*den) for v,w in a])
        R+=p*p-q*q;I+=2*p*q
    A=int(R[2*n])
    if A<=0 or I[2*n]!=0:raise ArithmeticError("nonpositive exact angular mean")
    l1=0;var=0
    for k in range(1,2*n+1):
        a=int(R[2*n+k]);b=int(I[2*n+k]);assert a==int(R[2*n-k]) and b==-int(I[2*n-k])
        l1+=2*(abs(a)+abs(b));var+=2*(a*a+b*b)
    t=Fraction(l1,A);v=Fraction(var,A*A)
    if t>=1:raise ArithmeticError("the exact speed binomial series failed its convergence test")
    r=exact.rat(Fraction(A,den**2)).sqrt();tail=t**3/(1-t)
    radius=r*(1-exact.rat(v)/8+arb(0,exact.dm(exact.rat(tail))))
    d=(exact.rat((1+t)/(1-t))).sqrt()-1
    return dict(speed_squared_relative_nonconstant_l1_upper=exact.dm(exact.rat(t)),
       radius_C0_directed=[exact.rm(radius),exact.dm(radius)],
       max_abs_clock_derivative_minus_one=exact.dm(d),max_abs_clock_identity_shift=exact.dm(arb.pi()*d),
       relative_radius_binomial_tail_upper=exact.dm(exact.rat(tail)))


def target_curvature(H,h,S,clk,K0):
    s=np.unique(np.r_[np.linspace(0,S-.00001,1701),np.linspace(0,WIDTH,1701)])
    r=1-s/S;z=r*r;aa,bb,ap,bp=H.read(z,h,False);Kold=H.read(z,h)[0]
    A=np.exp(aa/2)/S;B=r*np.exp(bb/2);As=-A*r*ap/S;Bs=-np.exp(bb/2)*(1+z*bp)/S
    Bss=Bs*As/A-Kold*A*A*B;C=clk.radius*(1-float(exact.KG)*s-float(K0)*s*s/2)
    Cs=clk.radius*(-float(exact.KG)-float(K0)*s);Css=-clk.radius*float(K0)
    w,ws=cutoff(s);t=np.clip((s-WIDTH/3)/(2*WIDTH/3),0,1)
    wss=-60*t*(1-t)*(1-2*t)/(2*WIDTH/3)**2
    L=(1-w)*A*A+w;Ls=(1-w)*2*A*As+ws*(1-A*A)
    D=(1-w)*B*B+w*C*C;Ds=(1-w)*2*B*Bs+w*2*C*Cs+ws*(C*C-B*B)
    Dss=(1-w)*2*(Bs*Bs+B*Bss)+w*2*(Cs*Cs+C*Css)+4*ws*(C*Cs-B*Bs)+wss*(C*C-B*B)
    # K= -(C''-(A'/A)C')/(A^2 C), using C=sqrt(D), A=sqrt(L).
    k=-(Dss/(2*D)-Ds**2/(4*D**2)-Ls*Ds/(4*L*D))/L
    k=np.where(s>WIDTH,Kold,k)
    return dict(sampled_min_K=float(min(k)),sampled_max_K=float(max(k)),maximum_change=float(max(abs(k-Kold))),
                exact_at_join=str(K0))


def directed_rim_defects(C,K):
    # Exact Fourier algebra before absolute values retains the cancellations of the
    # old metric and curvature, which are lost by enclosing three world components independently.
    from flint import fmpz_poly
    n=len(C)-1
    raw=[]
    for ds,du in ((1,0),(0,1),(0,2),(1,1),(2,0)):
        vv=[]
        for j in range(3):
            a=[(Fraction(0),Fraction(0)) for _ in range(2*n+1)]
            for k in range(n+1):
                z=C[k,ds,j];x=Fraction(float(z.real));y=Fraction(float(z.imag))
                for _ in range(du):x,y=-k*y,k*x
                if k:
                    a[n+k]=(x/2,y/2);a[n-k]=(x/2,-y/2)
                else:a[n]=(x,Fraction(0))
            vv.append(a)
        raw.append(vv)
    den=max(v.denominator for group in raw for row in group for pair in row for v in pair)
    r=[[(fmpz_poly([int(x*den) for x,y in row]),fmpz_poly([int(y*den) for x,y in row])) for row in group] for group in raw]
    def add(p,q):return p[0]+q[0],p[1]+q[1]
    def neg(p):return -p[0],-p[1]
    def sub(p,q):return add(p,neg(q))
    def mul(p,q):return p[0]*q[0]-p[1]*q[1],p[0]*q[1]+p[1]*q[0]
    def sc(p,t):return p[0]*t,p[1]*t
    def dot(p,q):return add(add(mul(p[0],q[0]),mul(p[1],q[1])),mul(p[2],q[2]))
    def cross(p,q):return [sub(mul(p[(i+1)%3],q[(i+2)%3]),mul(p[(i+2)%3],q[(i+1)%3])) for i in range(3)]
    # Each input coefficient product of degree d has Laurent midpoint d*n, and denominator den^d.
    def moments(p,d,scale=1,constant=Fraction(0),order=3):
        off=d*n;size=den**d*scale
        if int(p[1][off])!=0:raise ArithmeticError("real value required")
        a=[int(p[0][off])*constant.denominator-constant.numerator*size]
        sums=[abs(a[0])]+[0]*order
        for k in range(1,off+1):
            x=int(p[0][off+k]);y=int(p[1][off+k])
            if x!=int(p[0][off-k]) or y!=-int(p[1][off-k]):raise ArithmeticError("non-Hermitian Fourier algebra")
            v=2*(abs(x)+abs(y))*constant.denominator
            for m in range(order+1):sums[m]+=v*k**m
        return [Fraction(x,size*constant.denominator) for x in sums]
    es,eu,euu,esu,ess=r;E=dot(es,es);G=dot(eu,eu);F=dot(es,eu)
    delta=sub(mul(E,G),mul(F,F));norm=cross(es,eu)
    ll=dot(ess,norm);mm=dot(esu,norm);nn=dot(euu,norm)
    d2=mul(delta,delta);num=sub(mul(ll,nn),mul(mm,mm));mon=fmpz_poly([0]*(2*n)+[den**2])
    defect=sub(sc((num[0]*mon,num[1]*mon),K.denominator),sc(d2,K.numerator))
    dc=Fraction(int(G[0][2*n]),den**2);ans={
       "E_minus_1":moments(E,2,constant=Fraction(1)),"F":moments(F,2),"G_minus_mean":moments(G,2,constant=dc),
       "Fu_u_dot_Fs_minus_kg_meanG":moments(dot(euu,es),2,constant=exact.KG*dc),
       "Fss_dot_Fs":moments(dot(ess,es),2),"Fss_dot_Fu":moments(dot(ess,eu),2),
       "registered_Gauss_numerator_minus_K_det_squared":moments(defect,8,K.denominator)}
    dlo=(1-ans["E_minus_1"][0])*(dc-ans["G_minus_mean"][0])-ans["F"][0]**2
    if dlo<=0:raise ArithmeticError("original induced metric determinant bound")
    return dict(mean_speed_squared_rational=str(dc),absolute_angular_derivative_majorants={k:[exact.dm(exact.rat(c)) for c in v] for k,v in ans.items()},
       true_minimum_rim_gram_determinant=exact.rm(exact.rat(dlo)),whole_old_gauss_deviation_from_new_constant=exact.dm(exact.rat(ans["registered_Gauss_numerator_minus_K_det_squared"][0]/dlo**2)))


def uniform_two_sided_position_transfer(C,K,proof,inv):
    # Every input is a directed binary endpoint or an exact dyadic coefficient.
    # Use positive rational majorants and an integer-square-root enclosure.
    from math import isqrt
    scale=1<<192
    def root(x,upper):
        if x<0:raise ArithmeticError("negative square-root radicand")
        n=isqrt((x.numerator*scale**2)//x.denominator)
        return Fraction(n+int(upper and n*n*x.denominator < x.numerator*scale**2),scale)
    def output(x):return exact.dm(exact.rat(x))
    V={k:list(map(Fraction,v)) for k,v in inv["absolute_angular_derivative_majorants"].items()}
    mean=Fraction(inv["mean_speed_squared_rational"]);kg=Fraction(exact.KG)
    # A=gamma_uu dot Fs. The stored derivative majorants include all angles.
    de,dep=V["E_minus_1"][:2];df,dfp=V["F"][:2]
    dg,dgp,dgpp=V["G_minus_mean"][:3];a,ap=V["Fu_u_dot_Fs_minus_kg_meanG"][:2]
    glo=mean-dg;ghi=mean+dg
    if glo<=0:raise ArithmeticError("positive speed-squared lower bound required")
    dev=de+df**2/glo
    if dev>=1:raise ArithmeticError(f"nonpositive orthogonalization lower bound: de={float(de)}, f={float(df)}, G={float(glo)}")
    d=root(1-dev,False);dhi=root(1+de,True);rg=root(glo,False)
    hd=dev/(1+d);dp=(dep+2*df*dfp/glo+df**2*dgp/glo**2)/(2*d)
    delta=(a+df*dgp/(2*glo)+abs(kg)*(dg+ghi*hd))/(glo*d)
    kg0=abs(kg)+delta
    kgp=(ap+dfp*dgp/(2*glo)+df*dgpp/(2*glo)+df*dgp**2/(2*glo**2))/(glo*d)+kg0*(dgp/glo+dp/d)
    ka=Fraction(proof["curvature_lower"]);kh=Fraction(proof["curvature_upper"]);kn=Fraction(proof["new_absolute_normal_curvature_lower"])
    cb2=max(ka**2-kg0**2,kn**2-delta*(2*abs(kg)+delta))
    if cb2<=0:
        return dict(complete_closed_position_change_upper=None,reason="old normal curvature unresolved",full_old_geodesic_curvature_deviation=output(delta))
    cb=root(cb2,False);dc=delta*(2*abs(kg)+delta)/(kn+cb)
    rot=root(delta**2+dc**2,True)/ka
    def zbound(ds,du):
        return sum((k**du*(abs(Fraction(float(z.real)))+abs(Fraction(float(z.imag))))
                    for k,v in enumerate(C[:,ds]) for z in v),Fraction(0))
    es=root(1+de,True);dss0=zbound(0,2);dsu=zbound(1,1)
    ds=hd*es/d+df/(rg*d)+rot
    normp=(dsu*root(ghi,True)+es*dss0)/(rg*d)
    cpu=(zbound(0,3)+dss0*normp)/glo+dss0*dgp/glo**2
    db=(kgp+cpu*rot)/(kn*rg)
    bm=(dsu+(df/glo)*dss0)/(d*rg)
    kdiff=Fraction(inv["whole_old_gauss_deviation_from_new_constant"])
    am=(abs(K)+kdiff+bm**2)/cb
    da=(kdiff+2*bm*db+db**2+am*dc)/kn
    n0=am*dev+2*dhi*bm*df/rg+kh*df**2/glo
    t1=V["Fss_dot_Fu"][0]/rg
    t2=(V["Fss_dot_Fs"][0]+df/glo*V["Fss_dot_Fu"][0])/d
    dss=da+(am+da)*rot+n0+t1+t2
    width=Fraction(float(WIDTH));pos=width*ds+width**2*dss/2
    return dict(full_old_geodesic_curvature_deviation=output(delta),
        full_old_kg_angle_derivative_upper=output(kgp),old_frame_normal_curvature_lower=exact.rm(exact.rat(cb)),
        shape_entry_change_abc_upper=[output(v) for v in (da,db,dc)],
        complete_rim_tangent_change_upper=output(ds),complete_rim_second_meridional_jet_change_upper=output(dss),
        complete_closed_position_change_upper=output(pos),full_centered_diameter_increase_upper=output(2*pos))

def main():
    start=time.perf_counter();w,H,x,q0,q1,q,h,reg=restore();old=w.C;sh,cfg=sleeve()
    [f]=list(Path("directed-circle").rglob("actual-complete-intrinsically-rotational-corrected-rim.json"))
    rp=json.loads(f.read_text());K=Fraction(rp["gauss_rational"]);C=actual_rim();jet=exact.Edge(C,K);clock=Clock(C)
    if rp["directed"]["new_absolute_normal_curvature_lower"]<=0:raise ArithmeticError("unresolved analytic continuation branch")
    shnew=Corrected(sh,jet,sh.S);shnew.metric_cfg=cfg;jet.clock=clock;w.C=Corrected(old,jet)
    shear=fit.prior.parent.Shears();bound=certificate.Coefficients(shear)
    cs=dict(directed_minimum_axis_derivatives=bound.directed(q),numerical_span=bound.numerical(q),old_absolute_control_lower=shear.positive(q),
            span_coefficient_count=[len(v) for v in bound.rows])
    rv=np.random.default_rng(81385);pts=rv.uniform(-1.,1.,(20000,2));pts=pts[(pts**2).sum(1)<1.]
    independent=[float((1+shear.basis(pts,axis,False)[axis+1]@qq).min()) for axis,qq in enumerate(np.split(q,2))]
    if min(np.asarray(independent)-np.asarray(cs["directed_minimum_axis_derivatives"]))<-2.e-12:raise ArithmeticError("invalid derivative coefficient enclosure")
    cs["independent_sampled_derivative_minimum"]=independent
    ev=fit.current.Evaluator(w,H,reg,q0,q1,shear,149,248,False);gram=gram_price(ev,x,q,h,clock,K);del ev
    # Compare left and right jets of the actual revised seam at the same material points.
    u=np.arange(1024)*2*np.pi/1024
    cr=reference(w,x,u*0,u);nr=shnew.field(sh.S+u*0,u);E=cr[:,1];B=cr[:,2];D=cr[:,5]
    N=np.cross(E,B);N/=np.linalg.norm(N,axis=1)[:,None]
    vv=np.linalg.norm(B,axis=1);T=B/vv[:,None];ee=E-(E*T).sum(1)[:,None]*T;ee/=np.linalg.norm(ee,axis=1)[:,None]
    met=np.stack((E,B),axis=1);gg=met@met.swapaxes(-1,-2);co=np.einsum("nij,nj->ni",cr[:,[3,4,5]],N)
    G=(co[:,0]*co[:,2]-co[:,1]**2)/np.linalg.det(gg)
    arr=two_geometry(w,x,shnew,jet)
    j=jet.call(np.linspace(0,WIDTH,91),np.linspace(0,2*np.pi,91))
    out=dict(chart_definition="additional positive radius-preserving angular postcomposition of the actual clamped disk diffeomorphism",parent=48355993188,source_stiefel_artifact=16309578696,source_corrected_rim=rp,clock_quadrature=clock.agreement,
       radial_target_curvature=target_curvature(H,h,w.S,clock,K),cutoff_width=WIDTH,shear_derivative_proof=cs,actual_gram_149_248=gram,geometry=arr,meridional_k_samples=[float(min(G)),float(max(G))],
       common_jet_error=np.max(abs(cr-nr),axis=(0,2)).tolist(),unit_speed_defect=float(abs(gg[:,0,0]-1).max()),
       perpendicular_defect=float(abs(gg[:,1,0]).max()),kg_error=float(abs((D*ee).sum(1)/vv**2-float(exact.KG)).max()),
       sampled_max_true_world_jet_increment=np.max(abs(j),axis=(0,2)).tolist(),seconds=time.perf_counter()-start)
    def save(stage):
        out["last_completed_stage"]=stage
        Path(OUT+".json").write_text(json.dumps(out,separators=(",",":"),allow_nan=False))
        print("COMPLETED",stage,flush=True)
    save("complete actual amended world, chart and comparison prices")
    out["exact_whole_arclength_clock"]=exact_circle_clock(C);save("whole clock")
    inv=directed_rim_defects(C,K)
    out["whole_original_to_new_circle_invariant_bounds"]=inv;save("exact scalar invariants")
    out["whole_two_sided_position_transfer"]=uniform_two_sided_position_transfer(C,K,rp["directed"],inv)
    save("whole bicollar position transfer")
    print("ACTUAL CORRECTED FULL CAP AND BOTH NEGATIVE SHOULDER SIDES",json.dumps(out,separators=(",",":")),flush=True)
if __name__=="__main__":main()
