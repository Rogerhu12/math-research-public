"""Reuse the complete directed Cauchy boxes. Contract in the moving frame before interval products."""
from r940_enclose_all_424_terminal_contacts_and_both_signed_donor_budget_families import *
import sys

def basis_bound(T,T1,V,V1,C,C1,j,j1,h,h1,d):
    # Axis i: Y'. Axis q: N'. N'_q = j_q/h_q (T_q + C_q V_q).
    # Y'_i = j_i(1-r/h_i)(T_i - f_i V_i), |f_i| <= .2065.
    h=np.maximum(h,.3106+np.maximum(0,np.maximum(C,-C1))/.7-E)
    assert np.all(h<=h1)
    rk,rk1=lower(.295/h1),upper(.295/h)
    f,f1=times(C,C1,lower(.295/(h1-.295)),upper(.295/(h-.295)))
    f,f1=np.maximum(f,-.20651),np.minimum(f1,.20651)
    assert np.all(f<=f1)
    def gram(L,H,M,U):
        # also use unit-vector distances and orthogonality on the diagonal
        g=dot_table(L,H,M,U);G=-dot_table(L,H,-U,-M)
        a=np.zeros_like(g);b=a.copy()
        for k in range(3):
            a=upper(a+np.maximum(abs(L[:,k,None]-U[None,:,k]),abs(H[:,k,None]-M[None,:,k]))**2)
            b=upper(b+np.maximum(abs(L[:,k,None]+U[None,:,k]),abs(H[:,k,None]+M[None,:,k]))**2)
        return np.maximum(g,lower(1-.5*a)),np.minimum(G,upper(.5*b-1))
    tt=gram(T,T1,T,T1);tv=gram(T,T1,V,V1);vv=gram(V,V1,V,V1)
    cf=(C[None,:],C1[None,:]);ff=(-f1[:,None],-f[:,None])
    def add(x,y):return lower(x[0]+y[0]),upper(x[1]+y[1])
    w=add(tt,times(*tv,*cf))
    z=add((tv[0].T,tv[1].T),times(*vv,*cf))
    p=add(w,times(*z,*ff))
    a,b=times(j,j1,lower(1-rk1),upper(1-rk))
    c,e=times(j,j1,lower(1/h1),upper(1/h))
    return np.maximum(d,times(*p,*times(a[:,None],b[:,None],c[None,:],e[None,:]))[0])

