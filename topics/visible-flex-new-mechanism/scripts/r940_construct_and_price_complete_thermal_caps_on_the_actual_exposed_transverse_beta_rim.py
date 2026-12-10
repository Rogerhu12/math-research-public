"""Construct and independently price complete finite support caps on the actual swept parabolic rim. The continuum proof concerns the true Cauchy data, not these finite meshes."""
import sys,json,hashlib
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline,make_interp_spline
from scipy.special import betainc
from scipy.integrate import cumulative_simpson
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
def dot(a,b):return np.einsum('...i,...i->...',a,b)
def unit(v):return v/np.linalg.norm(v,axis=-1)[...,None]
def jets(v,d,h):
    mag=np.linalg.norm(v,axis=1);u=v/mag[:,None];a=dot(u,d);b=(dot(d,d)-a*a)/mag+dot(u,h)
    du=(d-a[:,None]*u)/mag[:,None];return u,du,(h-b[:,None]*u-2*a[:,None]*du)/mag[:,None]
def step(x):
    t=np.clip(x,0,1);return t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2
class Rim:
    def __init__(self,data,res=1536):
        a=data['rim_sample'];M=a.shape[1];off=float(data['offset']);d=data['waist_constants'][-1];g=np.linspace(0,2*np.pi,8*M+1);si=np.sin(g);x=np.arcsin(abs(np.cos(g)));q=np.clip((x-.205)/.04,0,1);S=q**4*(35-84*q+70*q*q-20*q**3);rho=.315+d*(1+(betainc(55,5,si*si)-1)*S);u=cumulative_simpson(rho,x=g,initial=0);self.period=u[-1]
        raw=np.interp((np.arange(M)+off)*2*np.pi/M,g,u)*2*np.pi/self.period
        N=unit(np.cross(a[1],a[2]));field=np.c_[a[0],N];p=CubicSpline(np.r_[raw,raw[0]+2*np.pi],np.vstack([field,field[0]]),axis=0,bc_type='periodic')
        self.U=np.arange(res)*2*np.pi/res;rv=p((self.U-raw[0])%(2*np.pi)+raw[0]);self.f=make_interp_spline(np.r_[self.U,2*np.pi],np.vstack([rv,rv[0]]),k=5,bc_type='periodic',axis=0)
        self.B=.296;X,N,T,V,E,Ep,Epp,Np=self.data(self.U);az=np.unwrap(np.arctan2(N[:,1],N[:,0]));lat=np.arcsin(N[:,2]);self.az=az[0]
        assert np.min(np.diff(az))>0
        kk=dot(Np,T)/np.linalg.norm(self.f(self.U,1)[:,:3],axis=1);m=dot(Np,V)/np.linalg.norm(self.f(self.U,1)[:,:3],axis=1);shape=(2*np.sqrt(2)/3)*np.sqrt(kk/8192)*(1+(m/kk)**2)**.75
        def phase_table(y):return CubicSpline(np.r_[az,az[0]+2*np.pi],np.r_[y,y[0]],bc_type='periodic')
        self.lat=phase_table(lat);self.c=phase_table(shape);self.default_c=np.mean(shape);self.contacts=E;self.center=E.mean(axis=0)
    def data(self,s):
        s=np.asarray(s)%(2*np.pi);val=self.f(s);v=self.f(s,1);w=self.f(s,2);vv=self.f(s,3);X=val[:,:3];D=v[:,:3];W=w[:,:3];T,Tp,Tpp=jets(D,W,vv[:,:3])
        n=val[:,3:];np_=v[:,3:];npp=w[:,3:];alpha=dot(n,T);ap=dot(np_,T)+dot(n,Tp);app=dot(npp,T)+2*dot(np_,Tp)+dot(n,Tpp)
        N,Np,Npp=jets(n-alpha[:,None]*T,np_-ap[:,None]*T-alpha[:,None]*Tp,npp-app[:,None]*T-2*ap[:,None]*Tp-alpha[:,None]*Tpp)
        V=np.cross(N,T);return X,N,T,V,X-self.B*N,D-self.B*Np,W-self.B*Npp,Np
