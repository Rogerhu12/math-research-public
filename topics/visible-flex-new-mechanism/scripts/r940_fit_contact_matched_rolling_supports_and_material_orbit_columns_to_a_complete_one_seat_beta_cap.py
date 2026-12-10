"""Use contact-matched rolling supports on a complete physical one-seat waist, with a convex radius tensor and actual frame columns."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import make_interp_spline
from r940_fit_one_physical_support_and_both_radial_frame_columns_on_a_complete_beta_positive_cap import (
    TAU,Mouth,NormalMap,PhysicalSupport,state,fit,support_fields,chain,product,angular,vertical,table,step,stepd,dot)
from r940_construct_and_price_complete_thermal_caps_on_the_actual_exposed_transverse_beta_rim import Rim

class Curve:
    data=Rim.data
    def __init__(self,z,r):
        self.B=r;n=len(z['k']);u=TAU*np.arange(n)/n
        f=np.column_stack([z['X'],z['N']])
        self.f=make_interp_spline(np.r_[u,TAU],np.vstack([f,f[0]]),k=5,bc_type='periodic',axis=0)

class RollingShape(PhysicalSupport):
    def __init__(self,r,curve,params,radial,modes):
        super().__init__(r,radial,modes);self.curve=curve
        self.temp,self.width,self.donor=params;self.samples=np.arange(1024)*TAU/1024
        self.centers=curve.data(self.samples)[4];self.neck=.006
    def anchors(self,phi,beta):
        r=self.r;surf=self.curve
        az=phi+r.phase;cb=np.cos(beta);sb=np.sin(beta);si=np.sin(az);co=np.cos(az)
        n=np.c_[cb*co,cb*si,sb];P=np.c_[-si,co,0*co];M=np.c_[-sb*co,-sb*si,cb]
        B=r.lat(phi);dB=r.lat(phi,1);d2B=r.lat(phi,2);ell=np.pi/2-B;w=(beta-B)/ell
        wx=(w-1)*dB/ell
        W=(w,wx,1/ell,(w-1)*(d2B/ell+2*(dB/ell)**2),dB/ell**2,0*w)
        def chart(H,X,Q):
            x=cb*dot(X,P);y=dot(X,M)
            return H,x,y,cb**2*(Q[:,0]-H+sb/cb*y),cb*Q[:,1]-sb/cb*x,Q[:,2]-H
        ro=surf.B
        vals=n@self.centers.T
        D=np.array(self.donor[1:]);o=np.array([0.,0.,self.donor[0]])
        den=np.linalg.norm(n*D,axis=1);Y=o+n*D**2/den[:,None]
        y0=Y-o;h1=dot(n,Y);vals=np.column_stack([vals,h1])
        logweight=np.r_[np.full(len(self.centers),-np.log(len(self.centers))),0.]
        val=vals+self.temp*logweight[None,:];m=val.max(axis=1)
        v=np.exp((val-m[:,None])/self.temp);mass=v.sum(axis=1);v/=mass[:,None]
        h=m+self.temp*np.log(mass);mean=v[:,:-1]@self.centers+v[:,-1,None]*Y
        # Effective entropy includes the positive quadrature weights.
        correction=h-dot(n,mean);G=mean+correction[:,None]*n
        def moment(E,F):
            a=E@self.centers.T;b=F@self.centers.T
            yE=dot(Y,E);yF=dot(Y,F)
            cov=(np.sum(v[:,:-1]*a*b,axis=1)+v[:,-1]*yE*yF-dot(mean,E)*dot(mean,F))/self.temp
            return cov+v[:,-1]*(dot(E*D,F*D)-dot(y0,E)*dot(y0,F))/den
        q=np.stack([moment(P,P)+correction,moment(P,M),moment(M,M)+correction],-1)
        hsoft=chart(h,G,q);hard=tuple(x.copy() for x in hsoft)
        live=w<self.neck+self.width
        if np.any(live):
            xx=n[live];aa=np.argmax(vals[live,:-1],axis=1);s=self.samples[aa].copy()
            for _ in range(7):
                _,_,_,_,c,cp,cpp,_=surf.data(s);d1=dot(cp,xx);d2=dot(cpp,xx)
                s-=np.clip(d1/np.minimum(-1e-10,d2),-.016,.016)
            _,_,_,_,c,cp,cpp,_=surf.data(s)
            h0=dot(c,xx);d2=-dot(cpp,xx)
            if np.min(d2)<=0:raise ValueError(("stationary contact is not exposed locally",float(d2.min())))
            ae=dot(cp,P[live]);af=dot(cp,M[live])
            qx=np.stack([ae*ae/d2,ae*af/d2,af*af/d2],-1)
            hh=h.copy();xx0=G.copy();qq=q.copy();hh[live]=h0;xx0[live]=c;qq[live]=qx
            hard=chart(hh,xx0,qq)
        s=np.clip((w-self.neck)/self.width,0,1)
        C=chain(W,step(s),stepd(s)/self.width,13860*s**4*(1-s)**4*(1-2*s)/self.width**2)
        thermal=tuple(x+y for x,y in zip(hard,product(C,tuple(a-b for a,b in zip(hsoft,hard)))))
        # Add the true leading cusp, then reduce its slope without a thin negative second derivative.
        d=.0004;rt=np.sqrt(w*(w+d))
        v0=1.5*np.sqrt(d)*(rt-d*np.arcsinh(np.sqrt(w/d)))
        v1=1.5*np.sqrt(d*w/(w+d));v2=.75*d**1.5/(np.sqrt(w)*(w+d)**1.5)
        t=np.clip((w-.15)/.52,0,1)
        cap=chain(W,1-step(t),-stepd(t)/.52,-13860*t**4*(1-t)**4*(1-2*t)/.52**2)
        cusp=product(product(table(r.c,phi),cap),chain(W,v0,v1,v2))
        hh,hp,hb,hpp,hpb,hbb=[a+b for a,b in zip(thermal,cusp)];hh+=ro
        X=hh[:,None]*n+(hp/cb)[:,None]*P+hb[:,None]*M
        Q=np.stack([hpp/cb**2-sb/cb*hb+hh,(hpb+sb/cb*hp)/cb,hbb+hh],axis=1)
        return X,Q
    def design(self,phi,beta):
        X,Q,n,P,M=super().design(phi,beta);p=phi.ravel();b=beta.ravel()
        for lo in range(0,len(p),240):
            sl=slice(lo,lo+240);X[sl,:,0],Q[sl,:,0]=self.anchors(p[sl],b[sl])
        return X,Q,n,P,M

def metric_price(world,matrix,normals,cols):
    v=cols.reshape(*cols.shape[:2],2,2);G=v@v.swapaxes(-1,-2)
    H=G.mean(axis=1);C=np.linalg.inv(np.linalg.cholesky(H))[:,None]
    values=np.linalg.eigvalsh(C@G@C.swapaxes(-1,-2))
    q=matrix.reshape(-1,3)
    radius=(q[:,0]+q[:,2]-np.hypot(q[:,0]-q[:,2],2*q[:,1]))/2
    flow=np.sum((world-.296*normals)*[1,1,.025]*normals,axis=-1)
    return dict(gram=float(abs(values-1).max()),gram_rms=float(np.sqrt(np.mean((values-1)**2))),
        min_curvature_radius=float(radius.min()),double_centered_radius=float(2*np.linalg.norm(world,axis=-1).max()),
        rolling_flow=float(flow.min()),positive_fraction=float(np.mean(radius>0)))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    source=np.load(f);n=len(source['k']);u0=np.arange(n)*TAU/n
    curve=Curve(source,cfg['radius']);x,N,T,V,Y,Yp,Ypp,Np=curve.data(u0)
    speed=np.linalg.norm(curve.f(u0,1)[:,:3],axis=1)
    field=dict(source);field.update(X=x,N=N,T=T,V=V,k=dot(Np,T)/speed,m=dot(Np,V)/speed)
    r=Mouth(field);designs=[];candidates=[]
    sv=np.r_[.008,np.linspace(.025,.965,cfg['rows']),.983,.994];na=cfg['angles'];u=TAU*np.arange(na)/na
    for chart in cfg['charts']:
        normal=NormalMap(r,*chart)
        for params in cfg['supports']:
            shape=RollingShape(r,curve,params,cfg['radial'],cfg['modes'])
            try:data=support_fields(shape,normal,sv,u)
            except ValueError as e:
                designs.append(dict(chart=chart,support=params,excluded=str(e)));continue
            coef=np.zeros(data[0].shape[-1]-1)
            a=state(data,coef);designs.append(dict(chart=chart,support=params,base=a))
            score=a['column_error']+300*max(0,.30-a['minimum_radius'],a['cap_double_radius']/2-1.473,.002-a['minimum_rolling_flow'])
            candidates.append((score,chart,params))
    if not candidates:raise ValueError(str(designs))
    prices=[];coeff=[]
    for i,(_,chart,params) in enumerate(sorted(candidates,key=lambda r:r[0])[:cfg['selected']]):
        normal=NormalMap(r,*chart);shape=RollingShape(r,curve,params,cfg['radial'],cfg['modes'])
        data=support_fields(shape,normal,sv,u);c,hist=fit(data,na,cfg['exchanges']);base=state(data,c*0)
        for fraction in (0.,.125,.5,1.):
            q=state(data,c*fraction)
            score=q['column_error']+300*max(0,.30-q['minimum_radius'],q['cap_double_radius']/2-1.473,.002-q['minimum_rolling_flow'])
            prices.append(dict(chart=chart,support=params,fraction=fraction,base=base,actual=q,score=score))
            coeff.append(c*fraction)
    pick=min(range(len(prices)),key=lambda i:prices[i]['score']);sol=prices[pick];c=coeff[pick]
    shape=RollingShape(r,curve,sol['support'],cfg['radial'],cfg['modes']);normal=NormalMap(r,*sol['chart'])
    us=(np.arange(cfg['independent_angles'])+.413)*TAU/cfg['independent_angles']
    ss=np.r_[.0047,np.linspace(.0117,.9893,cfg['independent_rows']),.995,.9981]
    X=[];Q=[];N=[];V=[];e=np.r_[1.,c]
    for si in np.array_split(ss,19):
        xt,qt,nt,ct,_=support_fields(shape,normal,si,us)
        X.extend((xt@e).reshape(len(si),len(us),3));Q.extend((qt@e).reshape(len(si),len(us),3))
        N.extend(nt.reshape(len(si),len(us),3));V.extend(ct@e)
    X,Q,N,V=map(np.asarray,(X,Q,N,V));verify=metric_price(X,Q,N,V)
    name=out/'rolling-support-and-shape-adjusted-single-seat-cap-with-both-complete-frame-columns.npz'
    np.savez_compressed(name,s=ss,u=us,position=X,radii=Q,normals=N,frame_columns=V,coefficients=c,parameters=json.dumps(sol),source=cfg['sha'])
    verify['member']=hashlib.sha256(name.read_bytes()).hexdigest()
    (out/'complete-single-seat-rolling-support-and-physical-adjustment-prices.json').write_text(json.dumps(dict(designs=designs,prices=prices,chosen=pick,independent=verify)))
    print(json.dumps(dict(designs=len(designs),accepted_coordinates=len(candidates),best=sol,check=verify)),flush=True)
if __name__=='__main__':main()
