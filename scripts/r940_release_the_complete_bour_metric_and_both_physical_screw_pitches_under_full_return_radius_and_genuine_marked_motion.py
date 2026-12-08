"""Free both real hard endpoint shapes, the metric coefficients, signed return side, and the complete pitch interval."""
from pathlib import Path
import json,warnings
import numpy as np
from scipy.spatial.distance import pdist
warnings.filterwarnings('ignore',category=RuntimeWarning)
P0=np.array([9646528,3285036,-28732,332244,11825182,-2717264,-716508,-3530708,-263739,3132862,342478,63901,-117955,-147459,-113085])/1e7
def norm(x):return np.linalg.norm(x,axis=-1)
def diff(x,k,order):
    sh=[1]*x.ndim;sh[1]=len(k);return np.fft.ifft(np.fft.fft(x,axis=1)*(1j*k.reshape(sh))**order,axis=1).real
def primitive(x,k):
    ft=np.fft.fft(x,axis=1);ft[:,0]=0;ft[:,1:]/=(1j*k[1:]);val=np.fft.ifft(ft,axis=1).real;return val-val[:,:1]

def data(u,p):
    z=p[3];s=np.sin;c=np.cos
    f=p[0]+p[1]*s(2*u)+p[2]*s(4*u);d=2*p[1]*c(2*u)+4*p[2]*c(4*u);e=-4*p[1]*s(2*u)-16*p[2]*s(4*u);ddd=-8*p[1]*c(2*u)-64*p[2]*c(4*u)
    w=-s(u)-3*z*s(3*u);wp=-c(u)-9*z*c(3*u);wpp=s(u)+27*z*s(3*u)
    return f,d,e,ddd,w,wp,wpp

def metric_speed(u,v,p,second=False):
    f,d,e,ddd,w,wp,wpp=data(u,p);M=d*d+w*w;T=f*f-v*v;S=d*d*f*f/(M*T)
    if not second:return S
    Mp=2*(d*e+w*wp);Mpp=2*(e*e+d*ddd+wp*wp+w*wpp);Tp=2*f*d;Tpp=2*(d*d+f*e)
    dl=2*e/d+2*d/f-Mp/M-Tp/T;dl1=2*(ddd/d-(e/d)**2)+2*(e/f-(d/f)**2)-Mpp/M+(Mp/M)**2-Tpp/T+(Tp/T)**2
    return S,S*dl,S*(dl*dl+dl1)

