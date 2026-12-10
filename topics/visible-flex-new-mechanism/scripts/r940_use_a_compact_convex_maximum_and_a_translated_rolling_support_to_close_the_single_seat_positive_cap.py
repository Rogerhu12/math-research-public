"""A compact convex maximum replaces the latitude cutoff on the actual one-seat mouth."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from scipy.special import betainc
from r940_fit_contact_matched_rolling_supports_and_material_orbit_columns_to_a_complete_one_seat_beta_cap import (
    Curve,RollingShape,Mouth,NormalMap,TAU,chain,product,table,step,stepd,dot,state,support_fields,fit,metric_price)

class ConvexJoin(RollingShape):
    def __init__(self,r,curve,params,radial,modes):
        tau,self.shift,self.threshold,self.delta,self.cuspdelta,donor=params
        super().__init__(r,curve,[tau,.1,donor],radial,modes)
        self.track={}
    def note(self,key,value):
        if len(value):self.track[key]=min(self.track.get(key,np.inf),float(np.min(value)))
    def anchors(self,phi,beta):
        r=self.r;surf=self.curve;npt=len(phi);ro=surf.B
        az=phi+r.phase;cb=np.cos(beta);sb=np.sin(beta);si=np.sin(az);co=np.cos(az)
        n=np.c_[cb*co,cb*si,sb];P=np.c_[-si,co,0*co];M=np.c_[-sb*co,-sb*si,cb]
        B=r.lat(phi);dB=r.lat(phi,1);d2B=r.lat(phi,2);ell=np.pi/2-B;w=(beta-B)/ell
        wx=(w-1)*dB/ell
        W=(w,wx,1/ell,(w-1)*(d2B/ell+2*(dB/ell)**2),dB/ell**2,np.zeros_like(w))
        centers=self.centers;sample=n@centers.T;D=np.array(self.donor[1:]);o=np.array([0.,0.,self.donor[0]])
        den=np.linalg.norm(n*D,axis=1);Y=o+n*D**2/den[:,None];y0=Y-o
        vals=np.c_[sample,dot(n,Y)];mx=vals.max(axis=1)
        v=np.exp((vals-mx[:,None])/self.temp);mass=v.sum(axis=1);v/=mass[:,None]
        h=mx+self.temp*np.log(mass);mean=v[:,:-1]@centers+v[:,-1,None]*Y
        ent=h-dot(n,mean)
        G=mean+ent[:,None]*n
        def moment(E,F):
            a=E@centers.T;b=F@centers.T;yE=dot(Y,E);yF=dot(Y,F)
            cov=(np.sum(v[:,:-1]*a*b,axis=1)+v[:,-1]*yE*yF-dot(mean,E)*dot(mean,F))/self.temp
            return cov+v[:,-1]*(dot(E*D,F*D)-dot(y0,E)*dot(y0,F))/den
        QB=np.stack([moment(P,P)+ent,moment(P,M),moment(M,M)+ent],-1)
        h+=self.shift*(n[:,2]+self.threshold)
        G+=self.shift*(np.array([[0.,0.,1.]])+self.threshold*n)
        QB[:,[0,2]]+=self.shift*self.threshold
        # Refine all local maximum branches of the actual continuous rolling-center curve.
        loc=(sample>=np.roll(sample,1,axis=1))&(sample>np.roll(sample,-1,axis=1))
        ii,jj=np.nonzero(loc);s=self.samples[jj].copy();nn=n[ii]
        for _ in range(6):
            _,_,_,_,y,yp,ypp,_=surf.data(s)
            s-=np.clip(dot(yp,nn)/np.minimum(-1e-12,dot(ypp,nn)),-.012,.012)
        _,_,_,_,y,yp,ypp,_=surf.data(s);val=dot(y,nn);d2=-dot(ypp,nn)
        best=np.zeros(npt,dtype=int);runner=np.full(npt,-1.e20)
        for i,start in zip(*np.unique(ii,return_index=True)):
            stop=np.searchsorted(ii,i+1);ids=np.arange(start,stop)
            j=ids[np.argmax(val[ids])];best[i]=j
            distinct=ids[np.abs((s[ids]-s[j]+np.pi)%TAU-np.pi)>.03]
            if len(distinct):runner[i]=val[distinct].max()
        if len(np.unique(ii))!=npt:raise ValueError("unresolved rolling maximum")
        hA=val[best];grad=y[best];d=d2[best];diff=hA-h
        t=np.clip(.5*(1+diff/self.delta),0,1);weight=step(t);z=(diff> -self.delta)&(diff<self.delta)
        contact=diff> -self.delta
        self.note('active_local_curvature',d[contact]);self.note('active_other_max_gap',(hA-runner)[contact])
        if np.any(contact&(d<=1e-11)):raise ValueError("possible active degenerate contact")
        d=np.maximum(d,1e-11);x=dot(yp[best],P);y1=dot(yp[best],M)
        QA=np.stack([x*x/d,x*y1/d,y1*y1/d],-1)
        theta=np.abs(diff)
        theta[z]=-diff[z]+4*self.delta*(t[z]*weight[z]-.5*betainc(7,6,t[z]))
        first=2*weight-1;second=stepd(t)/self.delta
        free=(theta-diff*first)/2
        A=weight[:,None]*grad+(1-weight)[:,None]*G+free[:,None]*n
        q=weight[:,None]*QA+(1-weight)[:,None]*QB
        e=dot(grad-G,P);f=dot(grad-G,M)
        q+=.5*second[:,None]*np.stack([e*e,e*f,f*f],-1)
        q[:,[0,2]]+=free[:,None]
        # Homogeneous support of the rolling ball. Its offset is independent of the latitude chart.
        A+=ro*n;q[:,[0,2]]+=ro
        self.note('normal_support_before_cusp',dot(A,n))
        # Exact requested coefficient at birth with a small globally bounded continuation.
        d=self.cuspdelta;rt=np.sqrt(w*(w+d))
        vv=1.5*np.sqrt(d)*(rt-d*np.arcsinh(np.sqrt(w/d)))
        f1=1.5*np.sqrt(d*w/(w+d));f2=.75*d**1.5/(np.sqrt(w)*(w+d)**1.5)
        t0=np.clip((w-.15)/.52,0,1)
        cap=chain(W,1-step(t0),-stepd(t0)/.52,-13860*t0**4*(1-t0)**4*(1-2*t0)/.52**2)
        hh,hp,hb,hpp,hpb,hbb=product(product(table(r.c,phi),cap),chain(W,vv,f1,f2))
        A+=hh[:,None]*n+(hp/cb)[:,None]*P+hb[:,None]*M
        q+=np.stack([hpp/cb**2-sb/cb*hb+hh,(hpb+sb/cb*hp)/cb,hbb+hh],axis=1)
        return A,q

def actual():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    src=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(src.read_bytes()).hexdigest()==cfg['sha']
    source=np.load(src);n=len(source['k']);u0=np.arange(n)*TAU/n
    curve=Curve(source,cfg['radius']);x,N,T,V,Y,Yp,Ypp,Np=curve.data(u0)
    speed=np.linalg.norm(curve.f(u0,1)[:,:3],axis=1);field=dict(source)
    field.update(X=x,N=N,T=T,V=V,k=dot(Np,T)/speed,m=dot(Np,V)/speed);r=Mouth(field)
    na=cfg['angles'];u=np.arange(na)*TAU/na;sv=np.r_[.005,.018,np.linspace(.04,.96,cfg['rows']),.984,.995]
    options=[];records=[];best=None
    for chart in cfg['charts']:
        normal=NormalMap(r,*chart)
        for params in cfg['supports']:
            shape=ConvexJoin(r,curve,params,cfg['radial'],cfg['modes'])
            # The lower bound on hA-hB at the literal rim also checks dominance of the new interior donor.
            az=np.unwrap(np.arctan2(N[:,1],N[:,0]))-r.phase
            boundary_sample=np.arange(0,n,4)
            
            D=np.array(shape.donor[1:]);o=np.array([0.,0.,shape.donor[0]])
            n0=N[boundary_sample];v0=dot(n0,Y[boundary_sample]);vs=n0@shape.centers.T
            vr=np.c_[vs,n0@o+np.linalg.norm(n0*D,axis=1)];mx=vr.max(axis=1)
            soft=mx+shape.temp*np.log(np.exp((vr-mx[:,None])/shape.temp).sum(axis=1))
            rim=float(np.min(v0-soft-shape.shift*(n0[:,2]+shape.threshold)-shape.delta))
            if rim<=0:records.append(dict(chart=chart,params=params,rim_margin=rim));continue
            try:data=support_fields(shape,normal,sv,u)
            except ValueError as ex:records.append(dict(chart=chart,params=params,error=str(ex)));continue
            c=np.zeros(data[0].shape[-1]-1);q=state(data,c);row=dict(chart=chart,params=params,base=q,rim_margin=rim,contact=shape.track)
            records.append(row);penalty=800*max(0,.298-q['minimum_radius'],q['cap_double_radius']/2-1.474,.001-q['minimum_rolling_flow'])
            # Minimize the registered metric on geometrically admissible baselines, keeping genuine changes for comparison.
            score=np.log1p(q['actual_gram_peak'])+penalty
            options.append((score,chart,params))
    for _,chart,params in sorted(options,key=lambda a:a[0])[:cfg['selected']]:
        normal=NormalMap(r,*chart);shape=ConvexJoin(r,curve,params,cfg['radial'],cfg['modes'])
        data=support_fields(shape,normal,sv,u);c,h=fit(data,na,cfg['exchanges'])
        for frac in [0.,.0625,.125,.25,.5,1.]:
            co=c*frac;q=state(data,co)
            penalty=800*max(0,.298-q['minimum_radius'],q['cap_double_radius']/2-1.474,.001-q['minimum_rolling_flow'])
            score=np.log1p(q['actual_gram_peak'])+penalty
            if best is None or score<best[0]:best=(score,co.copy(),chart,params,q,frac)
    if best is None:raise ValueError(str(records))
    _,c,chart,params,q,fraction=best
    shape=ConvexJoin(r,curve,params,cfg['radial'],cfg['modes']);normal=NormalMap(r,*chart)
    us=(np.arange(cfg['check_angles'])+.413)*TAU/cfg['check_angles'];ss=np.r_[.0031,np.linspace(.011,.991,cfg['check_rows']),.9951,.9982]
    X=[];Q=[];NN=[];VV=[];a=np.r_[1.,c]
    for si in np.array_split(ss,16):
        xt,qt,nt,ct,_=support_fields(shape,normal,si,us)
        X.extend((xt@a).reshape(len(si),len(us),3));Q.extend((qt@a).reshape(len(si),len(us),3));NN.extend(nt.reshape(len(si),len(us),3));VV.extend(ct@a)
    X,Q,NN,VV=map(np.asarray,(X,Q,NN,VV));ver=metric_price(X,Q,NN,VV)
    f=out/'compact-convex-maximum-cap-with-the-one-true-swept-circular-segment.npz'
    np.savez_compressed(f,s=ss,u=us,position=X,radii=Q,normals=NN,frame_columns=VV,
            coefficients=c,fraction=fraction,chart=chart,parameters=json.dumps(params),source=cfg['sha'])
    ver.update(member=hashlib.sha256(f.read_bytes()).hexdigest(),contact=shape.track)
    (out/'compact-convex-maximum-support-and-full-orbit-prices.json').write_text(json.dumps(dict(designs=records,chosen=dict(params=params,chart=chart,fraction=fraction,working=q),independent=ver)))
    print(json.dumps(dict(designs=len(records),feasible=len(options),chosen=params,chart=chart,fraction=fraction,working=q,independent=ver)),flush=True)
if __name__=='__main__':actual()
