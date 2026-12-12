"""Recover a whole positive material disk map and measure its remaining full physical shear."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.spatial.transform import Rotation
import r940_tabulate_both_actual_complementary_disk_area_coordinates_and_smooth_the_protected_arc_clocks as charts

old,TAU=charts.old,charts.TAU


def S(x):
    z=np.clip(x,0.,1.)
    return z**3*(10-15*z+6*z*z)


def side_kernel(x,delta):
    v=np.clip((x-delta)/delta,0,1)
    K=np.minimum(x,delta)+delta*(v-2.5*v**4+3*v**5-v**6)
    k=1-S(v)
    z=np.clip((x-.13)/.28,0.,1.)
    K-=1.5*delta*(35*z**4-84*z**5+70*z**6-20*z**7)
    k-=1.5*delta*140/.28*z**3*(1-z)**3
    return K,k


class Disk:
    def __init__(self,a,b,side):
        self.a,self.b,self.side=a,b,side
        self.eps=1 if side==0 else -1
        self.x,self.y=a.disks[side],b.disks[side]
        all_nodes=np.sort(np.r_[a.sl(a.nodes),b.sl(b.nodes)])
        kept=[0.]
        sep=2e-10*max(1.,a.total)
        for val in all_nodes:
            if val-kept[-1]>sep and a.total-val>sep:kept.append(val)
        sample=np.r_[kept,a.total]
        f0,f1=a.si(sample),b.si(sample)
        cross=a.cross(f0)/a.metric_scale(f0)**2-b.cross(f1)/b.metric_scale(f1)**2
        self.B=charts.Periodic(sample,cross)
        u0,u1=self.x.p(f0),self.y.p(f1)
        self.su=charts.Periodic(u0,sample,a.total,True)
        self.u0=charts.Periodic(sample,u0,TAU,True)
        self.u1=charts.Periodic(sample,u1,TAU,True)
        self.F=charts.Periodic(u0,self.y.p(f0),TAU,True)
        self.f=charts.Periodic(u0,u1,TAU,True)
        g=max(self.F(u0,1).max(),self.f(u0,1).max())
        B=self.B(sample)
        k=max(1.,np.max(abs(self.y.d*B*self.u1(sample,2))))
        self.delta=min(.025,.015/(1+g),.06/k)
        assert self.delta>0.

    def fixed(self,u):
        s=self.su(u);B=self.B(s)
        return (u,s,B,self.B(s,1),self.F(u)-u,self.F(u,1)-1,
                self.f(u)-u,self.f(u,1)-1,self.u0(s,1))

    def generating(self,z,R):
        u,s,B,Bp,F,Fp,f,fp,z0=z;D=self.delta;P=R-1
        K0,k0=side_kernel(R,D); k,k1=side_kernel(1-R,D);K1=-k
        oldR=R+K0*Fp+K1*fp;newU=u+k0*F+k1*f
        sel=R>1-2*D/3
        if np.any(sel):
            # The branch is local and exactly matches the same transverse map from either side.
            d=self.y.d; q=self.eps*d*P[sel]; ss=s[sel];bb=B[sel]
            W=q*self.u1(ss,1)
            for j in range(14):W=q*self.u1(ss+bb*W,1)
            factor=q*bb*self.u1(ss+bb*W,2)
            if max(abs(factor))>=.85:raise ValueError('actual collar scalar inverse lost contraction')
            U=self.u1(ss+bb*W);ww=W+.5*Bp[sel]*W**2
            exactR=1+self.eps*ww/(self.x.d*z0[sel])
            e2=P[sel]*(U-u[sel]-f[sel])-self.eps*bb*W*W/(2*d)
            v=np.clip((R[sel]-(1-2*D/3))/(D/3),0,1)
            chi=S(v);cp=90/D*v*v*(1-v)**2
            oldR[sel]+=chi*(exactR-R[sel]-P[sel]*fp[sel])
            newU[sel]+=cp*e2+chi*(U-u[sel]-f[sel])
        return oldR,newU

    def angular(self,u,r):
        z=self.fixed(u);lo=np.zeros(len(u));hi=np.ones(len(u))
        for j in range(53):
            R=(lo+hi)/2;rr,_=self.generating(z,R);m=rr<r
            lo=np.where(m,R,lo);hi=np.where(m,hi,R)
        R=(lo+hi)/2;rr,U=self.generating(z,R)
        if np.max(abs(rr-r))>3e-8:raise ValueError('global scalar material inverse residual')
        return U,R

    def sampled_positive(self):
        n=384
        u=TAU*(np.arange(n)+.438)/n; z=self.fixed(u);D=self.delta
        rr=np.unique(np.r_[np.linspace(0,1,45),D*np.linspace(0,2.1,17),1-D*np.linspace(0,2.1,17)])
        floor=100.
        for left,right in zip(rr,rr[1:]):
            a=self.generating(z,np.full(n,left))[0];b=self.generating(z,np.full(n,right))[0]
            floor=min(floor,((b-a)/(right-left)).min())
        return floor


def map_points(a,b,ds,pts):
    x,y=a.xy(pts);h=a.height(x);m=a.column(x);out=np.empty_like(pts)
    lower=y<=h
    for k,disk in enumerate(ds):
        use=lower if k==0 else ~lower
        if not np.any(use):continue
        r=y[use]/h[use] if k==0 else (m[use]-y[use])/(m[use]-h[use])
        if min(r)<-5e-6 or max(r)>1+5e-6:raise ValueError('input disk radial coordinate')
        U,R=disk.angular(disk.x.p(x[use]),np.clip(r,0,1))
        angle=disk.y.inv(U); hh=b.height(angle);mm=b.column(angle)
        out[use]=b.points(angle,R*hh if k==0 else mm-R*(mm-hh))
    return out


def physical(model,t,n):
    c,sec=model.get(float(t));b,ray,j=model.model.site(float(t),n)
    X,N,D,B,_=old.lat.prior.base.surface(charts.SimpleNamespace(B=(b.B@c)[:,:,None]),ray,sec)
    return X,D@j


def radial(a,p):
    x,y=a.xy(p);height=a.height(x);m=a.column(x)
    return np.where(y<=height,y/height,(m-y)/(m-height))


def support(a,p,c,cap):
    q=np.maximum(0.,1.-np.sum((p-c)**2,axis=1)/(2-2*np.cos(cap)))**4
    r=radial(a,p)
    return q*S((r-.025)/.08)*(1-S((r-.79)/.15))


def physical_trial(times,sites,frames,positions,jets,g0,wh,a):
    positions=np.asarray(positions);jets=np.asarray(jets)
    grams=old.lat.tr(jets)@jets
    def prices(J):
        G=old.lat.tr(J)@J
        lam=np.linalg.eigvalsh(wh@G@old.lat.tr(wh))
        return np.max(abs(np.log(np.maximum(lam,1e-28))),axis=-1)
    before=prices(jets)
    r=radial(a,sites);allowed=(r>.18)&(r<.74)
    addresses=[]
    for flat in np.argsort(-before[:,allowed].ravel()):
        it,k=np.unravel_index(flat,before[:,allowed].shape);j=np.flatnonzero(allowed)[k]
        if it==0:continue
        if any(abs(times[it]-times[ii])<.31 and sites[j]@sites[jj]>.84 for ii,jj in addresses):continue
        addresses.append((it,j))
        if len(addresses)==6:break
    delta=np.zeros_like(jets);moves=np.zeros_like(positions);controls=[]
    for it,j in addresses:
        J=jets[it,j];G=J.T@J;ginv=np.linalg.inv(G)
        C=.5*J@ginv@(g0[j]-G)@ginv@J.T
        C/=max(1.,np.linalg.norm(C,ord=2)/.34)
        cap=.36;c=sites[j]
        h=support(a,sites,c,cap);dh=[]
        step=3e-6
        for k in range(2):
            v=frames[:,:,k]
            dh.append((support(a,np.cos(step)*sites+np.sin(step)*v,c,cap)-support(a,np.cos(step)*sites-np.sin(step)*v,c,cap))/(2*step))
        dh=np.asarray(dh).T
        # A single continuous temporal bump; both the old mark vectors and the entire rim stay fixed.
        half=min(.32,float(times[it]));tk=np.maximum(0.,1-((times-times[it])/half)**2)**4
        diff=(positions-positions[:,j,None,:])@C.T
        moves+=tk[:,None,None]*h[None,:,None]*diff
        delta+=tk[:,None,None,None]*(h[None,:,None,None]*(C@jets)+diff[:,:,:,None]*dh[None,:,None,:])
        controls.append((it,j,cap,half,*C.ravel()))
    rows=[]
    for step in (0.,1.,.5,.25,.125,.0625):
        val=prices(jets+step*delta)
        rows.append((step,val.max(),val[:,allowed].max(),np.quantile(val,.95),np.linalg.norm(step*moves,axis=-1).max()))
    print('TRUE TWO-DISK INTERIOR PHYSICAL POSITION TRIALS',rows,flush=True)
    return np.asarray(controls),np.asarray(rows)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=Path(sys.argv[2]),Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    model=old.Actual(root,cfg);sparse=np.load(next(root.rglob('sparse-directed-two-step-marked-physical-witnesses.npz')))
    marks=old.lat.unit(sparse['material']);base=old.marked_base(marks);times=np.linspace(0,1,cfg['times'])
    shapes=[charts.Shape(model,base,float(t),cfg) for t in times]
    common=np.max([a.lengths for a in shapes],axis=0)*1.005
    for s in shapes:s.clock(common)
    first=shapes[0];seed=old.lat.loop.joint.sphere(cfg['level'])[0]@Rotation.from_rotvec([.088,-.175,.039]).as_matrix()
    # Add the true material directions entering the two signed endpoint witnesses.
    sites=np.vstack([seed,marks]);frames=old.lat.loop.core.frames(sites)
    _,baseJ=physical(model,0.,sites);G0=old.lat.tr(baseJ)@baseJ;wh=np.linalg.inv(np.linalg.cholesky(G0))
    initial=physical(model,0.,marks)[0]
    rec=[];hot=[];maps=[];delta=[];positions=[];alljets=[]
    for t,b in zip(times,shapes):
        if t==0:
            rec.append([0,0,0,0,1,0,0,0]);hot.append(sites[0]);maps.append(sites.copy());delta.append([0,0]);positions.append(physical(model,0.,sites)[0]);alljets.append(baseJ);continue
        ds=[Disk(first,b,k) for k in range(2)];floor=min(d.sampled_positive() for d in ds)
        if floor<.015:
            for attempt in range(14):
                for d in ds:d.delta*=.5
                floor=min(d.sampled_positive() for d in ds)
                if floor>=.015:break
        if floor<=0:raise ValueError(('sampled radial fold',t,floor,[d.delta for d in ds]))
        mapped=map_points(first,b,ds,sites);world,J=physical(model,t,mapped)
        H=[];relative=[]
        for h in [cfg['fd'],cfg['fd']/2]:
            V=[]
            for j in range(2):
                v=frames[:,:,j]
                plus=map_points(first,b,ds,np.cos(h)*sites+np.sin(h)*v)
                minus=map_points(first,b,ds,np.cos(h)*sites-np.sin(h)*v)
                tangent=np.einsum('nji,nj->ni',old.lat.loop.core.frames(mapped),(plus-minus)/(2*h))
                V.append(np.einsum('nij,nj->ni',J,tangent))
            mat=np.stack(V,axis=2)
            gram=old.lat.tr(mat)@mat
            rel=wh@gram@old.lat.tr(wh)
            eig=np.linalg.eigvalsh(rel)
            H.append(np.log(np.maximum(eig,1e-26)));relative.append(eig)
        g=np.max(np.abs(H[-1]),axis=1);j=np.argmax(g);mark=float(np.max(np.linalg.norm(mapped[-len(marks):]-marks,axis=1)))
        markp=physical(model,t,mapped[-len(marks):])[0]
        sgn=old.lat.old.signed_values(initial,markp,sparse['weights']) if t==1 else [np.nan,np.nan]
        rec.append([t,g[j],np.max(abs(np.prod(relative[-1],axis=1)-1)),np.max(abs(H[0]-H[-1])),floor,mark,*sgn])
        hot.append(sites[j]);maps.append(mapped);delta.append([d.delta for d in ds]);positions.append(world);alljets.append(mat)
        print('ACTUAL FULL TWO-DISK MATERIAL MAP',t,rec[-1],delta[-1],flush=True)
    controls,trials=physical_trial(times,sites,frames,positions,alljets,G0,wh,first)
    np.savez_compressed(out/'both-complete-genuine-physical-disk-registrations-and-shear-contacts.npz',times=times,
        physical_controls=controls,physical_trial_prices=trials,common_arc_clocks=common,sites=sites,image=maps,prices=rec,hot=hot,widths=delta,protected=sparse['indices'])
    print('FULL DISK TRIAL THROUGH THE ACTUAL CERTIFIED SPARSE MATERIAL MARKS',len(marks),len(sites),flush=True)


if __name__=='__main__':
    main()
