"""Repair the actual inter-time focal peak by local normal Hessians, preserving the attained prefix and initial metric."""
from pathlib import Path
import json
import sys
import numpy as np
from r940_compose_the_two_attained_physical_time_segments_and_the_positive_material_disks_and_track_their_true_full_cap_extrema import Connected,unique,report,shape_price
from r940_cover_the_entire_registered_material_disk_with_two_independent_physical_spline_fields_against_both_finite_gram_pencils import disk_jets,price
from r940_join_the_two_attained_worlds_along_the_true_waist_homotopy_and_correct_the_interior_phases_in_one_fixed_material_metric import normalized

def time_weight(t,start,center,fall):
    x=np.clip((t-start)/(center-start),0,1)
    a=x**3*(10-15*x+6*x*x)
    z=max(0.,(t-center)/fall)
    return a*max(0.,1-z*z)**3

def field(site,load):
    norm=np.array(load['normal']);Q=np.array(load['hessian']);z0=np.array(load['center'])
    rad=np.array(load['radii']);rot=np.array([[z0[0],-z0[1]],[z0[1],z0[0]]])/np.linalg.norm(z0)
    A=(rot/rad**2)@rot.T
    z,p,q,xx,xy,yy=disk_jets(site.Q.sites,site.Z.S.world.d,slice(None))
    v=z-z0
    g=v@Q;value=(g*v).sum(axis=1)/2
    B=v@A;k=np.maximum(0.,1-(B*v).sum(axis=1))
    cut=k**4;dc=-8*k[:,None]**3*B
    hc=48*k[:,None,None]**2*B[:,:,None]*B[:,None,:]-8*k[:,None,None]**3*A
    gs=cut[:,None]*g+value[:,None]*dc
    H=cut[:,None,None]*Q+value[:,None,None]*hc+g[:,:,None]*dc[:,None,:]+dc[:,:,None]*g[:,None,:]
    val=(value*cut)[:,None]*norm
    tang=gs[:,:,None]*norm
    return normalized(val,tang,H[:,:,:,None]*norm,np.stack((p,q),axis=1),np.stack((xx,xy,yy),axis=1))

class Cycle:
    def __init__(self,root,aux):
        self.Z=Connected(root,aux);S=self.Z.S;self.a=S.T;self.b=S.extended
        res=report(aux,'actual-spatial-time-exchange.json')
        self.j=res['selected'][-1];self.params=res['options'][self.j]
        self.chart_fraction=float(np.load(unique(aux,'selected-spatial-and-material-coupling.npz'))['chart_fraction'])
        seed=next(pk for j,rank,pk in res['audited'] if j==self.j)
        self.seeds=np.asarray(seed['1']+seed['0'])
    def evaluate(self,t,y,u,loads):
        site=self.Z.sample(y,u);X=site.at(t,*self.params)
        for h in loads:X+=time_weight(t,self.a,h['t'],h['fall'])*field(site,h)
        return site,X
    def propose(self,t,y,u,loads,h,clip,fall):
        site,X=self.evaluate(t,np.array([y]),np.array([u]),loads)
        _,T,H=site.Q.disk(X);T=T[0];H=H[0]
        g=T@T.T;L=np.linalg.inv(np.linalg.cholesky(g))
        N=np.cross(T[0],T[1]);N/=np.linalg.norm(N)
        II=H@N
        vals,v=np.linalg.eigh(L@II@L.T);r=self.Z.S.world.D/10
        i=np.argmax(abs(vals));j=1-i
        new=vals.copy();new[i]=np.sign(vals[i])*min(abs(vals[i]),clip/r)
        if new[i]==0:return None
        new[j]=vals.prod()/new[i]
        if abs(new[j])>max(abs(vals[j]),clip/r):new[j]=vals[j]
        Li=np.linalg.inv(L);delta=Li@(v*(new-vals))@v.T@Li.T
        rad=np.sqrt(1-y);hard=np.sqrt(1-self.Z.S.window[0])
        hr=min(h,.46*(hard-rad));ht=min(2*h,.90*np.sqrt(max(0.,hard**2-(rad+hr)**2)))
        if min(hr,ht)<2e-5:return None
        shape=dict(t=float(t),fall=float(fall),center=[float(rad*np.cos(u)),float(rad*np.sin(u))],
            radii=[float(hr),float(ht)],normal=N.tolist(),hessian=delta.tolist(),old=(r*vals).tolist(),desired=(r*new).tolist())
        add=field(site,shape)
        _,T1,H1=site.Q.disk(X+add)
        check=np.linalg.eigvalsh(L@(H1[0]@N)@L.T)*r
        if max(abs(check-np.sort(r*new)))>3e-10 or max(abs((T1[0]-T).ravel()))>1e-11:raise ArithmeticError(('true local curvature installation',check,new))
        return shape

