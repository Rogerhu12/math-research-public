"""Directed ordered pairs for a true parabolic rim; partial endpoint cells retain both orders of the derivative integral."""
import hashlib,json,math
from pathlib import Path
import numpy as np
from flint import arb
E=3e-10

def lower(x):
    return x-E*(1+np.abs(x))

def upper(x):
    return x+E*(1+np.abs(x))

def times(a,b,c,d):
    v=(a*c,a*d,b*c,b*d)
    return lower(np.minimum.reduce(v)),upper(np.maximum.reduce(v))

def interval_vector_times(a,b,c,d):
    return times(a,b,c[:,None],d[:,None])

def dot_table(A,B,C,D):
    n=len(A);v=np.zeros((n,n))
    for q in range(3):
        val,_=times(A[:,q,None],B[:,q,None],C[None,:,q],D[None,:,q])
        v=lower(v+val)
    return v

def support_table(a,b,n,m):
    size=len(a);v=np.zeros((size,size))
    # entry [i,j] = (Y_i - Y_j) dot N_i
    for k in range(3):
        lo=lower(a[:,k,None]-b[None,:,k]);hi=upper(b[:,k,None]-a[None,:,k])
        w,_=times(lo,hi,n[:,k,None],m[:,k,None])
        v=lower(v+w)
    return v

def orientation_floor(D,H):
    # D[i,j] bounds Y'_i dot N'_j in common x/L coordinate. For H>1, every interior cell is complete.
    n=len(D);a=np.arange(n);first=np.zeros(n);last=first.copy();inter=first.copy();result=np.full((n,H+1),np.inf)
    for h in range(1,H+1):
        b=(a+h)%n
        if h==1:result[:,h]=np.minimum.reduce([D[a,a],D[b,b],D[a,b]])
        else:
            v=inter+np.minimum(0,first)+np.minimum(0,last)+np.minimum(0,D[a,b])
            result[:,h]=lower(lower(v+np.minimum(0,.5*D[a,a]))+np.minimum(0,.5*D[b,b]))/n**2-E
        inter=lower(lower(inter+last)+lower(.5*D[b,b]))
        first=lower(first+D[a,b])
        last=lower(np.roll(last,-1)+D[(a+1)%n,(b+1)%n])
    return result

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
def mul(a,b,c,d):return np.minimum.reduce([a*c,a*d,b*c,b*d])-E,np.maximum.reduce([a*c,a*d,b*c,b*d])+E
def ends(a):return float(a.lower())-2e-15,float(a.upper())+2e-15
def data_axis(lo,hi,ix,rad,n,pinned):
    iz=2;other=1-ix;part=(lo[:,3+other]<=0)&(hi[:,3+other]>=0)&(hi[:,3+ix]>.5);assert part.any()
    yl=lo[part];yh=hi[part];bl=ends(arb(float(yl[:,5].min())).asin())[0];bh=ends(arb(float(yh[:,5].max())).asin())[1]
    # At the fixed reflection meridian the unit direction of increasing latitude is (-Nz,Nh).
    dx=mul(yl[:,ix],yh[:,ix],-yh[:,5],-yl[:,5]);dz=mul(yl[:,2],yh[:,2],yl[:,3+ix],yh[:,3+ix])
    dl=float(np.min(dx[0]+dz[0]))-E;dh=float(np.max(dx[1]+dz[1]))+E
    bl,bh,dl,dh=pinned[ix];mid=(bl+bh)/2;pi=arb.pi();step=(pi/2-arb(mid))/n;angle=[arb(mid)+(i+arb(.5))*step for i in range(n)]
    nx=np.array([float(x.cos().mid()) for x in angle]);nz=np.array([float(x.sin().mid()) for x in angle]);w=float(step.mid())
    low=np.empty(n);up=np.empty(n)
    for i in range(0,n,120):
        c=nx[i:i+120,None];ss=nz[i:i+120,None];low[i:i+120]=np.max(np.minimum(c*lo[None,:,ix],c*hi[None,:,ix])+np.minimum(ss*lo[None,:,2],ss*hi[None,:,2]),axis=1)-E
        up[i:i+120]=np.max(np.maximum(c*lo[None,:,ix],c*hi[None,:,ix])+np.maximum(ss*lo[None,:,2],ss*hi[None,:,2]),axis=1)+E
    return dict(nx=nx,nz=nz,low=low,up=up,w=w,extra=(bh-bl)*1.48/2+1.18*(math.pi/2-mid)*w/4+1e-7,dl=dl,dh=dh,b=[bl,bh],nb=int(part.sum()))
