"""Build the convex recessed ball transition on the stronger Beta mouth and price its whole physical disk in spatial rays."""
import json,sys,hashlib
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from r940_construct_and_price_complete_thermal_caps_on_the_actual_exposed_transverse_beta_rim import Cap,dot,step
from r940_separate_the_actual_rolling_rim_smoothing_from_the_convex_interior_donor_on_the_beta_disk import compact
from r940_correct_the_actual_transverse_beta_cap_by_harmonic_boundary_energy_shape_derivatives import frame
from r940_fit_the_complete_equal_meridian_beta_cap_in_its_actual_harmonic_disk_with_both_axes_preserved import PhysicalRim,full_disk,lengths

def soft(n,points,tau,ball=0):
    vals=n@points.T
    if ball:vals=np.column_stack([vals,np.full(len(n),ball)])
    m=vals.max(axis=1);w=np.exp((vals-m[:,None])/tau);total=w.sum(axis=1);w/=total[:,None]
    h=m+tau*np.log(total);avg=w[:,:points.shape[0]]@points
    return h,avg+(h-dot(n,avg))[:,None]*n

class Body(Cap):
    def __init__(self,r,clouds,e,g,pts):
        self.r=r;self.clouds=clouds;self.e=e;self.g=g;self.t=0.;self.min_hess=np.inf;self.active_dist=0.
        self.ss=2*np.pi*np.arange(pts)/pts;_,N,_,_,self.Y,*_=r.data(self.ss);self.recess=self.Y-e*N
        self.tau=e*g/(5*np.log(pts));self.caps=None
    def component(self,phi,lat):
        shape=phi.shape;r=self.r;res=[];normal=[]
        for j in range(0,phi.size,48):
            p=phi.ravel()[j:j+48];b=lat.ravel()[j:j+48];cb=np.cos(b);n=np.c_[np.cos(p)*cb,np.sin(p)*cb,np.sin(b)];E,V=frame(n)
            zn=n@self.Y.T;owner=np.argmax(zn,axis=1);s=self.ss[owner].copy()
            for it in range(6):
                _,_,_,_,yy,yp,ypp,_=r.data(s);den=dot(ypp,n);s-=np.where(den< -1e-9,np.clip(dot(yp,n)/np.minimum(den,-1e-9),-.015,.015),0)
            _,no,_,_,Y,Yp,Ypp,_=r.data(s);ha=dot(Y,n);hb,Xb=soft(n,self.recess,self.tau)
            rb=self.e*(1-self.g);hb+=rb;Xb+=rb*n;delta=self.e*self.g*.18
            h0,X0=compact(ha,hb,Y,Xb,n,delta);active=hb-ha<delta
            if active.any():
                self.min_hess=min(self.min_hess,float((-dot(Ypp[active],n[active])).min()))
                self.active_dist=max(self.active_dist,float(np.max(np.arccos(np.clip(dot(n[active],no[active]),-1,1)))))
            pp=(p-r.az)%(2*np.pi)+r.az;b0,bp,bpp,c0,c0p=r.at_phi(pp);v=bp/np.cos(b0);sc=np.hypot(1,v);scp=v*(bpp+bp*bp*np.tan(b0))/(np.cos(b0)*sc)
            x=(b-b0)/sc;xp=-(bp+x*scp)/sc;xb=1/sc
            sx=np.clip((x-.2)/.25,0,1);st,_=step(sx);P=sx-2.5*sx**4+3*sx**5-sx**6
            t=np.where(x<.2,np.maximum(x,0),np.where(x>.45,.325,.2+.25*P));tp=np.where(x<0,0,np.where(x<.2,1,1-st));sig=.00006
            gr=1.5*np.sqrt(sig*t/(t+sig));pv=1.5*np.sqrt(sig)*(np.sqrt(t*(t+sig))-sig*np.arcsinh(np.sqrt(t/sig)))
            sca,ds=step((x-.12)/.27);c=(1-sca)*c0+sca*r.default_c;cx=(r.default_c-c0)*ds/.27
            fx=c*gr*tp+pv*cx;az=fx*xp+pv*(1-sca)*c0p;gc=np.divide(az,cb,out=np.zeros_like(az),where=abs(cb)>1e-9)
            common=(.296+c*pv)[:,None]*n+gc[:,None]*E+(fx*xb)[:,None]*V
            branches=[]
            for donor in self.clouds:
                hd,Xd=soft(n,donor,.00009,.001)
                _,Xd=compact(h0,hd,X0,Xd,n,.0003);branches.append(Xd+common)
            res.append(np.stack(branches,axis=1));normal.append(n)
        return np.vstack(res).reshape((*shape,len(self.clouds),3)),np.vstack(normal).reshape((*shape,3))
    def point(self,p,b):
        X,N=self.component(p,b);return (1-self.t)*X[...,0,:]+self.t*X[...,1,:],N
    def fit(self):
        L=np.zeros((2,2))
        for axis,ang in enumerate([0.,np.pi/2]):
            x,n,*_=self.r.data(np.array([ang]));a=float(np.arctan2(n[0,1],n[0,0]));b=float(np.arcsin(n[0,2]))
            B=b+(np.arange(3072)+.5)/3072*(np.pi/2-b);X,N=self.component(np.full(len(B),a),B)
            der=x[0]@np.array([-np.sin(b)*np.cos(a),-np.sin(b)*np.sin(a),np.cos(b)])
            L[:,axis]=(X*N[:,None,:]).sum(axis=2).mean(axis=0)*(np.pi/2-b)-der
        z=L[:,0]-L[:,1];assert z[0]<0<z[1],z
        self.t=-z[0]/(z[1]-z[0]);return dict(meridians=L.tolist(),difference=z.tolist(),t=self.t,common=((1-self.t)*L[0]+self.t*L[1]).tolist())

