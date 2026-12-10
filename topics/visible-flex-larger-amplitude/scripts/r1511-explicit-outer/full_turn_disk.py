"""Full radial-Darboux trial disk. Turning fixes e(r), then true Cartesian
development and an explicit two-jet collar weld measure the physical metric."""
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.integrate import cumulative_simpson
from scipy.spatial.distance import cdist
from pressure_left_core import step
from regular_left_core import rl
from left_physical_state import Physical
BASE=.6;END=1.54;CUT=1.30
M=[1,4,5,6];J=np.array([2,3])

def cut2(t):
    s,d=step(t);dd=np.zeros_like(t);i=(t>0)&(t<1);v=t[i];ds=d[i]
    l=1/v**2+1/(1-v)**2
    dd[i]=ds*(1-2*s[i])*l+s[i]*(1-s[i])*(-2/v**3+2/(1-v)**3)
    return s,d,dd

def fields(p,r):
    z=np.minimum(r,BASE);w,wp,F,Fr,Frr=p.at(z)
    ii=r>BASE
    if ii.any():
        R=r[ii];x=R-BASE;h=.027
        v0,vd,f,d,dd=p.at(np.array([BASE]))
        # This is a new broad physical shoulder, independent of the right shooting words.
        t=x/(CUT-BASE);sw,sp,spp=cut2((t-.38)/.62);C=1-sw
        sp=-sp/(.62*(CUT-BASE));spp=-spp/(.62*(CUT-BASE))**2
        u=x*np.exp(-x/h);up=np.exp(-x/h)*(1-x/h);upp=np.exp(-x/h)*(x/h-2)/h
        v=x*x*np.exp(-x/h);vp=np.exp(-x/h)*(2*x-x*x/h);vpp=np.exp(-x/h)*(2-4*x/h+x*x/h**2)
        z=f+d*u[:,None]+.5*(dd+2*d/h)*v[:,None]
        dz=d*up[:,None]+.5*(dd+2*d/h)*vp[:,None]
        ddz=d*upp[:,None]+.5*(dd+2*d/h)*vpp[:,None]
        F[ii]=C[:,None]*z;Fr[ii]=sp[:,None]*z+C[:,None]*dz
        Frr[ii]=spp[:,None]*z+2*sp[:,None]*dz+C[:,None]*ddz
        xi=np.clip(t,0,1);lobe=.68*np.sin(np.pi*xi)**4
        dl=.68*4*np.sin(np.pi*xi)**3*np.cos(np.pi*xi)*np.pi/(CUT-BASE)
        lobe[t>=1]=0;dl[t>=1]=0
        g=v0[0]*np.exp((vd[0]/v0[0])*u)
        w[ii]=g*C+lobe;wp[ii]=g*((vd[0]/v0[0])*up*C+sp)+dl
    return w,wp,F,Fr,Frr

def bs(r,m,n,extent):
    # Even polynomials in r multiply the regular polar harmonic r^m.
    knots=np.linspace(0,extent,n-4+1)**2/extent**2
    t=np.r_[[0.]*4,knots,[1.]*4]
    spl=BSpline(t,np.eye(n),4,extrapolate=False)
    rr=np.maximum(r,1e-10);v=np.minimum(1,(r/extent)**2)
    b,bp,bpp=spl(v),spl(v,1),spl(v,2);pr=(rr/extent)**m
    h=pr[:,None]*b;d=(pr/rr)[:,None]*(m*b+2*v[:,None]*bp)
    dd=(pr/rr**2)[:,None]*(m*(m-1)*b+(4*m+2)*v[:,None]*bp+4*v[:,None]**2*bpp)
    # Exactly zero before the full flat cuff; the entire collar has all jets fixed.
    cw,cd,cdd=cut2((r-.90)/(CUT-.90));cd/=(CUT-.90);cdd/=(CUT-.90)**2
    dd=(1-cw[:,None])*dd-2*cd[:,None]*d-cdd[:,None]*h
    d=(1-cw[:,None])*d-cd[:,None]*h;h*=1-cw[:,None]
    # Remove the m=1 rigid tilt gauge at the center.
    if m==1:h,d,dd=h[:,1:],d[:,1:],dd[:,1:]
    return h,d,dd

def Fourier(j,F,D,DD,q):
    j=np.asarray(j);co=np.cos(j[:,None]*q);si=np.sin(j[:,None]*q)
    return np.stack([F@co,D@co,-(F*j)@si,DD@co,-(D*j)@si,-(F*j*j)@co])