def test_donors(cfg,out,ff):
    lo,hi=ff['lower'],ff['upper'];assert np.isfinite(lo).all() and np.all(lo<=hi)
    assert cfg["center_bound"]<=1.18 and max(cfg["center_radii"])<=1.18
    s=[data_axis(lo,hi,ix,.295,cfg['nodes'],ff['axis_limits']) for ix in [0,1]]
    N=lo[:,3:6];H=hi[:,3:6];Y=lo[:,:3];Z=hi[:,:3];hmin=np.zeros(len(lo))
    for d in range(3):hmin+=mul(N[:,d],H[:,d],Y[:,d],Z[:,d])[0]
    # Weighted radial flow handles the full cap; do not include an origin ball.
    def donors(ix,rc,top):
        D=[]
        for j in range(cfg['levels']+1):
            z=top*j/cfg['levels'];room=hmin-np.maximum(N[:,2]*z,H[:,2]*z)-cfg['gap']-4*E
            if room.min()<0:continue
            a=min(np.sqrt(max(0,rc*rc-z*z)),np.min(room/np.maximum(1e-15,np.maximum(abs(N[:,ix]),abs(H[:,ix])))))-5e-8
            if a<=1e-8:continue
            for sign in [-1,1]:
                p=np.zeros(3);p[ix]=sign*a;p[2]=z;D.append(p)
        D=np.asarray(D);assert len(D)>1
        gap=(hmin[None,:]-(np.maximum(D[:,None,0]*N[None,:,0],D[:,None,0]*H[None,:,0])+np.maximum(D[:,None,1]*N[None,:,1],D[:,None,1]*H[None,:,1])+np.maximum(D[:,None,2]*N[None,:,2],D[:,None,2]*H[None,:,2]))).min()-3*E
        size=np.max(np.linalg.norm(D,axis=1))+E;assert gap>=cfg['gap'] and size<rc
        return D,float(gap),float(size)
    def length(ix,D):
        d=s[ix];en=np.maximum.reduce(d['nx'][:,None]*D[None,:,ix]+d['nz'][:,None]*D[None,:,2],axis=1);v0=d['w']*np.sum(.295+np.maximum(d['low'],en-E));v1=d['w']*np.sum(.295+np.maximum(d['up'],en+E))
        # Smooth support can be selected within the chosen C0 tolerance of the complete hull.
        err=d['extra']+2.3*cfg['support_tol'];return [float(v0-d['dh']-err),float(v1-d['dl']+err)]
    recs=[];bank={}
    for r in cfg['center_radii']:
        for top in cfg['heights']:
            for ix in [0,1]:
                D,g,size=donors(ix,r,top);L=[length(j,D) for j in [0,1]];rec=dict(axis=ix,r=r,top=top,gap=g,size=size,num=len(D),L=L,difference=[L[0][0]-L[1][1]-E,L[0][1]-L[1][0]+E]);recs.append(rec);bank[(r,top,ix)]=D
    high=max(recs,key=lambda r:r['difference'][0]);low=min(recs,key=lambda r:r['difference'][1])
    for r in [high,low]:print(json.dumps(r),flush=True)
    strict=high['difference'][0]>0 and low['difference'][1]<0;print(json.dumps(dict(strict_opposite=strict,axis_boxes=[dict(b=d['b'],derivative=[d['dl'],d['dh']],count=d['nb']) for d in s])),flush=True)
    pick=lambda a:bank[(a['r'],a['top'],a['axis'])];dest=out/'actual-certified-point-donor-carriers-for-the-two-reflection-meridians.npz';np.savez_compressed(dest,upper=pick(high),lower=pick(low));print(json.dumps(dict(member=hashlib.sha256(dest.read_bytes()).hexdigest())),flush=True);(out/'all-true-meridian-integral-budgets.json').write_text(json.dumps(dict(candidates=recs,high=high,low=low,strict=strict)))
