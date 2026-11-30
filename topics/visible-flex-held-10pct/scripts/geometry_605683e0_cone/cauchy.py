"""Direct Cartesian two-jet of a q20 developable collar in the fixed physical angle."""
import argparse,gzip,hashlib,json,sys
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline

FIXED='8281b52b7fb6e6ee690a71421c0da92e4a575ffec6d5c96e0131bee32eac5252'
TENSOR='e8d758d74170402e3a3f9a0031a30fd47cc7bed3fc6e67c0fa848c306bf6f315'
def dot(x,y): return np.sum(x*y,axis=-1)
def norm(x): return np.linalg.norm(x,axis=-1)
def scale(x,s): return x*np.asarray(s)[...,None]
def unit2(x,dx,ddx):
    l=norm(x);e=scale(x,1/l);lp=dot(e,dx)
    el=scale(dx-scale(e,lp),1/l)
    lpp=(dot(dx,dx)+dot(x,ddx)-lp**2)/l
    return e,el,scale(ddx-scale(e,lpp)-2*scale(el,lp),1/l)

def physical_material(old,s,send,scripts):
    sys.path[:0]=[str(scripts),str(scripts/'resume_closed')]
    from geometry_f9f458c8_q20_metric_algebra import PhysicalAngle
    from prefix_true_profile import TruePrefix,q,float_bound
    angle=PhysicalAngle(old['chart'],Q(send),Q(3*float(old['warp_reference_q'])))
    delta=Q(1,2**24);qs=Q(s)
    assert not any(qs<k<qs+delta for k in angle.breaks)
    phase=angle.phase(qs,qs+delta)
    a=old['physical_tail_parameters']
    bg=TruePrefix(old['frozen_profile'],dict(radius=a['rCut'],backgroundSlope=a['wCut']),send,cut_width=.04)
    branch=bg.choose(s); assert branch['kind']=='bridge' and branch['piece']==1 and send-s>.04
    r=bg.radius_jet(q(s),2,branch).c
    def mid(x):
        lo,hi=float_bound(x);z=(lo+hi)/2
        assert max(abs(hi-z),abs(z-lo))<=5e-15
        return z
    h=Q(1,2**20)
    assert not any(qs-h<k<qs for k in angle.breaks)
    local=angle.phase(qs-h,qs)
    assert sum(map(abs,local))<Q(1,1000)
    assert sum(abs(i*v/h)for i,v in enumerate(local))<Q(1,500)
    assert mid(bg.lam)>.9999 and mid(r[0])>.3461 and r[2]==0
    for x in [phase[0],phase[1]/delta,2*phase[2]/delta**2]:
        assert abs(x-Q(float(x)))<Q(1,10**15)
    return dict(E0=float(phase[0]),E1=float(phase[1]/delta),E2=float(2*phase[2]/delta**2),
                r0=mid(r[0]),rs=mid(r[1]),rss=2*mid(r[2]),w=mid(1/(__import__('mpmath').iv.tan(bg.peak))),lam=mid(bg.lam))

def section(f,even,odd,idx,u):
    def jet(j,k):
        arr=((odd,np.cos,f[j,:32,idx]),(odd,np.sin,f[j,32:64,idx]),(even,np.cos,f[j,64:,idx]))
        return np.stack([(c*fr**k)@fn(fr[:,None]*u+k*np.pi/2) for fr,fn,c in arr],axis=1)
    q,qp,qpp,q3,q4=[jet(0,k) for k in range(5)]
    v,vp,vpp,v3=[jet(1,k) for k in range(4)]
    T,Tp,Tpp=unit2(qp,qpp,q3)
    N=np.cross(qp,v);Np=np.cross(qpp,v)+np.cross(qp,vp)
    Npp=np.cross(q3,v)+2*np.cross(qpp,vp)+np.cross(qp,vpp)
    N3=np.cross(q4,v)+3*np.cross(q3,vp)+3*np.cross(qpp,vpp)+np.cross(qp,v3)
    n,np1,npp=unit2(N,Np,Npp)
    m=np.cross(n,T);mp=np.cross(np1,T)+np.cross(n,Tp)
    mpp=np.cross(npp,T)+2*np.cross(np1,Tp)+np.cross(n,Tpp)
    J=np.cross(N,Np);Jp=np.cross(N,Npp);Jpp=np.cross(Np,Npp)+np.cross(N,N3)
    d,dp,dpp=unit2(J,Jp,Jpp)
    orient=np.sign(dot(m,d)); assert np.all(orient==orient[0]);sgn=orient[0]
    d*=sgn;dp*=sgn;dpp*=sgn
    def proj(a,b,bb):
        return (dot(d,a),dot(dp,a)+dot(d,b),dot(dpp,a)+2*dot(dp,b)+dot(d,bb))
    return q,qp,qpp,v,jet(2,0),d,dp,dpp,proj(T,Tp,Tpp),proj(m,mp,mpp)