class Cap:
    def __init__(self,r,params):
        self.r=r;self.z,self.ax,self.ay,self.az,self.tau,self.alpha,self.blend=params
        self.C=r.contacts[::3];self.axes=np.array([self.ax,self.ay,self.az]);self.ro=np.array([0,0,self.z]);self._low=1e9
        X,N,*_=r.data(r.U);hr=dot(N,r.contacts)
        self.margin=float((hr-(N@self.ro+np.linalg.norm(self.axes*N,axis=1))).min())
    def point(self,phi,lat):
        flat=phi.shape;phi=np.ravel(phi);lat=np.ravel(lat);out=[];info=[];r=self.r
        for lo in range(0,len(phi),700):
            p=phi[lo:lo+700];b=lat[lo:lo+700];cb=np.cos(b);sb=np.sin(b);n=np.c_[np.cos(p)*cb,np.sin(p)*cb,sb];E=np.c_[-np.sin(p),np.cos(p),0*p];V=np.c_[-np.cos(p)*sb,-np.sin(p)*sb,cb]
            pp=(p-r.az)%(2*np.pi)+r.az;b0=r.lat(pp);bp=r.lat(pp,1);bpp=r.lat(pp,2);v=bp/np.cos(b0);sc=np.hypot(1,v);vp=(bpp+bp*bp*np.tan(b0))/np.cos(b0);scp=v*vp/sc
            x=(b-b0)/sc;xp=-bp/sc-x*scp/sc;xb=1/sc;eps=1e-9
            # Smooth scalar temperature rises strictly north of the entire true rim. Convex support uses unnormalized positive weights.
            q=np.maximum(sb+.02,0);temp=self.tau+self.alpha*q**3;gt=(3*self.alpha*q*q*cb)[:,None]*V
            sh=n@self.C.T;nd=n*self.axes;de=np.linalg.norm(nd,axis=1);hs=n@self.ro+de
            vals=np.column_stack([sh,hs]);mx=vals.max(axis=1);wt=np.exp((vals-mx[:,None])/temp[:,None]);tot=wt.sum(axis=1);wt/=tot[:,None];hsmooth=mx+temp*np.log(tot)
            Xsoft=wt[:,:-1]@self.C+wt[:,-1,None]*(self.ro+n*self.axes**2/de[:,None])
            H=np.log(tot)+np.sum(wt*(mx[:,None]-vals),axis=1)/temp;Xsoft+=H[:,None]*(temp[:,None]*n+gt)
            cut,cp=step((x-.012)/self.blend);dcut=cp/self.blend
            Xs=Xsoft.copy();active=cut<1
            if np.any(active):
                ii=np.flatnonzero(active);nn=n[ii];own=np.argmax(sh[ii],axis=1);s=r.U[::3][own].copy();limit=10*2*np.pi/len(r.U)
                for _ in range(6):
                    _,_,_,_,h,hp,hpp,_=r.data(s);d1=dot(hp,nn);d2=dot(hpp,nn);valid=d2< -1e-10
                    s-=np.where(valid,np.clip(d1/np.minimum(d2,-1e-10),-limit,limit),0)
                _,_,_,_,h,hp,hpp,_=r.data(s);hh=dot(nn,h);self._low=min(self._low,float((-dot(hpp,nn)).min()))
                gx=xp[ii,None]*E[ii]/cb[ii,None]+xb[ii,None]*V[ii]
                Xs[ii]=(1-cut[ii,None])*h+cut[ii,None]*Xsoft[ii]+((hsmooth[ii]-hh)*dcut[ii])[:,None]*gx
            # A positive convex t^(3/2) layer with bounded slope on the rest of the disk.
            sx=np.clip((x-.2)/.25,0,1);st,ds=step(sx);P=sx-2.5*sx**4+3*sx**5-sx**6
            t=np.where(x<.2,np.maximum(0,x),np.where(x>.45,.325,.2+.25*P));tp=np.where(x<0,0,np.where(x<.2,1,1-st))
            z=np.maximum(t,0);sig=.0004;gr=1.5*np.sqrt(sig*z/(z+sig));pv=1.5*np.sqrt(sig)*(np.sqrt(z*(z+sig))-sig*np.arcsinh(np.sqrt(z/sig)))
            scl,ds=step((x-.12)/.27);c0=r.c(pp);c=(1-scl)*c0+scl*r.default_c;cx=(r.default_c-c0)*ds/.27
            ux=(c*gr*tp+pv*cx);az=(ux*xp+pv*(1-scl)*r.c(pp,1));az=np.divide(az,cb,where=abs(cb)>1e-8,out=np.zeros_like(az))
            final=r.B*n+Xs+(c*pv)[:,None]*n+az[:,None]*E+(ux*xb)[:,None]*V
            out.append(final);info.append(n)
        return np.vstack(out).reshape((*flat,3)),np.vstack(info).reshape((*flat,3))
    def mesh(self,na,nr):
        r=self.r;s=2*np.pi*np.arange(na)/na;X,N,*_=r.data(s);ph=np.arctan2(N[:,1],N[:,0]);lat0=np.arcsin(N[:,2]);z=np.arange(nr)/nr
        # y is regular at the parabolic rim. A single pole closes the physical mesh.
        z=z*z*(2-z);az=np.broadcast_to(ph,(nr,na));lat=lat0[None,:]+z[:,None]*(np.pi/2-lat0)[None,:];P,n=self.point(az,lat);bd=float(np.linalg.norm(P[0]-X,axis=1).max())
        pole,npole=self.point(np.zeros(1),np.array([np.pi/2]));cloud=np.vstack([P.reshape(-1,3),pole]);norms=np.vstack([n.reshape(-1,3),npole])
        i=np.arange((nr-1)*na).reshape(-1,na);j=np.roll(i,-1,axis=1)
        mesh=np.vstack([np.stack([i,j,i+na],axis=-1).reshape(-1,3),np.stack([j,j+na,i+na],axis=-1).reshape(-1,3),np.c_[np.arange(na)+(nr-1)*na,np.roll(np.arange(na),-1)+(nr-1)*na,np.full(na,nr*na)]])
        return s,cloud,norms,mesh,bd