def linear(p,n,extent):
    # Solve all four actual quadratic height equations in Cartesian-regular modes.
    r=np.unique(np.r_[np.linspace(.0005,rl,190),np.linspace(rl,BASE,150),
                     np.linspace(BASE,extent,205)]);w,wp,f,d,dd=fields(p,r);q=np.arange(32)*2*np.pi/32
    Z=Fourier(J,f,d,dd,q);R=r[:,None];e=1+w*w;a=w*wp/e
    S=Z[3]*(Z[5]+R*Z[1]/e[:,None])-(Z[4]-Z[2]/R)**2-a[:,None]*(Z[1]*Z[5]-Z[2]**2/R)
    co={};report={}
    for m in M:
        sm=(2/len(q))*(S@np.cos(m*q))
        h,dh,ddh=bs(r,m,n,extent)
        L=(r/e)[:,None]*(w[:,None]*ddh+wp[:,None]*(dh-m*m*h/R))
        # Components on the exact zero-slope outer cuff vanish identically.
        wt=1/np.maximum(.0003,r*r)
        mat=np.r_[wt[:,None]*L,1e-5*ddh,1e-6*np.eye(L.shape[1])]
        rhs=np.r_[-wt*sm,np.zeros(len(r)+L.shape[1])]
        cc=np.linalg.lstsq(mat,rhs,rcond=5e-12)[0];co[m]=cc
        report[m]=[float(max(abs(wt*sm))),float(max(abs(wt*(L@cc+sm)))),float(max(abs(ddh@cc)))]
    return co,report