def compute(data,m,u,idx,r):
    q,qp,qpp,vs,vss,d,dp,dpp,tjet,cjet=section(data['jets'],np.r_[0,data['even']],data['odd'],idx,u)
    t,tp,tpp=tjet;c,cp,cpp=cjet
    r0=m['r0']; strip=np.hypot(1,m['w']); R0=r0*strip; R=r*strip
    th0=u-.5*m['E0']*np.sin(2*u);ap=(1-m['E0']*np.cos(2*u))/strip
    app=2*m['E0']*np.sin(2*u)/strip
    disc=R**2-(R0*t)**2; assert min(disc)>0
    v=R0*c-np.sqrt(disc) if r!=r0 else np.zeros_like(u)
    co=(R0-c*v)/R;si=t*v/R;theta=th0+strip*np.arctan2(si,co)
    assert np.max(np.abs(co**2+si**2-1))<2e-12 and np.all(np.diff(theta)>0)
    def pair(x,y):return np.column_stack((x,y))
    dp2=pair(-cp-t*ap,tp-c*ap)
    dpp2=pair(-cpp-2*tp*ap-t*app+c*ap**2,tpp-2*cp*ap-c*app-t*ap**2)
    D=pair(-c,t)
    Pu=pair(0*u,R0*ap)+scale(dp2,v)
    Puu=pair(-R0*ap**2,R0*app)+scale(dpp2,v)
    det=Pu[:,0]*t+Pu[:,1]*c;assert np.min(det)>0
    def inv(B):return (B[:,0]*t+B[:,1]*c)/det, (Pu[:,0]*B[:,1]-Pu[:,1]*B[:,0])/det
    er=pair(co,si);et=pair(-si,co)
    Y=[scale(er,strip),scale(et,r)]
    Y2=[0*er,et,scale(er,-r/strip)]
    y=[inv(b) for b in Y]
    X=q+scale(d,v);Xu=qp+scale(dp,v);Xuu=qpp+scale(dpp,v)
    X1=[scale(Xu,ua)+scale(d,va) for ua,va in y]
    X2=[]
    for (i,j),Yab in zip([(0,0),(0,1),(1,1)],Y2):
        ua,va=y[i];ub,vb=y[j];p=ua*ub; cross=ua*vb+va*ub
        uab,vab=inv(Yab-scale(Puu,p)-scale(dp2,cross))
        X2.append(scale(Xuu,p)+scale(dp,cross)+scale(Xu,uab)+scale(d,vab))
    Xr,Xt=X1;Xrr,Xrt,Xtt=X2;normal=np.cross(Xr,Xt);normal=scale(normal,1/norm(normal))
    G=np.empty((len(u),2,2));G[:,0,0]=dot(Xr,Xr)/strip**2
    G[:,0,1]=G[:,1,0]=dot(Xr,Xt)/(r*strip);G[:,1,1]=dot(Xt,Xt)/r**2
    II=np.empty_like(G);II[:,0,0]=dot(Xrr,normal)/strip**2
    II[:,0,1]=II[:,1,0]=dot(Xrt,normal)/(r*strip);II[:,1,1]=dot(Xtt,normal)/r**2
    k=np.max(np.abs(np.linalg.eigvals(np.linalg.solve(G,II)).real))
    metric=np.max(np.abs(np.linalg.eigvalsh(G)-1))
    # Original seam native-coordinate mismatch. These coefficients define the exact C2 repair.
    seam={}
    if r==r0:
        ts=-.5*m['E1']*np.sin(2*u);tss=-.5*m['E2']*np.sin(2*u);rs=m['rs']
        dx=scale(Xr,rs)+scale(Xt,ts)-vs
        ddx=scale(Xrr,rs**2)+2*scale(Xrt,rs*ts)+scale(Xtt,ts**2)+scale(Xr,m['rss'])+scale(Xt,tss)-vss
        seam=dict(first=dx,second=ddx)
    # θ=0 is a reflection axis. The 1e-16 local phase at the axis is binary roundoff.
    assert abs(theta[0])<1e-13
    theta[0]=0.
    vals={}
    for key,value in zip(['F','Fr','Ftheta','Frr','Frtheta','Fthetatheta'],[X,Xr,Xt,Xrr,Xrt,Xtt]):
        vals[key]=CubicSpline(np.r_[theta,2*np.pi],np.vstack([value,value[0]]),axis=0,bc_type='periodic')(u)
    return vals,seam,dict(metric_sample=float(metric),principal_curvature_sample=float(k),jacobian_min=float(min(det)),projected_radius_min=float(min(norm(X[:,:2]))),z_range=[float(X[:,2].min()),float(X[:,2].max())])