def price(world,nr,na):
    s,X,N,tri,edge_err=world.mesh(na,nr);a,b,c=X[tri[:,0]],X[tri[:,1]],X[tri[:,2]];normal=np.cross(b-a,c-a);area=np.linalg.norm(normal,axis=1);sign=dot(normal,N[tri[:,0]])/area
    cot=np.stack([dot(b-a,c-a),dot(c-b,a-b),dot(a-c,b-c)],axis=1)/(2*area[:,None]);ii=[];jj=[];vv=[]
    for k in range(3):
        i,j=tri[:,(k+1)%3],tri[:,(k+2)%3];w=cot[:,k]
        ii.extend([i,j,i,j]);jj.extend([i,j,j,i]);vv.extend([w,w,-w,-w])
    M=coo_matrix((np.concatenate(vv),(np.concatenate(ii),np.concatenate(jj))),shape=(len(X),len(X))).tocsr();freq=np.arange(1,7)
    rhs=np.column_stack([g(q*s)/np.sqrt(q*np.pi) for q in freq for g in (np.cos,np.sin)]);U=np.empty((len(X),rhs.shape[1]));U[:na]=rhs
    U[na:]=splu(M[na:,na:].tocsc()).solve(-M[na:,:na]@rhs);energy=U.T@(M@U);eig=np.linalg.eigvalsh(energy)
    A=X[:-1].reshape(nr,na,3);Fu=(np.roll(A,-1,axis=1)-np.roll(A,1,axis=1))*na/(4*np.pi);Fr=np.gradient(A,1/nr,axis=0,edge_order=2)
    G=np.stack([np.stack([dot(Fr,Fr),dot(Fr,Fu)],-1),np.stack([dot(Fr,Fu),dot(Fu,Fu)],-1)],-2)[1:];H=np.mean(G,axis=1);C=np.linalg.inv(np.linalg.cholesky(H))[:,None];ee=np.linalg.eigvalsh(C@G@C.swapaxes(-1,-2))
    return dict(az=na,rad=nr,normal_positive_fraction=float(np.mean(sign>0)),min_normal_dot=float(np.min(sign)),rim_position_error=edge_err,first_two=energy[:2,:2].tolist(),full_DtN_min=float(eig.min()),full_DtN_max=float(eig.max()),max_abs_DtN_log=float(np.max(abs(np.log(eig)))),angular_mean_G_peak=float(abs(ee-1).max()),min_rim_contact_hessian=world._low,world_max_radius=float(np.linalg.norm(X,axis=1).max()),triangle_area=float(area.sum()/2)),X,tri,energy
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True);f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha256'];r=Rim(np.load(f));scores=[];bank=[]
    for z,ax,ay,az in cfg['donors']:
        for tau,al,blend in cfg['temperatures']:
            pars=[z,ax,ay,az,tau,al,blend];w=Cap(r,pars)
            if w.margin<.001:continue
            report,X,tri,en=price(w,32,96);row=dict(params=pars,donor_rim_margin=w.margin,**report);scores.append(row);bank.append((row['max_abs_DtN_log']+20*max(0,1-row['normal_positive_fraction']),pars));print(json.dumps(row),flush=True)
    assert bank;best=min(bank)[1];records=[]
    for nr,na in cfg['verify']:
        w=Cap(r,best);re,X,tri,en=price(w,nr,na);records.append(re);print(json.dumps(dict(actual_selected=True,params=best,**re)),flush=True)
    dest=out/'whole-new-swept-rim-thermal-convex-cap-and-boundary-energy.npz';np.savez_compressed(dest,position=X,triangles=tri,energy=en,parameters=best,waist_period=r.period,source_member=cfg['sha256'])
    print(json.dumps(dict(member=hashlib.sha256(dest.read_bytes()).hexdigest(),qualified_seed_count=len(bank),best=best)),flush=True);(out/'whole-cap-energy-and-physical-seed-comparisons.json').write_text(json.dumps(dict(trials=scores,independent=records)))
if __name__=='__main__':main()
