"""Raise the physical inner disk by convex smooth unions and reprice every material and geometry condition at the attained narrow peaks."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from r940_change_the_actual_chiral_spatial_reciprocal_radius_and_positive_material_clock_with_the_complete_metric import (
 ContactSupport,IntegralClock,sphere_fields,window,sphere,quad,TAU,clock_fields)
from r940_recover_a_smooth_positive_material_chart_from_two_full_disk_elliptic_maps_of_the_attained_fourteenth_polar_cap import Isothermal,LocalMap
from r940_change_the_real_fourteenth_spatial_cap_by_the_complete_marked_dirichlet_spectrum_and_price_its_unknown_poles import DiskEnergy,frames

def point_root(Y,n,e,f,temp,t1,t2,v,rho):
    ar=Y@n;mx=ar.max();b=np.exp((ar-mx)/temp);w=b/b.sum()
    kl=(w@ar-mx)/temp-np.log(b.mean());mean=w@Y
    pv=(Y-mean)@e-(ar-w@ar)*t1/temp;pa=(Y-mean)@f
    x=mean+(rho-temp*kl)*n-kl*t1*e
    a=np.array([rho-(temp+t2)*kl+w@(pv*pv)/temp,w@(pv*pa)/temp,
        rho-(temp-np.tan(v)*t1)*kl+w@(pa*pa)/temp])
    return x,a

class Samples:
    def __init__(self,S,C,nr,n,off,extra):
        az=(np.arange(n)+off)*TAU/n;b=S.boundary(az);xs=[];ns=[];rs=[];es=[];fs=[];ph=[];lat=[]
        def row(angles,z,bd):
            vv=bd['b']+z*(np.pi/2-bd['b']);X,N,R,e,f=S.world(angles,vv-bd['b'],bd,regular=np.all(z==0))
            xs.append(X);ns.append(N);rs.append(R);es.append(e);fs.append(f);ph.append(angles);lat.append(vv)
        for i in range(nr):row(az,i/nr,b)
        row(az[:1],1.,S.boundary(az[:1]))
        self.mesh_count=n*nr+1
        if extra:
            for nr0,aa,bb,t,mid in [(31,3.127739365502879,3.203440393300224,29/31,.2383632),
                  (53,6.253175408125015,6.297113766916481,50/53,.7775549)]:
                # Both localized edges and the half-turn twins are retained as real world feet.
                for da in [0,np.pi]:
                    ang=aa+da+(bb-aa)*np.unique(np.r_[np.linspace(0,1,81),np.clip(mid+np.r_[0.,np.geomspace(1e-8,.15,39),-np.geomspace(1e-8,.15,39)],0,1)])
                    for dz in [-.003,0,.003]:row(ang,t+dz,S.boundary(ang))
        self.X,self.N,self.R,self.e,self.f,self.az,self.v=map(np.concatenate,(xs,ns,rs,es,fs,ph,lat))
        self.faces=[]
        for i in range(nr):
            for j in range(n):
                a=i*n+j;z=i*n+(j+1)%n
                self.faces.extend([(a,z,n*nr)] if i+1==nr else [(a,z,z+n),(a,z+n,a+n)])
        self.faces=np.array(self.faces);self.n=n
        self.disk=DiskEnergy(self.faces,np.arange(n),frames(b['parameter'],4))
        bd=np.c_[np.cos(b['parameter']),np.sin(b['parameter'])]
        flat=np.vstack([(1-i/nr)*bd for i in range(nr)]+[np.zeros((1,2))]);self.flat,_=self.disk.solve(flat)
        self.boundary_shape=b['k'][:,None,None]*(b['T']+b['q'][:,None]*b['V'])[:,:,None]*(b['T']+b['q'][:,None]*b['V'])[:,None,:]
    def heat(self,S,T):
        X=self.X.copy();R=self.R.copy();orig=S.temp
        if abs(T-orig)>1e-15:
            ids=np.flatnonzero(self.v>.3);w,w1,w2=window(self.v[ids]-.30,1.08)
            for j,i in enumerate(ids):
                if w[j]==0:continue
                args=S.Y,self.N[i],self.e[i],self.f[i]
                xx,rr=point_root(*args,orig,0.,0.,self.v[i],S.r0)
                yy,ss=point_root(*args,orig+(T-orig)*w[j],(T-orig)*w1[j],(T-orig)*w2[j],self.v[i],S.r0)
                X[i]+=yy-xx;R[i]+=ss-rr
        return X,R
    def price(self,old,candidate,C,x,layers,I):
        X,R=old;N=self.N;rim_gap=0.;changed=0;E=np.stack((self.e,self.f),axis=1);n=self.n
        if candidate is not None:
            top,ax,ay,delta,angle=candidate;az=.10;rad=.303;center=np.array([.008,-.012,top-rad-az])
            cs=np.cos(angle);sn=np.sin(angle);rot=np.array([[cs,-sn,0],[sn,cs,0],[0,0,1.]])
            P=rot@np.diag([ax*ax,ay*ay,az*az])@rot.T
            PN=N@P;rc=np.sqrt(np.sum(PN*N,axis=1));X2=center+rad*N+PN/rc[:,None];Q=E@P@E.transpose(0,2,1)/rc[:,None,None]
            k=(E@PN[:,:,None])[:,:,0];Q+=rad*np.eye(2)-k[:,:,None]*k[:,None,:]/rc[:,None,None]**3
            gap=np.sum((X2-X)*N,axis=1)
            rim_gap=float(gap[:n].max());changed=int(np.count_nonzero(gap>-delta))
            if rim_gap>-delta-.0001:return None
            t=np.clip(.5*(1+gap/delta),0,1);s=t**3*(10+t*(-15+6*t))
            val=2*delta*t**4*(2.5+t*(-3+t))+np.maximum(0.,gap-delta)
            first=s;second=15*t*t*(1-t)**2/delta;bal=val-first*gap
            b=(E@(X2-X)[:,:,None])[:,:,0]
            X=(1-first[:,None])*X+first[:,None]*X2+bal[:,None]*N
            R=(1-first[:,None])*R+first[:,None]*np.stack((Q[:,0,0],Q[:,0,1],Q[:,1,1]),axis=1)
            R+=bal[:,None]*[1,0,1]+second[:,None]*np.stack((b[:,0]**2,b[:,0]*b[:,1],b[:,1]**2),axis=1)
        Y=X-C.O;r=np.linalg.norm(Y,axis=1);om=Y/r[:,None];a=np.arctan2(om[:,1],om[:,0]);v=np.arcsin(np.clip(om[:,2],-1,1))
        _,ev,ep=sphere(a,v);ei=np.stack((ev,ep),axis=1)
        cn=np.sum(N*om,axis=1);nt=(ei@N[:,:,None])[:,:,0];U=1/r
        if cn.min()<.05:return None
        DX=(ei-nt[:,:,None]*om[:,None,:]/cn[:,None,None])/U[:,None,None]
        M=DX@E.transpose(0,2,1);eigR=np.linalg.eigvalsh(quad(R));su=quad(R)
        if eigR[n:,0].min()<=0:return None
        II=M@np.linalg.inv(su)@M.transpose(0,2,1)
        II[:n]=DX[:n]@self.boundary_shape@DX[:n].transpose(0,2,1)
        A=U[:,None,None]**2*II/cn[:,None,None]
        update=sphere_fields(a,v,C)@x[:63];U+=update[:,0];g=nt/(r*cn)[:,None]+update[:,1:3];A+=quad(update[:,3:])
        W=np.sqrt(U**2+np.sum(g*g,axis=1));G=np.eye(2)/U[:,None,None]**2+g[:,:,None]*g[:,None,:]/U[:,None,None]**4
        inv=np.linalg.inv(np.linalg.cholesky(G));B=A/(U*W)[:,None,None];ks=np.linalg.eigvalsh(inv@B@inv.transpose(0,2,1))
        XX=C.O+om/U[:,None];NN=(U[:,None]*om+(g[:,None,:]@ei)[:,0])/W[:,None]
        ss,uu,_,au=C.metric(X,N);_,al,at=C.angles(ss,uu);_,vl,va=C.latitude(ss,a);rem=np.maximum(1-ss/C.L,1e-8)
        J=np.stack((np.stack((vl+va*al,np.cos(v)*al),axis=1),np.stack((va*at/rem,np.cos(v)*at/rem),axis=1)),axis=1)
        ids=(ss<C.L*(1-1e-5))&(au[:,4]>0)
        q,j=I.data(ss[ids],uu[ids],x,C)
        for cf in layers:q,j=LocalMap(.21).apply(q,j,cf)
        H=I.k(np.minimum(1,np.linalg.norm(q,axis=1)))[:,None,None]**2*(j@j.transpose(0,2,1))
        P=np.linalg.inv(np.linalg.cholesky(H))@J[ids];spec=np.linalg.eigvalsh(P@G[ids]@P.transpose(0,2,1))
        en,_=self.disk.solve(XX[:self.mesh_count]);hh=np.linalg.inv(np.linalg.cholesky(self.flat))
        mu=np.linalg.eigvalsh(hh@en@hh.T);nrm=2*np.linalg.norm(XX,axis=1);sup=np.sum(NN*(XX-.282701*NN)*[1.,1.,.01],axis=1)
        return dict(spectrum=[float(spec.min()),float(spec.max())],log=float(np.max(abs(np.log(spec)))),energy=[float(mu.min()),float(mu.max())],
            kmin=float(ks.min()),focal=float(.282701*abs(ks).max()),D=float(nrm.max()),support=float(sup.min()),min_center=float(cn.min()),count=len(U),changed=changed,rim_gap=rim_gap)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    def f(n):return next(p.rglob(n))
    fn=f('complete-physical-dirichlet-cap-and-invertible-material-chart.npz');mem=np.load(fn);x=mem['x'];layers=mem['layers']
    S=ContactSupport(np.load(f('actual-chiral-parabolic-port-for-the-positive-disk.npz')),np.load(f('actual-complete-spherical-support-cap-and-parabolic-boundary.npz')),cfg)
    C=IntegralClock(S,{**cfg,'velocity_width':.08});I=Isothermal(C.L,x[147:].reshape(-1,3))
    print(json.dumps(dict(parent=hashlib.sha256(fn.read_bytes()).hexdigest(),count=len(layers),old_temperature=S.temp)),flush=True)
    trials=[]
    for level,(nr,n,off) in enumerate(cfg['donor_grids']):
        field=Samples(S,C,nr,n,off,True)
        choices=cfg['choices'] if level==0 else [[v['temperature'],v['donor']] for v in shortlist]
        cache={};rows=[]
        for T,choice in choices:
            if T not in cache:cache[T]=field.heat(S,T)
            pr=field.price(cache[T],choice,C,x,layers,I)
            if pr is None:continue
            score=max(pr['log'],0.)+.3*max(abs(np.log(pr['energy'])))+100*max(0,pr['focal']-.999,pr['D']-2.827005,-pr['support'])
            rows.append(dict(temperature=T,donor=choice,price=pr,score=float(score)))
        rows.sort(key=lambda r:r['score'])
        if not rows:raise ValueError('all true donors missed geometry or orientation')
        base=[v for v in rows if v['donor'] is None]
        shortlist=rows[:5]+[v for v in base if v not in rows[:5]];trials.append(rows)
        print(json.dumps(dict(level=level,considered=len(choices),priced=len(rows),baseline=base,shortlist=rows[:3])),flush=True)
    np.savez_compressed(out/'actual-donor-support-and-inherited-physical-and-material-fields.npz',parent=x,layers=layers,chosen=json.dumps(rows[0]),cfg=json.dumps(cfg))
    (out/'complete-support-graph-changes-and-hot-edge-prices.json').write_text(json.dumps(trials))
if __name__=='__main__':main()