def main():
    a=argparse.ArgumentParser(description=__doc__)
    for k in ['tensor','fixed','scripts','output']:a.add_argument('--'+k,type=Path,required=True)
    a.add_argument('--N',type=int,default=4096);a.add_argument('--radii',type=float,nargs='+',default=[.24,.22,.21])
    args=a.parse_args(); output=args.output;output.mkdir(exist_ok=True,parents=True)
    digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    assert digest(args.tensor)==TENSOR and digest(args.fixed)==FIXED
    old=json.load(gzip.open(args.fixed,'rt'));u=2*np.pi*np.arange(args.N)/args.N
    with np.load(args.tensor) as data:
        idx=1591;s=float(data['knots'][idx]);m=physical_material(old,s,float(data['knots'][-1]),args.scripts)
        info=dict(material=m,native_s=s,index=idx,N=args.N,fixed_sha256=digest(args.fixed),tensor_sha256=TENSOR,sections={})
        for r in [m['r0']]+args.radii:
            vals,seam,stats=compute(data,m,u,idx,r)
            suffix='seam' if seam else str(r).replace('.','p')
            dst=output/f'cauchy-{suffix}.npz'
            np.savez_compressed(dst,theta=u,**vals,**{'seam_'+k:v for k,v in seam.items()})
            report=dict(**stats,cartesian_npz_sha256=digest(dst),r=r)
            for k,val in vals.items():
                c=np.fft.rfft(val[:,2])/args.N
                sine=k in ['Ftheta','Frtheta']
                coeff=-c[2:49:2].imag if sine else c[2:49:2].real
                report[k+'_z_24']=list(map(float,2*coeff))
                report[k+'_z_mean']=float(c[0].real)
                report[k+'_z_high_l1_sample']=float(2*abs(c[50:-1]).sum()+abs(c[-1]))
                report[k+'_z_symmetry_roundoff']=float(2*max(abs(c.imag if k not in ['Ftheta','Frtheta'] else c[1:].real)))
            if seam:
                report['seam_jet_correction_linf']={k:float(norm(v).max()) for k,v in seam.items()}
            report['worker_H']=[-v for v in report['F_z_24']]
            report['worker_Hr']=[-v for v in report['Fr_z_24']]
            report['worker_Hrr']=[-v for v in report['Frr_z_24']]
            report['worker_mean_slope']=-report['Fr_z_mean']
            report['worker_mean_second']=-report['Frr_z_mean']
            (output/f'H-{suffix}.json').write_text(json.dumps(report['worker_H'])+'\n')
            info['sections'][suffix]=report
        (output/'cauchy.json').write_text(json.dumps(info,indent=2)+'\n')
if __name__=='__main__':main()