def evaluate(p,n,nt,side,output=False):
    u=np.arange(n)[None,:]*2*np.pi/n;k=np.fft.fftfreq(n,d=1/n)
    f,d,e,_,w,wp,_=data(u,p);m=np.hypot(d,w);fmin=p[0]-abs(p[1])-abs(p[2]);R=p[9]
    if fmin<.25 or m.min()<.2:return None
    vs=np.linspace(p[15]*fmin,p[16]*fmin,nt)[:,None]
    if np.max(abs(vs))>.92*fmin or abs(vs[-1,0]-vs[0,0])<.04:return None
    sample=np.linspace(-np.pi/2,np.pi/2,65)[None,:];S=metric_speed(sample,vs,p)
    root=sample[0,S.argmax(1)][:,None]
    if np.abs(root).max()>.53:return None
    for j in range(4):
        val,dp,dd=metric_speed(root,vs,p,True)
        if np.any(dd>-.15):return None
        root-=np.clip(dp/dd,-.05,.05)
    val,dp,dd=metric_speed(root,vs,p,True)
    if np.abs(dp).max()>.00001 or np.max(np.abs(np.diff(root[:,0])))>.16:return None
    if np.min(val[:,0]-np.max(np.where(abs(sample-root)>.34,S,-np.inf),axis=1))<.005:return None
    om=np.sqrt(val);r=np.sqrt(f*f-vs*vs)/om;dr=f*d/(om*om*r)
    hh=np.sign(np.sin(u-root))*np.sqrt(np.maximum(0,m*m-dr*dr));hh=np.where(abs(vs)<1e-13,-w,hh)
    pu=vs*hh/(f*r);zu=-om*r*hh/f
    Sg=[p[i] for i in [4,5,6,11,13]];Cg=[p[i] for i in [7,8,10,12,14]]
    g=sum(Sg[i]*np.sin((i+1)*u)+Cg[i]*np.cos((i+1)*u) for i in range(5))
    gp=sum((i+1)*(Sg[i]*np.cos((i+1)*u)-Cg[i]*np.sin((i+1)*u)) for i in range(5))
    th=primitive(pu,k)+om*g;z=primitive(zu,k)+vs*g;c=np.cos(th);s=np.sin(th)
    C=np.stack([r*c,r*s,z],axis=-1)
    nr=(om*r*zu-vs*r*pu)/(f*m);na=vs*dr/(f*m);nz=-om*r*dr/(f*m)
    N=np.stack([nr*c-na*s,nr*s+na*c,nz],axis=-1)
    spine=C+side*R*N;ds=diff(spine,k,1);ds2=diff(spine,k,2);spd=norm(ds);T=ds/spd[...,None]
    if spd.min()<.04:return None
    Cu=diff(C,k,1);cdot=np.sum(T*Cu,axis=-1)
    if cdot.min()<.04:return None
    kr=norm(np.cross(ds,ds2,axis=-1))/spd**3;kmax=kr.max()
    curvature_rad=1/kr.max(1);ii,jj=np.triu_indices(n,1);delta=spine[:,ii]-spine[:,jj];length2=(delta**2).sum(2)
    normcomp=np.maximum.reduce([norm(np.cross(delta,T[:,ii])),norm(np.cross(delta,T[:,jj])),np.full_like(length2,1e-14)])
    normalradius=(length2/(2*normcomp)).min(1);reach=np.minimum(curvature_rad,normalradius)
    D=np.sqrt(length2.max(1))+2*R
    lengths=2*np.pi*np.mean(spd,axis=1);vol=np.pi*R**2*lengths
    # Actual hard second form. Both independent derivatives include the material screw shear.
    Cuu=diff(C,k,2);ss=np.stack([-om**2*C[...,0],-om**2*C[...,1],z*0],axis=-1);su=np.stack([-om*Cu[...,1],om*Cu[...,0],z*0],axis=-1)
    IIss=(ss*N).sum(2);IIsu=(su*N).sum(2);IIuu=(Cuu*N).sum(2)
    H=(IIss*(m*m+f*f*gp*gp)-2*IIsu*f*f*gp+IIuu*f*f)/(2*f*f*m*m)
    K=-(e*m*m-d*(d*e+w*wp))/(f*m**4)
    hr=1/np.max(abs(H)+np.sqrt(np.maximum(0,H*H-K)),axis=1)
    dt=min(D[0],D[-1]);ge=min(R,reach.min()-R,hr.min())/dt
    B=np.cross(T,-side*N);B/=norm(B)[...,None]
    # The transverse clock is always the same physical normal-circle angle away from the retained strip.
    # No added material rotation. Distant return arc endpoints and actual hard marks are reported separately.
    marks=np.concatenate([C,spine+side*R*N,spine+R*B,spine-R*B],axis=1)
    hd0=pdist(C[0]);hd1=pdist(C[-1]);hardmacro=np.max(abs(hd1-hd0))/2
    chord=np.max(abs(pdist(marks[0])-pdist(marks[-1])))/2
    aa=marks[0]-marks[0].mean(0);bb=marks[-1]-marks[-1].mean(0)
    rms=np.sqrt(max(0,np.mean(np.sum(aa*aa+bb*bb,axis=1))-2*sum(np.linalg.svd(aa.T@bb/len(aa),compute_uv=False))))
    mat=max(chord,rms)/dt;shape=abs(D[-1]-D[0])/2/dt
    if not np.isfinite([ge,mat,shape]).all():return None
    result=dict(par=p.tolist(),side=side,pitches=[float(vs[0,0]),float(vs[-1,0])],take_last_as_initial=bool(D[-1]<D[0]),D0=float(dt),D=D.tolist(),reach_gamma=reach.tolist(),hard_focal_radius=hr.tolist(),geometry_ratio=float(ge),material_ratio=float(mat),measured_hard_ratio=float(hardmacro/dt),diameter_change_ratio=float(shape),raw_centerline_lengths=lengths.tolist(),raw_solid_volumes=vol.tolist(),relative_volume_change=float(abs(vol[-1]-vol[0])/vol[0]),raw_rms_ratio=float(rms/dt),contact_dot=float(cdot.min()),root_range=[float(root.min()),float(root.max())],period_err=float(max(abs(pu.mean(1)).max(),abs(zu.mean(1)).max())))
    if output:return result,dict(u=u.ravel(),v=vs.ravel(),omega=om.ravel(),root=root.ravel(),C=C,N=N,Gamma=spine,T=T,returnB=B,marks=marks)
    return result

