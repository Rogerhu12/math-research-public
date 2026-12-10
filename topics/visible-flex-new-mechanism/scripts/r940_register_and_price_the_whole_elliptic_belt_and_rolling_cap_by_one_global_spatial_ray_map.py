"""Use one ray map across the matched physical waist, polynomial belt and positive support cap. Price the cap only where its true inverse converges."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.special import ellipe,ellipeinc
from r940_match_the_actual_two_full_convex_meridian_lengths_by_global_support_controls_on_the_new_reflected_elliptic_cap import Projected,Controls
from r940_fill_all_angles_of_the_stronger_elliptic_cap_from_both_physical_meridians_and_the_complete_terminal_two_jet import Jet,S
from r940_complete_the_stronger_elliptic_waist_by_rolling_the_actual_two_meridians_and_matching_all_normal_radii_at_the_positive_rim import sphere,vecdot
def unit(a):return a/np.linalg.norm(a,axis=1)[:,None]
def ar(u):
    a=.29*3.65;b=.29*.6;c=.29*1.04;m=1-(b/a)**2;P=4*a*ellipe(m)+2*np.pi*c
    t=np.mod(u,2*np.pi);co=np.cos(t);sn=np.sin(t);v=np.hypot(a*sn,b*co)
    ang=np.mod(np.arctan2(a*sn,b*co),2*np.pi)
    s=a*(ellipeinc(t+np.pi/2,m)-ellipe(m))+c*ang;sp=v+c*a*b/v**2
    return s*2*np.pi/P,sp*2*np.pi/P,(a*a-b*b)*co*sn/v*(1-2*c*a*b/v**3)*2*np.pi/P
def invU(u):
    q=np.arange(2049)*2*np.pi/2048;v=ar(q)[0];v[-1]=2*np.pi
    th=np.interp(u,v,q)
    for _ in range(3):
        val,d,dd=ar(th);th-=np.angle(np.exp(1j*(val-u)))/d
    v,d,dd=ar(th);return th,d,dd
def waist(th):
    a=.29*3.65;b=.29*.6;c=.29*1.04;cs=th.cs();sn=th.sn();v=a*a*sn**2+b*b*cs**2
    iv=v.comp(v.a[0]**-.5,-.5*v.a[0]**-1.5,.75*v.a[0]**-2.5)
    N=[b*cs*iv,a*sn*iv,Jet(np.zeros_like(th.a[0]))]
    return [a*cs+c*N[0],b*sn+c*N[1],Jet(np.zeros_like(th.a[0]))],N,(v*iv*v)*(1/(a*b))+c
def ray_chart(s,u,mode):
    th,p,p2=invU(u);Q=Jet(th,t=1/p,tt=-p2/p**3);X,_,_=waist(Q);z,z1,z2=[X[0].a[k]+1j*X[1].a[k] for k in [0,2,5]]
    ang=u+np.angle(np.exp(1j*(np.angle(z)-u)));s0=Jet(np.full_like(u,s),s=1);u0=Jet(u,t=1)
    ph=Jet(ang,t=(z1/z).imag,tt=(z2/z-(z1/z)**2).imag);f=S(s0) if mode else Jet(0.)
    ph=ph+(u0-ph)*f;lat=s0*(np.pi/2);cs,sn=ph.cs(),ph.sn();co=lat.cs();vv=[cs*co,sn*co,lat.sn()]
    return ph.a[0],lat.a[0],np.stack([np.stack([np.broadcast_to(x.a[k],u.shape) for x in vv],axis=1) for k in range(6)])
class Complete:
    def __init__(self,data,coeff):
        self.S=Projected(data,*coeff['profile'][:4],1,*coeff['profile'][4:]);self.C=Controls(int(coeff['radial']),int(coeff['modes']));self.coef=coeff['coefficients'].copy()
        self.P=self.S.w.par;self.l=self.S.w.l;self.N=len(self.S.w.fields[0])
        theta=np.arange(self.N+1)*2*np.pi/self.N;X=self.S.co[0](theta);p=np.unwrap(np.angle(X[:,0]+1j*X[:,1]));self.th=theta;self.azi=p
        self.latnormal=np.arcsin(unit(np.cross(self.S.co[0](theta,1),self.S.co[1](theta)))[:,2])
        assert np.diff(self.azi).min()>0
    def rimray(self,phi):
        phi=(phi-self.azi[0])%(2*np.pi)+self.azi[0];th=np.interp(phi,self.azi,self.th)
        for _ in range(2):
            X=self.S.co[0](th);U=self.S.co[0](th,1);z=X[:,0]+1j*X[:,1]
            th-=np.angle(z*np.exp(-1j*phi))/((U[:,0]+1j*U[:,1])/z).imag
        X=self.S.co[0](th);N=unit(np.cross(self.S.co[0](th,1),self.S.co[1](th)));b=np.arctan2(X[:,2],np.linalg.norm(X[:,:2],axis=1))
        return th,b,N
    def support(self,n):
        ph=np.arctan2(n[:,1],n[:,0]);l=np.arctan2(n[:,2],np.hypot(n[:,0],n[:,1]));ub,edge=self.S.rim(ph)
        X,h,N,E,V,err=self.S.normal_map(ph,l,ub,edge)
        if np.any(self.coef):
            d=self.C.data(ph,l,edge)@self.coef;h+=d;X=X+d[:,0,None]*N+d[:,1,None]*E+d[:,2,None]*V
        R=np.stack((h[:,3],h[:,4],h[:,4],h[:,5]),axis=1).reshape(-1,2,2)
        return X,h[:,0],N,E,V,R
    def belt(self,s,th):
        sj=Jet(s,s=1);tj=Jet(th,t=1);W,N,k=waist(tj);F,A,V=[],[],[]
        for co,vs in zip(self.S.co,(F,V,A)):
            values=[co(th,d) for d in range(3)];vs.extend([Jet(x,t=y,tt=z) for x,y,z in zip(*(r.T for r in values))])
        p=int(self.P[3]);l=self.l;H=S(sj);q=1-sj;Hd=-(q-6*q**3+8*q**4-3*q**5);outs=[]
        for i,(x0,n,x,v,a) in enumerate(zip(W,N,F,V,A)):
            a0=self.P[1]*k*n;v0=float(i==2)
            x1=x0+l*v0+.5*l*l*a0+l*l/((p+1)*(p+2))*(a-a0)
            v1=l*v0+l*l*a0+l*l/(p+1)*(a-a0)
            outs.append(x0+l*v0*sj+.5*l*l*sj**2*a0+l*l/((p+1)*(p+2))*sj**(p+2)*(a-a0)+H*(x-x1)+Hd*(l*v-v1))
        return np.stack([np.stack([np.broadcast_to(x.a[j],s.shape) for x in outs],1) for j in range(6)])
    def find_belt(self,s,th,e,v):
        for _ in range(12):
            J=self.belt(s,th);X,xx,xt=J[:3];g=np.stack((vecdot(X,e),vecdot(X,v)),1)
            if np.abs(g).max()<2e-12:break
            jac=np.stack((vecdot(xx,e),vecdot(xt,e),vecdot(xx,v),vecdot(xt,v)),1).reshape(-1,2,2)
            d=np.linalg.solve(jac,g[:,:,None])[:,:,0];s-=np.clip(d[:,0],-.22,.22);th-=np.clip(d[:,1],-.15,.15)
        J=self.belt(s,th);X,fs,ft,fss,fst,ftt=J;N=unit(np.cross(ft,fs));res=np.hypot(vecdot(X,e),vecdot(X,v))
        I=np.stack((vecdot(fs,fs),vecdot(fs,ft),vecdot(fs,ft),vecdot(ft,ft)),1).reshape(-1,2,2)
        II=-np.stack((vecdot(fss,N),vecdot(fst,N),vecdot(fst,N),vecdot(ftt,N)),1).reshape(-1,2,2)
        eig=np.linalg.eigvals(np.linalg.solve(I,II)).real
        return X,N,eig,res
    def find_cap(self,ray,e,v,normal,steps):
        p=np.stack((vecdot(normal,e),vecdot(normal,v)),axis=1)/np.maximum(.08,vecdot(normal,ray)[:,None]);done=np.zeros(len(p),bool)
        def evalp(q,ids):
            m=ray[ids]+q[:,0,None]*e[ids]+q[:,1,None]*v[ids];scale=np.linalg.norm(m,axis=1)
            X,h,N,E,V,R=self.support(m/scale[:,None]);g=np.stack((vecdot(X,e[ids]),vecdot(X,v[ids])),axis=1)
            A=np.stack((vecdot(E,e[ids]),vecdot(E,v[ids]),vecdot(V,e[ids]),vecdot(V,v[ids])),axis=1).reshape(-1,2,2)
            return scale*h,g,np.swapaxes(A,1,2)@R@A/scale[:,None,None],X,N,R
        for j in range(steps):
            ids=np.where(~done)[0]
            if len(ids)==0:break
            val,g,H,X,N,R=evalp(p[ids],ids);err=np.linalg.norm(g,axis=1);ok=err<4e-9;done[ids[ok]]=True
            H=H[~ok];val=val[~ok];g=g[~ok];ids=ids[~ok]
            if not len(ids):continue
            eig,Q=np.linalg.eigh(H);d=-np.einsum('nij,nj->ni',Q,np.einsum('nji,nj->ni',Q,g)/np.maximum(eig,.02))
            d/=np.maximum(1,np.linalg.norm(d,axis=1,keepdims=True)/.35);dg=vecdot(d,g);un=np.arange(len(ids))
            for power in range(19):
                if not len(un):break
                alpha=2.**-power;ii=ids[un];nextp=p[ii]+alpha*d[un]
                trial=np.full(len(ii),np.inf);gg=np.full((len(ii),2),np.inf)
                mm=unit(ray[ii]+nextp[:,0,None]*e[ii]+nextp[:,1,None]*v[ii]);az=np.arctan2(mm[:,1],mm[:,0])
                turn=(az-self.S.az[0])%(2*np.pi)+self.S.az[0]
                lawful=np.arcsin(mm[:,2])>=np.interp(turn,self.S.az,self.latnormal)-.0002
                if np.any(lawful):trial[lawful],gg[lawful],*_=evalp(nextp[lawful],ii[lawful])
                yes=(trial<=val[un]+1e-4*alpha*dg[un]+3e-15)|(np.linalg.norm(gg,axis=1)<1e-9)
                p[ii[yes]]=nextp[yes];un=un[~yes]
        ids=np.arange(len(p));val,g,_,X,N,R=evalp(p,ids);eig=np.linalg.eigvalsh(R)
        return X,N,1/eig,np.linalg.norm(g,axis=1)
def run(W,n,nr,off,mode,steps):
    u=(np.arange(n)+off)*2*np.pi/n;prev=np.full((n,3),np.nan);w=[];marg=[];lowest=1e99;highest=0.;closure=0;mr=0.;D=0.;pstar=1e9;maxk=0.;mxres=0.;lam=[];bad=[]
    for s in np.linspace(0,.998,nr):
        ph,l,J=ray_chart(s,u,mode);ray=J[0];_,e,v=sphere(ph,l);theta,b,n0=W.rimray(ph);at=l>b
        pos=np.empty_like(ray);nn=np.empty_like(ray);ks=np.zeros((n,2));er=np.zeros(n)
        if np.any(~at):
            ids=np.where(~at)[0];pos[ids],nn[ids],ks[ids],er[ids]=W.find_belt(np.clip(l[ids]/b[ids],0,1),theta[ids],e[ids],v[ids])
        if np.any(at):
            ids=np.where(at)[0];guess=n0[ids].copy();good=np.isfinite(prev[ids,0]);guess[good]=prev[ids[good]]
            pos[ids],nn[ids],ks[ids],er[ids]=W.find_cap(ray[ids],e[ids],v[ids],guess,steps);prev[ids]=nn[ids]
        mxres=max(mxres,float(er.max()));bad.extend([[float(s),float(u[i]),float(er[i])] for i in np.where(er>5e-7)[0]])
        rr=vecdot(pos,ray);den=vecdot(nn,ray);rs=-rr*vecdot(nn,J[1])/den;ru=-rr*vecdot(nn,J[2])/den
        F1=rs[:,None]*ray+rr[:,None]*J[1];F2=ru[:,None]*ray+rr[:,None]*J[2]
        G=np.stack((vecdot(F1,F1),vecdot(F1,F2),vecdot(F1,F2),vecdot(F2,F2)),axis=1).reshape(-1,2,2);H=G.mean(axis=0)
        A=np.linalg.inv(np.linalg.cholesky(H));ev=np.linalg.eigvalsh(A@G@A.T);lowest=min(lowest,ev[:,0].min());highest=max(highest,ev[:,1].max())
        D=max(D,2*np.linalg.norm(pos,axis=1).max());pstar=min(pstar,vecdot(pos,nn).min());maxk=max(maxk,.286*np.abs(ks).max());lam.append([float(s),float(ev[:,0].min()),float(ev[:,1].max())])
    return dict(grids=[n,nr,off],mode=mode,metric=[lowest,highest],diameter=D,minimum_support=pstar,focal=maxk,max_inverse_residual=mxres,failed_count=len(bad),worst=sorted(bad,key=lambda x:-x[2])[:6],ring_limits=lam)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    files={hashlib.sha256(f.read_bytes()).hexdigest():f for f in inp.rglob('*.npz')};rows=[]
    for m in cfg['members']:
        cn=f'physical-support-controls-for-the-complete-elliptic-meridians-{m[:8]}.npz'
        cm=next(q for q,f in files.items() if f.name==cn)
        W=Complete(np.load(files[m]),np.load(files[cm]))
        for frozen,mode,n,nr,off in cfg['tests']:
            if frozen==0:W.coef[:]=0.
            else:W.coef=np.load(files[cm])['coefficients'].copy()
            v=run(W,n,nr,off,mode,cfg['newton']);v.update(member=m,controls=frozen,control_member=cm);rows.append(v)
            print(json.dumps({k:q for k,q in v.items() if k!='ring_limits'}),flush=True)
            (out/'true-complete-ray-registered-elliptic-physical-caps.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