def qdiff(y,order):
    n=y.shape[1];k=np.fft.fftfreq(n)*n
    if order%2 and n%2==0:k[n//2]=0
    fac=(1j*k)**order
    if y.ndim==3:fac=fac[:,None]
    return np.fft.ifft(np.fft.fft(y,axis=1)*fac,axis=1).real

def full(p,co,n,eps,extent,nr,nq):
    # Both sides of true root's lock and the spline knots are explicitly sampled.
    r=np.unique(np.r_[0.,np.linspace(.00045,rl,nr//3),np.linspace(rl,BASE,nr//3),
                   np.linspace(BASE,extent,nr//2)])
    z=np.maximum(r,1e-10); q=np.arange(nq)*2*np.pi/nq
    w,wp,F,D,DD=fields(p,z);w[0]=0.;wp[0]=p.c
    a=Fourier(J,F,D,DD,q);a[:,0]=0;a[3,0]=2*p.A*np.cos(2*q)
    b=np.zeros_like(a)
    for m,c in co.items():
        h,hp,hpp=bs(r,m,n,extent)
        b+=Fourier([m],(h@c)[:,None],(hp@c)[:,None],(hpp@c)[:,None],q)
    a*=eps;b*=eps**2
    v,d,dq,dd,drq,dqq=a
    # exp(v)-1-v^2/2 gives true infinite angular tails while preserving S at second order.
    ev=np.exp(np.clip(v,-40,40));g1=ev-v;g2=ev-1
    f=np.expm1(v)-.5*v*v+b[0];fr=g1*d+b[1]+w[:,None];fq=g1*dq+b[2]
    frr=g1*dd+g2*d*d+b[3]+wp[:,None]
    frq=g1*drq+g2*d*dq+b[4];fqq=g1*dqq+g2*dq*dq+b[5]
    zmean=cumulative_simpson(w,x=r,initial=0.);height=f+zmean[:,None];fr[0]=0.;fq[0]=0.
    R=z[:,None];v=fq/R;v[0]=0.
    c0=1-v*v;num=1+fr*(fqq/R)/np.maximum(c0,1e-10)
    rec=dict(epsilon=eps,nr=len(r),nq=nq,extent=extent,
             minCircleMetric=float(c0.min()),minTurningNumerator=float(num.min()))
    if c0.min()<=.0001 or num.min()<=.0001 or np.max(abs(a[0]))>25:
        rec["status"]="outside positive-turning chart";return rec
    e0=np.max(fr*fr/c0,axis=1);lo=e0;hi=e0+1.;u=R*np.sqrt(c0)
    def turn(e):return (num/np.sqrt(np.maximum(1e-28,e[:,None]*c0-fr*fr))).mean(axis=1)
    for _ in range(24):
        idx=turn(hi)>1;hi[idx]=e0[idx]+2*(hi[idx]-e0[idx])
    if np.max(turn(hi))>1:raise ArithmeticError("missing upper turning bound")
    for _ in range(54):
        mid=(lo+hi)/2;t=turn(mid);idx=t>1;lo=np.where(idx,mid,lo);hi=np.where(idx,hi,mid)
    e=(hi+lo)/2;e[0]=1.;det=e[:,None]*c0-fr*fr;sq=np.sqrt(det)
    P=frr*(fqq+R*fr/e[:,None])-(frq-v)**2
    DN=R*c0*num;wg=det**(-1.5)
    ratio=(P*wg).sum(1)/(DN*wg).sum(1);ratio[0]=0.;ep=2*e*ratio
    L=P-ratio[:,None]*DN
    # K_gamma sqrt(det gamma) = -e L / (r*det_normalized^(3/2)).
    density=-e[:,None]*L*wg/R;density[0]=0
    u=R*np.sqrt(c0);A=-fr*v/np.sqrt(c0);B=sq/np.sqrt(c0);Tq=num/sq
    Bq=-(fr*frq/c0+fr*fr*v*(fqq/R)/c0**2)/B
    Tr=(A*Tq-Bq)/u;Tr[0]=0.
    th=cumulative_simpson(Tr,x=r,axis=0,initial=0.)+q+np.pi/2
    t=np.stack([np.cos(th),np.sin(th)],axis=-1);jt=np.stack([-t[:,:,1],t[:,:,0]],axis=-1)
    yr=A[:,:,None]*t-B[:,:,None]*jt;y=cumulative_simpson(yr,x=r,axis=0,initial=0.)
    vr=(frq-v)/R;Ar=-frr*v/np.sqrt(c0)-fr*vr/c0**1.5
    Br=(ep[:,None]-2*fr*frr/c0-2*fr*fr*v*vr/c0**2)/(2*B)
    yrr=(Ar+B*Tr)[:,:,None]*t+(A*Tr-Br)[:,:,None]*jt
    # The partial locked disk has no outer condition. The full disk pays the actual weld.
    if extent>1:
        cc,cp,cpp=cut2((r-CUT)/(.19));cc=cc[:,None,None];cp=cp[:,None,None]/.19;cpp=cpp[:,None,None]/.19**2
        er=np.stack([np.cos(q),np.sin(q)],axis=1)[None]
        diff=r[:,None,None]*er-y
        yrr=(1-cc)*yrr+2*cp*(er-yr)+cpp*diff
        yr=(1-cc)*yr+cc*er+cp*diff;y+=cc*diff
    yq=qdiff(y,1);yrq=qdiff(yr,1);yqq=qdiff(y,2)
    X=np.dstack([y,height[-1].mean()-height])
    U=np.dstack([yr,-fr]);V=np.dstack([yq,-fq])/R[:,:,None]
    SS=np.dstack([yrr,-frr]);SQ=np.dstack([yrq,-frq])/R[:,:,None]
    QQ=np.dstack([yqq,-fqq])/R[:,:,None]**2
    E=(U*U).sum(2);mix=(U*V).sum(2);G=(V*V).sum(2)
    area=np.linalg.norm(np.cross(U,V),axis=2);area[0]=1.
    N=np.cross(U,V)/np.maximum(area[:,:,None],1e-20)
    l=(SS*N).sum(2);m=(SQ*N).sum(2);nn=(QQ*N).sum(2)
    H=(l*G-2*mix*m+nn*E)/(2*area**2);K=(l*nn-m*m)/area**2
    curvature=abs(H)+np.sqrt(np.maximum(0,H*H-K));curvature[0]=p.c+2*eps*abs(p.A)
    er=E/e[:,None]-1;g=G-1;mix/=np.sqrt(e[:,None])
    res=.5*(abs(er+g)+np.hypot(er-g,2*mix));res[0]=0
    rec.update(status="developed",turnError=float(max(abs(turn(e)-1))),KdensityMax=float(np.max(abs(density))),
               actualGram=float(res.max()),coreGram=float(res[r<=BASE].max()),actualC=float(curvature.max()),
               rowMax=[float(max(abs(er[1:]).ravel())),float(max(abs(mix[1:]).ravel())),float(max(abs(g[1:]).ravel()))],
               actualMinArea=float(area[1:].min()),QthroughCore=float(abs(ratio[r<=BASE]).max()))
    if extent>1:rec.update(hardware(X,r,q,curvature.max()))
    return rec
def hardware(X,r,q,Cp):
    # Same physical receiver for all widths. Each constituent meets on an open flat collar or a C2 waist.
    from scipy.integrate import quad
    eta=.12;b=.42;dw=b*(1+eta*np.pi/2);W=END+dw;J=quad(lambda v:np.sqrt(np.sin(v)),0,np.pi/2)[0]
    b0=W/(1+eta*J);delta=.21*W;e=np.array([1.,0.,0.]);ez=np.array([0.,0.,-1.])
    ang=np.linspace(0,2*np.pi,72,endpoint=False);er=np.c_[np.cos(ang),np.sin(ang),np.zeros_like(ang)]
    fixed=[];crest=float(Cp)
    for v in np.linspace(0,np.pi/2,37):
        f=lambda t:1+eta/np.sqrt(np.sin(2*t))
        dr,dz=[b*quad(lambda t:fn(t)*f(t),0,v,epsabs=3e-10)[0] if v else 0 for fn in [np.cos,np.sin]]
        fixed.append((END+dr)*er+dz*ez)
        mer=0. if v==0 or v==np.pi/2 else 1/(b*(1+eta/np.sqrt(np.sin(2*v))))
        crest=max(crest,mer,np.sin(v)/(END+dr))
        s=np.sin(v);c=np.cos(v);Jv=quad(lambda t:np.sqrt(np.sin(t)),0,v)[0]
        rr=W-b0*(1-c+eta*Jv);zz=-dw-b0*(s+2*eta*np.sqrt(s))
        if v==0:
            crest=max(crest,1/W)
        else:
            pp=b0*(1+eta/np.sqrt(s));qq=rr/c if v<np.pi/2 else b0*(1+eta)
            aa=pp+2*delta*c*(1-4*s*s)*np.cos(ang);dd=qq-2*delta*c*s*s*np.cos(ang)
            bb=-2*delta*c*s*np.sin(ang)
            rad=.5*(aa+dd-np.hypot(aa-dd,2*bb));crest=max(crest,1/rad.min())
        n=c*er+s*ez;dot=n[:,0]
        fixed.append(rr*er+np.array([0,0,zz])+delta*(s*s*e+2*s*dot[:,None]*(ez-s*n)))
    fixed=np.vstack(fixed)
    def rot(x,h):
        v=x.copy();co=np.cos(h);si=np.sin(h);v[...,0]=co*x[...,0]-si*x[...,1];v[...,1]=si*x[...,0]+co*x[...,1]
        return v
    top=X[::max(1,len(r)//35),::max(1,len(q)//32)].reshape(-1,3)
    full=np.r_[top,fixed[::3]]
    D=max(cdist(chunk,full).max() for chunk in np.array_split(full,8))
    static=fixed[::31];markers0=X[::max(1,len(r)//19),::4].reshape(-1,3);a=np.r_[markers0,static]
    mx=0.
    for nphase in [1,2,3,4,5,6,7,8]:
        k=nphase*len(q)//16;h=2*np.pi*k/len(q)
        state=rot(np.roll(X,-k,axis=1),-h)
        stub=state[::max(1,len(r)//19),::4].reshape(-1,3);b1=np.r_[stub,static]
        dc,df=a-a.mean(0),b1-b1.mean(0)
        mm=dc.T@df/len(a);res=(dc*dc+df*df).sum()/len(a)-2*np.linalg.svd(mm,compute_uv=False).sum()
        mx=max(mx,np.sqrt(max(0,res)),.5*abs(cdist(markers0,static)-cdist(stub,static)).max())
    return dict(Dcloud=float(D),materialWitness=float(mx),witnessOverDcloud=float(mx/D),                                   
                wholeSampledC=float(crest),CtimesDcloud=float(crest*D))
def main():
    load=np.load("parent_controls/all_controls.npz");out=[];save={}
    for j,(L,key) in enumerate([(1.,'L1_seed1_price0.12'),(1.55,'L2_seed2_price0.5')]):
        p=Physical(L,load[key]);save[f'pressure{j}']=p.controls
        for extent in [BASE,END]:
            for n in [18,34]:
                co,rr=linear(p,n,extent)
                for m,v in co.items():save[f'{j}_{extent}_{n}_{m}']=v
                results=[]
                for eps in [.003,.01,.03,.08,.18,.33]:
                    for second in [False,True]:
                        hi=full(p,co if second else {},n,eps,extent,440,80)
                        hi["second"]=second
                        results.append(hi)
                # Further independent space/angle grid for both paths at epsilon .01.
                for second in [False,True]:
                    val=full(p,co if second else {},n,.01,extent,660,112)
                    val.update(second=second,finer=True);results.append(val)
                rec=dict(physicalParent=j,L=L,registration=p.registration,extent=extent,n=n,linear=rr,tests=results)
                concise={k:v for k,v in rec.items() if k!='tests'}
                concise['tests']=[[v['epsilon'],v['second'],v.get('finer',False),v['status'],v['minCircleMetric'],v['minTurningNumerator'],v.get('actualGram'),v.get('actualC'),v.get('Dcloud'),v.get('materialWitness'),v.get('CtimesDcloud')] for v in results]
                print('FULL_TURN_DISK '+json.dumps(concise,allow_nan=False),flush=True);out.append(rec)
    dst=Path("turn_disk_native");dst.mkdir(exist_ok=True)
    np.savez_compressed(dst/'all_fields_and_controls.npz',**save)
    (dst/'all_original_rows.json').write_text(json.dumps(out,allow_nan=False))
if __name__=='__main__':main()