lower=np.array([.60,.1,-.08,-.08,-3,-1.2,-.6,-1.2,-.65,.17,-.52,-.48,-.48,-.35,-.35,-.89,-.89])
upper=np.array([2.2,.68,.08,.20,3,1.2,.6,1.2,.65,.65,.52,.48,.48,.35,.35,.89,.89])
move=np.array([.1,.05,.012,.019,.17,.06,.039,.055,.041,.033,.024,.028,.025,.020,.02,.11,.11])
def obj(v,target):
    if v is None:return -1e4
    k=v['geometry_ratio'];m=v['material_ratio'];h=v['measured_hard_ratio'];d=v['diameter_change_ratio']
    return m+.32*h+.26*d+.045*min(v['relative_volume_change'],1.)+min(.012,k-target)*.7-max(0,target-k)*7.5

def whole_stage(zk,idx,out):
    import world as W
    p=np.asarray(zk['par']);W.P[:]=p[:15];W.R=zk['side']*p[9]
    def matpieces(m,us,qs):
        U=W.Jet(us,1,0);Q=W.Jet(qs,0,1);beta=W.compose(m['b'],U)
        L=.55;a=.005
        def kern(x):
            inside=abs(x)<1;z=np.clip(x,-1,1);z2=z*z
            k=np.where(inside,(1-z2)**4,0);dk=np.where(inside,-8*z*(1-z2)**3,0)
            integ=z*(1+z2*(-4/3+z2*(6/5+z2*(-4/7+z2/9))))
            return integ,k,dk
        fa,ha,da=kern(qs/a);fL,hL,dL=kern(qs/L);sc=1-a/L
        if beta.a[0].min()<=0 or beta.a[0].max()>=L/a:raise ValueError('compact circle derivative')
        corr=W.chain(Q,a*(fa-fL)/sc,(ha-a*hL/L)/sc,(da/a-a*dL/L**2)/sc)
        w=Q+(beta-1)*corr;nu=m['nu']
        ix,ku,dku=kern(w.a[0]/nu)
        xx=w.a[0]/nu;zz=np.clip(xx,-1,1);d2ku=np.where(abs(xx)<1,-8*(1-zz**2)**2*(1-7*zz**2),0)
        cut=W.chain(w,ku,dku/nu,d2ku/nu**2);ua=U+W.compose(m['alpha'],U)*w*cut
        cw=W.cs(w);sw=W.sn(w);rs=W.compose(m['rad'],ua);an=W.compose(m['ang'],ua)
        C=[rs*W.cs(an),rs*W.sn(an),W.compose(m['z'],ua)]
        soft=[C[k]+W.R*((cw-1)*W.compose(m['N'],ua,k)+sw*W.compose(m['B'],ua,k)) for k in range(3)]
        r=W.compose(m['rad'],U);theta=W.compose(m['ang'],U)+m['om']*W.scale*Q
        hard=[r*W.cs(theta),r*W.sn(theta),W.compose(m['z'],U)+m['v']*W.scale*Q]
        return soft,hard
    W.pieces=matpieces
    us=np.arange(72)*2*np.pi/72;qs=np.unique(np.r_[np.arange(72)*2*np.pi/72-np.pi,[0.,.00008,.00012,.00016,.004,.04,.12,.27,.41],[-.00008,-.00012,-.00016,-.004,-.04,-.12,-.27,-.41]])
    U,Q=np.meshgrid(us,qs,indexing='ij');V=np.linspace(*zk['pitches'],7)
    if zk['take_last_as_initial']:V=V[::-1]
    A=None;rows=[];rr=zk['D0']*.1
    for j,v in enumerate(V):
        m=W.raw(v,2048);x=W.field(m,U,Q);G,N,curv,ar=W.geometry(x);pts=x[...,0,:].reshape(-1,3);nn=N.reshape(-1,3)
        if A is None:
            eig,vv=np.linalg.eigh(G);A=(vv/np.sqrt(eig)[...,None,:])@vv.swapaxes(-1,-2)
        err=float(abs(np.log(np.linalg.eigvalsh(A@G@A))).max());tree=W.cKDTree(pts)
        ball=min(tree.query(pts+i*rr*nn)[0].min()-rr for i in [-1,1]);op=W.cKDTree(pts+rr*nn).query(pts-rr*nn)[0].min()-2*rr
        rows.append(dict(v=float(v),K=curv,min_area=ar,log=err,ball=float(ball),opposite=float(op)))
        np.savez_compressed(out/f'whole-spliced-{idx}-{j}.npz',u=us,q=qs,W=x.astype(np.float32),G=G.astype(np.float32),v=v)
    return rows