def rays(world,normals,na,nr):
    r=world.r;phi=2*np.pi*np.arange(na)/na;rim,Nb,*_=r.data(phi)
    cir=np.linalg.norm(rim[:,:2],axis=1);angles=np.unwrap(np.arctan2(rim[:,1],rim[:,0]));z0=np.arctan2(rim[:,2],cir)
    assert np.min(np.diff(angles))>0
    u=np.arange(nr)/nr;mix,_=step((u-.1)/.65);pp=angles[None,:]*(1-mix[:,None])+(phi+angles[0])[None,:]*mix[:,None]
    lat=z0+(np.pi/2-z0)*u[:,None]
    v=np.vstack([np.c_[np.cos(pp).ravel()*np.cos(lat).ravel(),np.sin(pp).ravel()*np.cos(lat).ravel(),np.sin(lat).ravel()],np.array([0.,0.,1.])])
    m,k=normals;ss=2*np.pi*np.arange(k)/k;Xb,n,tt,V,Y,*_=r.data(ss)
    ph=np.arctan2(n[:,1],n[:,0]);b=np.arcsin(n[:,2]);t=np.arange(m)/m;t=t*t*(2-t)
    phs=np.broadcast_to(ph,(m,k));lat0=b+t[:,None]*(np.pi/2-b)
    X,N=world.point(phs,lat0);X=X.reshape(-1,3);N=N.reshape(-1,3);pole,no=world.point(np.array([0.]),np.array([np.pi/2]));X=np.vstack([X,pole]);N=np.vstack([N,no])
    # Full radius-.296 balls at the same centre ridge give interior points beyond the Gauss boundary, improving the inner spatial hull.
    ae,ve=frame(n);lower_points=[Y+.296*(n*np.cos(a)-ve*np.sin(a)) for a in [.012,.06,.16,.32]]
    inn=np.vstack([np.zeros(3),X,*lower_points]);hull=ConvexHull(inn);planes=hull.equations.copy();h=dot(X,N)
    lb=[];ub=[];ids=[]
    for j in range(0,len(v),64):
        vv=v[j:j+64];d=vv@planes[:,:3].T;radius=np.where(d>1e-10,(-planes[:,3])[None,:]/np.maximum(d,1e-10),np.inf)
        lo=radius.min(axis=1);d=vv@N.T;radius=np.where(d>1e-10,h[None,:]/np.maximum(d,1e-10),np.inf);id0=np.argmin(radius,axis=1)
        lb.extend(lo);ub.extend(radius[np.arange(len(vv)),id0]);ids.extend(id0)
    lo=np.asarray(lb);hi=np.asarray(ub);wg=hi-lo
    # The bound is geometric for the smooth convex support when its chosen cut is active only on the true one-owner collar.
    # Loss of low<=high directly records any inconsistent sampled support. Never clip the gap positive before reporting it.
    pos=(lo+hi)[:,None]*v/2;pos[:na]=rim
    ii=np.arange((nr-1)*na).reshape(nr-1,na);jj=np.roll(ii,-1,axis=1)
    tri=np.vstack([np.stack([ii,jj,ii+na],-1).reshape(-1,3),np.stack([jj,jj+na,ii+na],-1).reshape(-1,3),
                   np.c_[np.arange(na)+(nr-1)*na,np.roll(np.arange(na),-1)+(nr-1)*na,np.full(na,nr*na)]])
    rec,reg,H,en=full_disk(pos,v,tri,na)
    rec.update(ray_grid=[nr,na],normal_grid=[m,k],negative_gap=float(wg.min()),inside_radius_gap_max=float(wg[na:].max()),
               inside_radius_gap_quantiles=np.quantile(wg[na:],[.5,.9,.99]).tolist(),normal_bank_support_min=float(h.min()),
               max_center_norm=float(np.linalg.norm(X-.296*N,axis=1).max()),active_envelope_curvature=float(world.min_hess),
               max_active_owner_separation_angle=float(world.active_dist),rim_error=float(np.max(np.linalg.norm(X[:k]-Xb,axis=1))))
    return rec,dict(X=pos,v=v,tri=tri,H=H,radial_log=reg,energy=en,lower=lo,upper=hi,contact_normals=N[np.asarray(ids)])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True);ip=Path(sys.argv[3])
    f=next(ip.rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    R=PhysicalRim(np.load(f));d=np.load(next(ip.rglob('actual-certified-point-donor-carriers-for-the-two-reflection-meridians.npz')))
    w=Body(R,[d['lower'],d['upper']],cfg['e'],cfg['gamma'],cfg['bank']);eq=w.fit();print(json.dumps(eq),flush=True);rows=[]
    for m,k,nr,na in cfg['grids']:
        rec,objects=rays(w,(m,k),na,nr);print(json.dumps(rec),flush=True);rows.append(rec)
    z=out/'convex-recessed-ball-equal-meridian-beta-cap-and-spatial-ray-sandwich.npz';np.savez_compressed(z,**objects,mixture=w.t)
    (out/'complete-recessed-ball-ray-and-metric-values.json').write_text(json.dumps(dict(equal=eq,rows=rows)))
    print(json.dumps(dict(member=hashlib.sha256(z.read_bytes()).hexdigest())),flush=True)
if __name__=='__main__':main()
