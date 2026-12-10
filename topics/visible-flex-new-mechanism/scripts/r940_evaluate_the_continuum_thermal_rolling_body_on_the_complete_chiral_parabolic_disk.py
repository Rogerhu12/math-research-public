"""Evaluate one continuum, positive-temperature support on the whole chiral disk, keeping the literal smooth parabolic contact."""
import hashlib,json,math,sys
from pathlib import Path
import numpy as np
from scipy.special import betainc,beta
from scipy.interpolate import BSpline
from r940_fill_the_actual_chiral_gauss_domain_from_its_moving_spherical_contact_point_and_an_ordered_material_chart import ContactSupport,cutoff,sphere,lift,dot,TAU
from r940_raise_the_actual_inner_chiral_cap_with_a_convex_smooth_support_donor_and_restore_the_narrow_velocity_extrema import Samples,IntegralClock,Isothermal,quad

class Thermal(ContactSupport):
    def freeze(self,raw,level,peak,width):
        t=raw['knots'];k=int(raw['degree'])
        self.X=BSpline(t,raw['position_controls'],k,extrapolate='periodic');self.raw=BSpline(t,raw['raw_normal_controls'],k,extrapolate='periodic')
        normal=self.curve(self.u)[2][0];self.ph0=np.unwrap(np.arctan2(normal[:,1],normal[:,0]));self.inv0=lift(self.ph0,(self.u-self.ph0)[:,None])
        self.Y=self.center_positions(self.owner_angles);self.peak=peak;self.thermal_width=width;self.lev=level
        self.scan_u=TAU*np.arange(24576)/24576;self.scan=self.center_positions(self.scan_u)
        x,w=np.polynomial.legendre.leggauss(4 if level==0 else 8);a=t[k:-k-1];b=t[k+1:-k]
        self.QY=self.center_positions(((a[:,None]+b[:,None])/2+(b-a)[:,None]*x/2).ravel())
        self.QW=((b-a)[:,None]*w/(2*TAU)).ravel()
        hx,hw=np.polynomial.hermite.hermgauss(16 if level==0 else 32);self.hx=hx;self.hw=hw
        self.gx,self.gw=np.polynomial.legendre.leggauss(3 if level==0 else 5)
        self.diag=dict(roots=0,multiple=0,max_stationary=0.,tiny_close_scores=0,merged_direct=0,min_H=1e10)

    def mixture(self,n,e,f,T,grad,hess):
        # The continuous integral is the definition. Whole-cell Gauss weights include du/period.
        p=self.QY@n;j=p.argmax();g=(p-p[j])/T;w=self.QW*np.exp(g);Z=w.sum();w/=Z
        kl=w@g-np.log(Z);bar=w@self.QY;Y=self.QY-bar
        A=np.stack((Y@e,Y@f),axis=1)/np.sqrt(T)-(g-w@g)[:,None]*grad/np.sqrt(T)
        return bar,kl,A.T@(w[:,None]*A)

    def isolated(self,n,e,f,T,grad):
        scores=self.scan@n;loc=(scores>=np.roll(scores,1))&(scores>=np.roll(scores,-1))
        idx=np.flatnonzero(loc&(scores>=scores.max()-max(60*T,4e-7)))
        u=self.scan_u[idx].copy();step=TAU/len(self.scan_u)
        for it in range(6):
            Y,Yp,Ypp=self.centers(u);p1=Yp@n;H=-(Ypp@n)
            u+=np.clip(p1/np.maximum(H,1e-12),-step,step)
        Y,Yp,Ypp=self.centers(u);p=Y@n;H=-(Ypp@n)
        hot=(p>=p.max()-max(60*T,3e-15))&(H>0)
        if not hot.any():raise ArithmeticError('no resolved stationary maximum')
        u,Y,H,p=u[hot],Y[hot],H[hot],p[hot];self.diag['roots']+=len(p)
        self.diag['max_stationary']=max(self.diag['max_stationary'],float(abs(Yp[hot]@n).max()))
        self.diag['min_H']=min(self.diag['min_H'],float(H.min()))
        if len(p)>1:
            self.diag['multiple']+=1
            if T<1e-12 and np.ptp(p)<1e-13:self.diag['tiny_close_scores']+=1
            dist=np.abs(u[:,None]-u);dist=np.minimum(dist,TAU-dist);np.fill_diagonal(dist,np.inf)
            if np.any(dist<11*np.sqrt(T/H)[:,None]):
                self.diag['merged_direct']+=1
                return self.mixture(n,e,f,T,grad,None)
        scale=np.sqrt(2*T/H);du=scale[:,None]*self.hx;dy=np.zeros((*du.shape,3));logrel=np.zeros_like(du)
        # Integrate Y' and the twice-integrated stationary score, avoiding subtraction of order-one supports.
        for z,w in zip((1+self.gx)/2,self.gw/2):
            _,yp,ypp=self.centers((u[:,None]+du*z).ravel())
            dy+=w*du[:,:,None]*yp.reshape(*du.shape,3)
            logrel+=w*(1-z)*(du/np.sqrt(T))**2*(ypp@n).reshape(du.shape)
        j=p.argmax();total=(p-p[j])[:,None]/T+logrel
        exponent=total+self.hx*self.hx;m=exponent.max()
        w=scale[:,None]*self.hw*np.exp(exponent-m)/TAU;Z=w.sum();w/=Z
        kl=float(np.sum(w*total)-np.log(Z)-m)
        rel=dy+(Y-Y[j])[:,None,:];mean=np.sum(w[:,:,None]*rel,axis=(0,1));bar=Y[j]+mean
        tangent=np.stack(((rel-mean)@e,(rel-mean)@f),axis=2)/np.sqrt(T)-(total-np.sum(w*total))[:,:,None]*grad/np.sqrt(T)
        M=tangent.reshape(-1,2);return bar,kl,M.T@(w.reshape(-1,1)*M)

    def world(self,phi,y,bdy=None,regular=False):
        b=self.boundary(phi) if bdy is None else bdy;v=b['b']+y;n,e,f=sphere(phi,v)
        X=np.zeros_like(n);R=np.zeros_like(n);z=np.clip(y/self.thermal_width,0,1);T=self.peak*betainc(8,8,z)
        tp=self.peak*z**7*(1-z)**7/(self.thermal_width*beta(8,8))
        tpp=7*self.peak*z**6*(1-z)**6*(1-2*z)/(self.thermal_width**2*beta(8,8))
        for i in range(len(y)):
            if y[i]==0:
                Y,Yp,Ypp=self.centers(b['parameter'][i:i+1]);a=Yp[0]@e[i];c=Yp[0]@f[i];H=-(Ypp[0]@n[i])
                X[i]=Y[0]+self.r0*n[i];R[i]=[self.r0+a*a/H,a*c/H,self.r0+c*c/H];continue
            co=np.cos(v[i]);tv=np.tan(v[i]);wb=-b['bp'][i]/co
            g=tp[i]*np.array([1.,wb])
            ht=T[i]*np.eye(2)+tpp[i]*np.array([[1.,wb],[wb,wb*wb]])+tp[i]*np.array([[0.,wb*tv],[wb*tv,-b['bpp'][i]/co**2-tv]])
            if T[i]>=8e-8:bar,kl,cov=self.mixture(n[i],e[i],f[i],T[i],g,ht)
            else:bar,kl,cov=self.isolated(n[i],e[i],f[i],T[i],g)
            X[i]=bar+(self.r0-T[i]*kl)*n[i]-kl*(g[0]*e[i]+g[1]*f[i])
            Q=self.r0*np.eye(2)+cov-kl*ht;R[i]=[Q[0,0],Q[0,1],Q[1,1]]
        if not regular:
            ids=np.flatnonzero((y>0)&(y<self.width))
            if len(ids):
                j=ids;zz=y[j];co=np.cos(v[j]);tv=np.tan(v[j]);d=self.delta;w,wp,wpp=cutoff(zz,self.width)
                a,ap,app=b['C'][:,j];bp=b['bp'][j];bpp=b['bpp'][j]
                E=1.5*np.sqrt(d)*(np.sqrt(zz*(zz+d))-d*np.arcsinh(np.sqrt(zz/d)));Ep=1.5*np.sqrt(zz/(1+zz/d));Epp=.75/np.sqrt(zz)/(1+zz/d)**1.5
                h=w*E;hp=wp*E+w*Ep;hpp=wpp*E+2*wp*Ep+w*Epp
                vy=a*hp;ph=ap*h-bp*vy
                X[j]+=(a*h)[:,None]*n[j]+vy[:,None]*e[j]+(ph/co)[:,None]*f[j]
                R[j,0]+=a*(h+hpp);R[j,1]+=(ap*hp-bp*a*hpp+tv*ph)/co
                R[j,2]+=a*h+(app*h-2*bp*ap*hp+bp*bp*a*hpp-bpp*vy)/co**2-tv*vy
        return X,n,R,e,f

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    def f(n):return next(p.rglob(n))
    fn=f('complete-physical-dirichlet-cap-and-invertible-material-chart.npz');mem=np.load(fn);x=mem['x'];layers=mem['layers']
    rawfile=f('true-horizontal-maximum-test-binary-spline-input.npz');assert hashlib.sha256(rawfile.read_bytes()).hexdigest()=='0975d1ef696d58a6f07664f08fea363ef5600ac3f6b801fb48c97207f50a73f1'
    S=Thermal(np.load(f('actual-chiral-parabolic-port-for-the-positive-disk.npz')),np.load(f('actual-complete-spherical-support-cap-and-parabolic-boundary.npz')),cfg)
    raw=np.load(rawfile);rows=[];benchmark=None
    for level,grid in enumerate(cfg['integral_grids']):
        S.freeze(raw,level,cfg['thermal_peak'],cfg['thermal_width']);C=IntegralClock(S,{**cfg,'velocity_width':.08});I=Isothermal(C.L,x[147:].reshape(-1,3))
        phi=(np.arange(41)+.39)*TAU/41;b=S.boundary(phi);audit=[]
        for y0 in [0.,1e-7,.00001,.001,.012,.033,.076,.15,.32,.68]:
            X,n,R,e,ff=S.world(phi,np.full(len(phi),y0),b,regular=True);audit.append(np.column_stack((X,R)))
        a=np.stack(audit);delta=None if benchmark is None else np.max(abs(a-benchmark),axis=(0,1)).tolist();benchmark=a
        bank=Samples(S,C,*grid,extra=True)
        for d in [None,[1.35,.36,.145,.02,0]]:
            for g in [0.,.5,1.]:
                world=x.copy();world[:63]*=g;pr=bank.price((bank.X,bank.R),d,C,world,layers,I);rows.append(dict(level=level,physical_scale=g,donor=d,price=pr))
        result=dict(level=level,points=bank.mesh_count,raw_radii=[float(np.linalg.eigvalsh(quad(bank.R))[:,0].min()),float(np.linalg.eigvalsh(quad(bank.R))[:,1].max())],diag=S.diag,shared_jet_change=delta,variants=rows[-6:])
        print(json.dumps(result),flush=True);(out/f'actual-continuum-thermal-cap-{level}.json').write_text(json.dumps(result))
    np.savez_compressed(out/'actual-continuum-thermal-cap-and-material-fields.npz',cfg=json.dumps(cfg),trials=json.dumps(rows),parent=x,layers=layers)
if __name__=='__main__':main()
