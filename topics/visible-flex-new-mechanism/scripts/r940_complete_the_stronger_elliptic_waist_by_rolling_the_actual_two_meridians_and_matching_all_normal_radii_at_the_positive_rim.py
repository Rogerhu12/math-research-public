"""One smooth support cap from the true positive exit and meridian center samples. Price its full two-jet in normal coordinates, preserving every actual terminal radius."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.special import logsumexp
from r940_fill_all_angles_of_the_stronger_elliptic_cap_from_both_physical_meridians_and_the_complete_terminal_two_jet import Whole,Jet,S

def root(x):
    v=x.a[0];return x.comp(np.sqrt(v),.5/np.sqrt(v),-.25/v**1.5)
def inv(x):
    v=x.a[0];return x.comp(1/v,-1/v**2,2/v**3)
def dot(a,b):return sum(v*w for v,w in zip(a,b))
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def val(a):return np.stack([v.a[0] for v in a],axis=-1)
def sphere(u,l):
    c=np.cos(l);s=np.sin(l);x=np.cos(u);y=np.sin(u)
    return np.stack((x*c,y*c,s),1),np.stack((-y,x,0*c),1),np.stack((-x*s,-y*s,c),1)
def step(x):
    t=np.clip(x,0,1);inside=(x>0)&(x<1)
    return S(t),inside*(30*t*t*(1-t)**2),inside*(60*t*(1-t)*(1-2*t))
def const_correct(y,delta,taper=.45):
    t=np.clip(y/delta,0,1);base=delta**2*(t*t/2-t**5/2+t**6/2-t**7/7);d=delta*(t-2.5*t**4+3*t**5-t**6);dd=1-S(t)
    base+=np.maximum(y-delta,0)*delta/2
    neg=y<0;base=np.where(neg,.5*y*y,base);d=np.where(neg,y,d);dd=np.where(neg,1,dd)
    v,v1,v2=step((y-.15)/(taper-.15));v1/=(taper-.15);v2/=(taper-.15)**2
    return base*(1-v),d*(1-v)-base*v1,dd*(1-v)-2*d*v1-base*v2
def vecdot(a,b):return np.sum(a*b,axis=-1)
class Support:
    def __init__(self,data,rbase,temp,width,delta,spacing):
        self.w=Whole(data);self.r=rbase;self.temp=temp;self.width=width;self.delta=delta
        n=len(self.w.fields[0]);th=np.arange(n+1)*2*np.pi/n
        self.co=[make_interp_spline(th,np.concatenate((v,v[:1])),k=7,bc_type='periodic') for v in self.w.fields]
        g=self.edge(th[:-1]);az=np.unwrap(np.angle(g['N'][:,0]+1j*g['N'][:,1]));self.az=np.r_[az,az[0]+2*np.pi];self.th=th
        assert np.diff(self.az).min()>0
        D=[g['Y'][::spacing]]
        axis_r=[]
        for i,a in enumerate(self.w.axes):
            s=np.unique(np.r_[np.linspace(.001,1,241),a.table[1:,2]/a.length]);s=np.clip(s,0,1);s=np.unique(s)
            X,Z=a.eval(s);rx,z=X.a[0][:,0],Z.a[0][:,0];normalR=Z.a[1][:,0]/a.length;normalZ=-X.a[1][:,0]/a.length
            cr=rx-rbase*normalR;cz=z-rbase*normalZ
            for sign in [-1,1]:
                dd=np.zeros((len(cr),3));dd[:,i]=sign*cr;dd[:,2]=cz;D.append(dd)
            axis_r.append(float(np.hypot(cr,cz).max()+rbase))
        self.donors=np.concatenate(D);self.outer=float(np.linalg.norm(self.donors,axis=1).max()+rbase);self.axis_r=axis_r
        self.ge0=dict(min_lon_slope=float(g['pu'].min()),min_Qtarget=float(np.linalg.eigvalsh(g['R']).min()),min_extra=float(g['kap'][:,0].min()),max_extra=float(g['kap'][:,0].max()))
        # Axis generators are priced independently against every actual marked support plane.
        gaps=np.min(vecdot(g['Y'],g['N'])[:,None]-g['N']@self.donors.T,axis=0)
        self.ge0['largest_generator_overrun']=float(-gaps.min())
    def edge(self,u):
        def jrow(co,d):
            q=[co(u,k) for k in range(d,d+3)];return [Jet(x,t=y,tt=z) for x,y,z in zip(*(a.T for a in q))]
        X=jrow(self.co[0],0);P=jrow(self.co[0],1);A=jrow(self.co[0],2);V=jrow(self.co[1],0);Vu=jrow(self.co[1],1);W=jrow(self.co[2],0)
        C=cross(P,V);D=root(dot(C,C));N=[v*inv(D) for v in C]
        Cp=[a+b for a,b in zip(cross(A,V),cross(P,Vu))];pr=dot(N,Cp);Nu=[(a-pr*b)*inv(D) for a,b in zip(Cp,N)]
        Y=[a-self.r*b for a,b in zip(X,N)];Yp=[a-self.r*b for a,b in zip(P,Nu)]
        c=root(1-N[2]**2);e=[-N[0]*N[2]*inv(c),-N[1]*N[2]*inv(c),c]
        ee=[-N[1]*inv(c),N[0]*inv(c),Jet(np.zeros_like(u))]
        a=-dot(A,N);b=-dot(Vu,N);d=-dot(W,N);di=inv(a*d-b*b)
        def Rv(v,w):
            p,q=dot(P,v),dot(V,v);h,k=dot(P,w),dot(V,w)
            return (d*p*h-b*(p*k+q*h)+a*q*k)*di
        R=Rv(e,e);K=R-self.r-dot(Yp,e)**2*inv(dot(Yp,Nu))
        nv=val(N);Az=np.angle(nv[:,0]+1j*nv[:,1]);C=np.hypot(nv[:,0],nv[:,1]);h=N[0];g=N[1]
        jj=(h.a[2]+1j*g.a[2])/(h.a[0]+1j*g.a[0]);pp=jj.imag
        p2=((h.a[5]+1j*g.a[5])/(h.a[0]+1j*g.a[0])-jj**2).imag
        nz=N[2];l=nz.comp(np.arcsin(nz.a[0]),1/C,nz.a[0]/C**3)
        def cv(v):return np.stack((v.a[0],v.a[2]/pp,(v.a[5]-v.a[2]*p2/pp)/pp**2),1)
        return dict(X=val(X),N=nv,Nu=val(Nu),Y=val(Y),Yu=val(Yp),Yuu=np.stack([j.a[5] for j in Y],1),az=Az,pu=pp,b=cv(l),kap=cv(K),R=np.stack((Rv(ee,ee).a[0],Rv(ee,e).a[0],Rv(ee,e).a[0],R.a[0]),axis=1).reshape(-1,2,2))
    def centers(self,u):
        fx,fv,_=self.co;X,P,A,J=[fx(u,k) for k in range(4)];V,V1,V2=[fv(u,k) for k in range(3)]
        C=np.cross(P,V);s=np.linalg.norm(C,axis=1);N=C/s[:,None]
        C1=np.cross(A,V)+np.cross(P,V1);C2=np.cross(J,V)+2*np.cross(A,V1)+np.cross(P,V2)
        s1=vecdot(N,C1);N1=(C1-N*s1[:,None])/s[:,None];s2=vecdot(N1,C1)+vecdot(N,C2)
        N2=(C2-N*s2[:,None]-2*N1*s1[:,None])/s[:,None]
        return X-self.r*N,P-self.r*N1,A-self.r*N2
    def rim(self,phi):
        q=(phi-self.az[0])%(2*np.pi)+self.az[0]
        u=np.interp(q,self.az,self.th)
        for _ in range(2):
            e=self.edge(u);u-=np.angle(np.exp(1j*(e['az']-q)))/e['pu']
        return u,self.edge(u)
    def thermal(self,n,e,v):
        ans=[]
        for j in range(0,len(n),512):
            N=n[j:j+512];E=e[j:j+512];V=v[j:j+512];P=self.donors;z=N@P.T;tz=z/self.temp
            l=logsumexp(tz,axis=1);w=np.exp(tz-l[:,None]);mu=w@P;h=self.r+self.temp*(l-np.log(len(P)));a=h-vecdot(mu,N)
            eu=E@P.T;ev=V@P.T;u=(w*eu).sum(axis=1);v0=(w*ev).sum(axis=1);eu-=u[:,None];ev-=v0[:,None]
            ans.append(np.stack((h,u,v0,a+(w*eu**2).sum(1)/self.temp,(w*eu*ev).sum(1)/self.temp,a+(w*ev**2).sum(1)/self.temp),1))
        return np.vstack(ans)
    def normal_map(self,phi,lat,ub=None,edge=None):
        if ub is None:ub,edge=self.rim(phi)
        n,e,v=sphere(phi,lat);h=self.thermal(n,e,v);b,bp,bpp=edge['b'].T;K,kp,kpp=edge['kap'].T;y=lat-b;c=np.cos(lat);t=np.tan(lat)
        m=y<self.width;lo=np.where(m)[0];cost=0.
        if len(lo):
            U=ub[m].copy();nn=n[m]
            for _ in range(6):
                _,yp,ypp=self.centers(U);de=vecdot(ypp,nn);U-=np.clip(vecdot(yp,nn)/de,-.07,.07)
            Y,yp,ypp=self.centers(U);den=-vecdot(ypp,nn);a=vecdot(yp,e[m]);d=vecdot(yp,v[m])
            assert den.min()>0
            loc=np.stack((self.r+vecdot(Y,nn),vecdot(Y,e[m]),vecdot(Y,v[m]),self.r+a*a/den,a*d/den,self.r+d*d/den),1)
            cost=float(np.abs(vecdot(yp,nn)).max())
            ss,ds,dds=step((y[m]-.3*self.width)/(.7*self.width));ds/=(.7*self.width);dds/=(.7*self.width)**2
            yu=-bp[m]/c[m];hxx=-bpp[m]/c[m]**2-t[m];hxy=-bp[m]*t[m]/c[m]
            diff=h[m]-loc;res=loc+ss[:,None]*diff;dv=diff[:,0];du=diff[:,1];dl=diff[:,2]
            res[:,1]+=ds*yu*dv;res[:,2]+=ds*dv
            res[:,3]+=(dds*yu**2+ds*hxx)*dv+2*ds*yu*du
            res[:,4]+=(dds*yu+ds*hxy)*dv+ds*(yu*dl+du)
            res[:,5]+=dds*dv+2*ds*dl
            h[m]=res
        m=y<.45
        if np.any(m):
            yy=y[m];a=K[m];d1=kp[m]/c[m];d2=kpp[m]/c[m]**2;d12=d1*t[m]
            yu=-bp[m]/c[m];yu2=-bpp[m]/c[m]**2-t[m];ym=-bp[m]*t[m]/c[m]
            f,fp,fpp=const_correct(yy,self.delta);h[m,0]+=a*f
            h[m,1]+=d1*f+a*fp*yu;h[m,2]+=a*fp
            h[m,3]+=a*(f+fpp*yu**2+fp*yu2)+2*d1*fp*yu+f*d2
            h[m,4]+=a*(fpp*yu+fp*ym)+d1*fp+f*d12
            h[m,5]+=a*(f+fpp)
        X=h[:,0,None]*n+h[:,1,None]*e+h[:,2,None]*v
        return X,h,n,e,v,cost
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);rows=[]
    files={hashlib.sha256(f.read_bytes()).hexdigest():f for f in inp.rglob('*.npz')}
    for member in cfg['members']:
        data=np.load(files[member])
        for r,temp,width,delta in cfg['profiles']:
            sup=Support(data,r,temp,width,delta,cfg['spacing']);allstats=[]
            for n,off in cfg['grids']:
                phi=(np.arange(n)+off)*2*np.pi/n;u,edge=sup.rim(phi);b=edge['b'][:,0];stats=[];maxseam=0.;worst=[1e9,None];maxpos=0.
                paths=np.unique(np.r_[np.linspace(0,1,63),.0000001,.000001,.00001,.0001,.001,.002,.004,.01,.02,.03,.04,.05,.07,.08,.095,.12,.145,.18,.22,.26])
                for s in paths:
                    lat=b+(np.pi/2-1e-4-b)*s
                    X,h,N,E,V,err=sup.normal_map(phi,lat,u,edge)
                    R=np.stack((h[:,3],h[:,4],h[:,4],h[:,5]),axis=1).reshape(-1,2,2)
                    eig=np.linalg.eigvalsh(R);k=int(np.argmin(eig[:,0]))
                    if eig[k,0]<worst[0]:worst=[eig[k,0],[float(s),float(phi[k]),int(k)]]
                    maxpos=max(maxpos,float(np.linalg.norm(X,axis=1).max()))
                    if s==0:maxseam=float(np.max(abs(R-edge['R'])));seampos=float(np.linalg.norm(X-edge['X'],axis=1).max())
                    stats.append([s,float(eig[:,0].min()),float(eig[:,1].max()),float(h[:,0].min()),err])
                A=np.array(stats);allstats.append(dict(n=n,off=off,min_radius=worst,max_radius=float(A[:,2].max()),min_support=float(A[:,3].min()),diameter=2*maxpos,seam_radius_residual=maxseam,seam_position_residual=seampos,owner_stationarity=float(A[:,4].max())))
            row=dict(member=member,profile=[r,temp,width,delta],contact=sup.ge0,axis_outer=sup.axis_r,outer=sup.outer,exact_thermal_radius_floor=r-temp*np.log(len(sup.donors)),prices=allstats)
            rows.append(row);print(json.dumps(row),flush=True)
    (out/'single-complete-rolling-elliptic-positive-caps.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