class Table:
    def __init__(self,c,n,m,nt,shift):
        self.c=c
        seed=c.seeds
        ys=np.unique(np.clip(np.r_[0.,(np.arange(n)+shift)/n,np.arange(0,512,9)/512,1-4e-7,*[v[2]+np.array([-.012,-.004,0.,.004,.012]) for v in seed]],0.,1-4e-7))
        us=np.unique(np.r_[2*np.pi*(np.arange(m)+.31*shift)/m,*[v[3]+np.array([-.07,-.022,0.,.022,.07]) for v in seed]]%(2*np.pi))
        self.ts=np.unique(np.clip(np.r_[np.linspace(c.a,c.b,nt),seed[:,1]],c.a,c.b))
        y,u=np.meshgrid(ys,us,indexing='ij');self.y=y.ravel();self.u=u.ravel()
        self.sites=[]
        for i in range(0,len(self.y),144):
            sl=slice(i,i+144);self.sites.append(c.Z.sample(self.y[sl],self.u[sl]))
        self.left=np.concatenate([o.Q.left for o in self.sites])
        self.x=np.stack([np.concatenate([o.at(t,*c.params) for o in self.sites]) for t in self.ts])
    def delta(self,load):
        delta=np.concatenate([field(o,load) for o in self.sites])
        return np.asarray([time_weight(t,self.c.a,load['t'],load['fall']) for t in self.ts])[:,None,None,None]*delta
    def scan(self,X,balls=False):
        rows=[];hot=[];cost=0.
        for t,x in zip(self.ts,X):
            row,e,f=price(np.stack((self.left,x)),self.c.Z.S.world.D/10,balls)
            j=int(f[1].argmax());i=int(e.argmax());hot.append([float(f[1,j]),float(t),float(self.y[j]),float(self.u[j])])
            cost+=np.maximum(0,f[1]-.995).dot(np.maximum(0,f[1]-.995))
            ep=self.sites[0].ep
            P0=self.c.Z.frame(0,*self.c.params,ep);P=np.linalg.inv(np.linalg.cholesky(P0@P0.T))@self.c.Z.frame(t,*self.c.params,ep)
            pole=float(max(abs(np.linalg.eigvalsh(P@P.T)-1)))
            row.update(peak=max(row['peak'],pole),t=float(t),where=[float(self.y[i]),float(self.u[i])] if row['peak']>=pole else [1.,0.])
            rows.append(row)
        return max(hot),cost,max(v['peak'] for v in rows),rows

def maximize(c,loads,seed):
    t,y,u=seed[1:]
    best=0.
    for l in range(7):
        a=.58**l
        tv=np.unique(np.clip(t+a*.0005*np.arange(-1,2),c.a,c.b))
        yv=np.unique(np.clip(np.r_[y+a*.007*np.arange(-1,2),np.floor(512*y)/512,np.ceil(512*y)/512],0.,1-4e-7))
        uv=(u+a*.045*np.arange(-1,2))%(2*np.pi)
        yy,uu=np.meshgrid(yv,uv,indexing='ij');yy=yy.ravel();uu=uu.ravel();ans=[]
        for tt in tv:
            site,x=c.evaluate(tt,yy,uu,loads);_,_,f=price(np.stack((site.Q.left,x)),c.Z.S.world.D/10)
            j=int(f[1].argmax());ans.append((float(f[1,j]),float(tt),float(yy[j]),float(uu[j])))
        best,t,y,u=max(ans)
    return [best,t,y,u]