def certify(lo,hi):
    n=len(lo);assert lo.shape==(n,19) and n%4==0 and np.isfinite(lo).all() and np.all(lo<=hi)
    Y,Z=lo[:,:3],hi[:,:3];N,N1=lo[:,3:6],hi[:,3:6];T,T1=lo[:,6:9],hi[:,6:9];V,V1=lo[:,9:12],hi[:,9:12]
    C,C1=lo[:,12],hi[:,12];h,h1=lo[:,13],hi[:,13];j,j1=lo[:,18],hi[:,18];assert h.min()>0 and j.min()>0
    k=lower(1/h1);k1=upper(1/h);rk=lower(.295*k);rk1=upper(.295*k1);m,m1=times(k,k1,C,C1)
    cV,cV1=interval_vector_times(V,V1,C,C1);d0,d1=interval_vector_times(lower(T+cV),upper(T1+cV1),k,k1)
    ut,ut1=interval_vector_times(T,T1,lower(1-rk1),upper(1-rk))
    vm,vm1=interval_vector_times(V,V1,lower(-.295*m1),upper(-.295*m))
    dy,dy1=interval_vector_times(lower(ut+vm),upper(ut1+vm1),j,j1)
    dn,dn1=interval_vector_times(d0,d1,j,j1)
    d=dot_table(dy,dy1,dn,dn1);direct=support_table(Y,Z,N,N1)
    # The enclosing arclength of any two points in an interval of bins
    # is bounded by the integral of the piecewise upper speed.  On short
    # arcs the analytic kernel applies without interval dependency losses.
    pref=np.r_[0.,np.cumsum(np.r_[j1,j1])/n]
    ii=np.arange(n)
    for off in range(n//2):
        jj=(ii+off)%n
        good=(pref[ii+off+1]-pref[ii]+5.e-8<.21)
        if not good.any():break
        i0=ii[good];i1=jj[good]
        floor=lower(.00026*j[i0]*j[i1]/1.024**2)
        d[i0,i1]=np.maximum(d[i0,i1],floor)
        d[i1,i0]=np.maximum(d[i1,i0],floor)
    d=basis_bound(T,T1,V,V1,C,C1,j,j1,h,h1,d)
    diag=float(np.diag(d).min());ad=times(T[:,2],T1[:,2],C,C1)[1]
    az=float(lower(V[:,2]-ad).min());lat=float(N1[:,2].max())
    U=orientation_floor(d,n//2);W=orientation_floor(d.T,n//2)
    a=np.arange(n);un=[];fixed=min_local=min_far=np.inf;nf=nc=0
    for z in range(1,n//2+1):
        b=(a+z)%n
        # U tests support at b; W at a. Equal-bin intervals follow from positive diagonal d.
        for ob,raw in ((U[:,z],direct[b,a]),(W[:,z],direct[a,b])):
            far=raw>0;nf+=int(far.sum());nc+=int((~far&(ob>0)).sum())
            if far.any():min_far=min(min_far,float(raw[far].min()))
            if z>1 and (~far).any():min_local=min(min_local,float(ob[~far].min()))
            ids=np.where((~far)&(ob<=0))[0]
            if ids.size:un.extend([[int(i),z,float(ob[i]),float(raw[i])] for i in ids])
    per_lo=float(lower(j.mean()));per_hi=float(upper(j1.mean()))
    mass_lo=float(lower(lower(k*j).mean()));mass_hi=float(upper(upper(k1*j1).mean()))
    sqlo=np.where((C<=0)&(C1>=0),0,np.minimum(C*C,C1*C1));sqhi=np.maximum(C*C,C1*C1)
    nlo=np.maximum(0,lower(sqlo*k));nhi=upper(sqhi*k1)
    avk=[float(lower(mass_lo/per_hi)),float(upper(mass_hi/per_lo))]
    avn=[float(lower(lower(nlo*j).mean()/per_hi)),float(upper(upper(nhi*j1).mean()/per_lo))]
    aa=arb(31)/100;dd=arb(7)/10;bb=aa+arb(1)/8192
    beta_lo=float((dd*(dd*aa).sinh()/(dd*bb).cosh()).lower())-E
    beta_hi=float((dd*(dd*bb).sinh()/(dd*aa).cosh()).upper())+E
    p0=2*math.pi;Rl=float(lower(per_lo/p0));Ru=float(upper(per_hi/p0))
    Wlo=float(lower((mass_lo/p0)**2+(beta_lo*Rl)**2));Whi=float(upper((mass_hi/p0)**2+(beta_hi*Ru)**2))
    flux=dict(orbit_radius=[Rl,Ru],mean_circumferential_k=avk,mean_meridian_n=avn,
              W=[Wlo,Whi],terminal_ab_minus_K=[float(lower(avk[0]*avn[0])),float(upper(avk[1]*avn[1]))])
    return dict(bins=n,angular_flux=flux,diagonal_derivative_lower=diag,positive_azimuth_factor=az,normal_vertical_upper=lat,
                far_directed_pairs=nf,derivative_triangle_pairs=nc,remainder=len(un),worst=sorted(un,key=lambda a:a[2])[:12],
                minimum_direct_slack=min_far,minimum_triangle_slack_after_adjacent=min_local,
                completed=bool(diag>0 and az>0 and lat<0 and not un))

if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());src=np.load(cfg['input'])
    out=certify(src['lower'],src['upper'])
    print(json.dumps(out),flush=True)
    Path("result.json").write_text(json.dumps(out))