def main():
    out=Path('world');out.mkdir(exist_ok=True)
    rng=np.random.default_rng(12891138);alltop=[]
    for side in [1,-1]:
        start=np.r_[P0,-.285,.09];pool=[]
        for target in [.092,.103,.11]:
            p=start.copy();base=evaluate(p,48,5,side);best=base;newcount=0
            if pool and obj(max(pool,key=lambda x:obj(x,target)),target)>obj(base,target):
                best=max(pool,key=lambda x:obj(x,target));p=np.array(best['par'])
            for stage,amp in enumerate([1.4,.8,.5,.32,.2,.11]):
                keep=[]
                for j in range(125):
                    trial=np.clip(p+amp*move*rng.normal(size=len(p)),lower,upper)
                    if j%11==0:
                        trial[15:]=np.clip(trial[15:]+rng.normal(0,.17,2),-.89,.89)
                    res=evaluate(trial,48,5,side)
                    if res is not None:
                        newcount+=1;keep.append(res)
                if keep:
                    win=max(keep,key=lambda x:obj(x,target))
                    if obj(win,target)>obj(best,target):best=win;p=np.array(win['par'])
                    pool+=sorted(keep,key=lambda x:obj(x,target),reverse=True)[:2]
            if best:
                alltop.append(best)
                print('free-centerline-stage',json.dumps([side,target,newcount,best['geometry_ratio'],best['material_ratio'],best['measured_hard_ratio'],best['diameter_change_ratio'],best['pitches']]),flush=True)
        for target in [.08,.10,.115]:
            pool=sorted(pool,key=lambda x:obj(x,target),reverse=True)
            alltop+=pool[:3]
    unique={str([z['par'],z['side']]):z for z in alltop};held=[]
    for i,v in enumerate(unique.values()):
        fin=evaluate(np.array(v['par']),256,21,v['side'],True)
        if fin is None:continue
        z,arrays=fin;z['index']=i;held.append(z)
        np.savez_compressed(out/f'actual-full-return-{i}.npz',**arrays)
        print('free-centerline-held',json.dumps([i,z['side'],z['geometry_ratio'],z['material_ratio'],z['measured_hard_ratio'],z['diameter_change_ratio'],z['pitches'],z['D0'],z['period_err']]),flush=True)
    enriched=sorted(held,key=lambda v:obj(v,.102),reverse=True)[:3]
    for i,z in enumerate(enriched):
        try:
            z['actual_full_fields']=whole_stage(z,i,out)
            print('spliced-full',json.dumps([i,z['index'],z['actual_full_fields']]),flush=True)
        except (ValueError,FloatingPointError,np.linalg.LinAlgError) as e:
            z['actual_field_singularity']=str(e);print('spliced-stop',i,str(e),flush=True)
    (out/'actual-geometry-and-movement.json').write_text(json.dumps(dict(held=held),indent=1))
if __name__=='__main__':main()