def registered_peaks(c,loads,spots):
    y,u=np.meshgrid((np.arange(22)+.31)/22,2*np.pi*(np.arange(32)+.23)/32,indexing='ij')
    y=np.r_[y.ravel(),[p[2] for p in spots]];u=np.r_[u.ravel(),[p[3] for p in spots]]
    times=np.unique(np.r_[np.linspace(c.a,c.b,14),[p[1] for p in spots]])
    results=[]
    for t in times:
        ch=c.Z.ch;C=c.chart_fraction*c.Z.coeff(t);peak=0.
        for j in range(0,len(y),120):
            yy=y[j:j+120];uu=u[j:j+120];original=c.Z.S.patch(yy,uu)
            T0=original.disk(original.left)[1];L=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
            z,B,g=ch.fields(yy,uu);v=B@C
            Y=yy-2*np.einsum('ij,ij->i',z,v)-np.einsum('ij,ij->i',v,v)
            U=uu+np.arctan2(z[:,0]*v[:,1]-z[:,1]*v[:,0],np.einsum('ij,ij->i',z,z+v))
            site,X=c.evaluate(t,Y,U,loads);T=site.Q.disk(X)[1];E=L@(np.eye(2)+g@C)@T
            peak=max(peak,float(abs(np.linalg.eigvalsh(E@E.swapaxes(1,2))-1).max()))
        P0=c.Z.frame(0,*c.params,site.ep);P=np.linalg.inv(np.linalg.cholesky(P0@P0.T))@(np.eye(2)+ch.d0@C)@c.Z.frame(t,*c.params,site.ep)
        results.append((float(t),max(peak,float(abs(np.linalg.eigvalsh(P@P.T)-1).max()))))
    return results

def main(root,aux,out):
    out.mkdir(exist_ok=True);c=Cycle(root,aux)
    tab=Table(c,46,65,11,.31);X=tab.x.copy();loads=[];work=[]
    hot,cost,g,rows=tab.scan(X);orig=hot
    for it in range(9):
        exact=maximize(c,loads,hot)
        if exact[0]<.9985:break
        if exact[1]<=c.a+2e-10:break
        opts=[]
        for h in (.023,.045,.078):
            for goal in (.991,.996):
                p=c.propose(*exact[1:],loads,h,goal,.004)
                if p is None:continue
                delta=tab.delta(p);new,val,gram,_=tab.scan(X+delta)
                if gram>g+.00012 or new[0]>hot[0]+2e-6:continue
                if new[0]<hot[0]-1e-7 or val<cost-.000000001:opts.append((new[0]+.002*val,gram,p,new,val))
        if not opts:break
        _,g,p,hot,cost=min(opts,key=lambda x:(x[0],x[1]));X+=tab.delta(p);loads.append(p)
        work.append([exact,hot,cost,g])
        (out/'actual-local-normal-hessians-working.json').write_text(json.dumps(loads))
        print('PHYSICAL NORMAL HESSIAN REPAIR',work[-1],flush=True)
    del tab,X
    fine=Table(c,77,97,21,.637);Y=fine.x.copy();base=fine.scan(Y,True);times=[]
    for j,p in enumerate(loads):
        Y+=fine.delta(p)
    hot,cost,g,rows=fine.scan(Y,True)
    seeds=[hot]+[v.tolist() for v in c.seeds[:4]]+[w[1] for w in work]
    tests=[maximize(c,loads,q) for q in seeds];focal=max([hot[0]]+[v[0] for v in tests])
    ordinary=max(z[0] for v in rows for z in v['held_ordinary_and_opposite'])
    opp=min(z[1] for v in rows for z in v['held_ordinary_and_opposite'])
    reg=registered_peaks(c,loads,tests)
    result=dict(registered_metric=max(v for t,v in reg),registered_terminal=reg[-1][1],attained_end=c.b,fixed_initial=True,work=work,loads=loads,before=base[:3],
        focal=focal,ordinary=ordinary,opposite=opp,new_interval_metric=g,extrema=tests,
        as_physical_parent=bool(focal<1 and ordinary<1.000003 and opp>.999997),
        unmodified_prefix=c.a,spatial_sites=len(fine.y),time_sites=len(fine.ts))
    (out/'actual-local-curvature-repair-of-the-registered-forward-cap.json').write_text(json.dumps(result))
    print('INDEPENDENT PHYSICAL CURVATURE REPAIR',json.dumps(result),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
