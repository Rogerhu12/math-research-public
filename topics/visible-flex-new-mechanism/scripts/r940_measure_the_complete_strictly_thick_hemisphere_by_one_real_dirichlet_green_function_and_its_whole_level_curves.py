"""Price the complete hemisphere by its Dirichlet Green levels on genuinely curved meridional and planar elements."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.spatial import Delaunay, cKDTree

from rounded_disk_source import RoundedReleasedDisk


QUAD=[(np.ones(3)/3,.225)]
for A,B,W in ((.059715871789770,.470142064105115,.132394152788506),(.797426985353087,.101286507323456,.125939180544827)):
    for j in range(3):
        Q=np.full(3,B);Q[j]=A;QUAD.append((Q,W))


def emit(tag,**data):
    print(tag,json.dumps(data,allow_nan=False),flush=True)


class PhysicalHemisphere:
    def __init__(self,obj,na,rows,step,meridional_rows=None):
        self.obj=obj;self.P=obj.period;self.na=na;ds=self.P/na
        s=np.arange(na)*ds
        self.ys=np.unique(np.r_[np.linspace(0,obj.strip_start,rows),np.linspace(obj.strip_start,obj.strip_start+obj.strip_width,rows//3),
                  obj.H, obj.H+obj.epsilon,obj.H+np.linspace(obj.epsilon,obj.fillet_length-obj.epsilon,rows),
                  obj.H+obj.fillet_length])
        if meridional_rows is not None:
            self.ys=np.asarray(meridional_rows,dtype=float)
            if self.ys[0]!=0 or np.any(np.diff(self.ys)<=0):raise ValueError("meridional stations must increase from zero")
        self.f=[];self.kind=[];self.Xref=[]
        ids=np.arange(len(self.ys)*na).reshape(-1,na)
        def append(face, xy, kind):
            face=np.asarray(face).reshape(-1,3);self.f.append(face)
            self.kind.append(np.full(len(face),kind,int));self.Xref.append(np.asarray(xy).reshape(-1,3,2))
        yy,ss=np.meshgrid(self.ys[:-1],s,indexing='ij')
        y1=np.broadcast_to(self.ys[1:,None],ss.shape)
        a=ids[:-1];b=np.roll(a,-1,axis=1);d=ids[1:];c=np.roll(d,-1,axis=1)
        unit=lambda x,y:np.stack((x,y),axis=-1)
        A=unit(ss,yy);B=unit(ss+ds,yy);C=unit(ss+ds,y1);D=unit(ss,y1)
        append(np.stack((a,b,c),-1),np.stack((A,B,C),-2),0)
        append(np.stack((a,c,d),-1),np.stack((A,C,D),-2),0)
        nr=len(self.ys);last=ids[-1];self.boundary=ids[0];v=nr*na
        z0,_,_=obj.gamma(s);Z,T=obj.waist_complex(s)
        self.top=(Z[:,0]-obj.depth*T[:,0])
        self.fac=.962;inside=self.fac*self.top
        ins=np.arange(v,v+na)
        A=unit(s,np.ones(na));B=unit(s+ds,np.ones(na));C=unit(s+ds,np.zeros(na));D=unit(s,np.zeros(na))
        append(np.stack((last,np.roll(last,-1),np.roll(ins,-1)),-1),np.stack((A,B,C),-2),1)
        append(np.stack((last,np.roll(ins,-1),ins),-1),np.stack((A,C,D),-2),1)
        ix=np.arange(-max(abs(inside.real))-step,max(abs(inside.real))+step,step)
        iz=np.arange(-max(abs(inside.imag))-step,max(abs(inside.imag))+step,step*np.sqrt(3)/2)
        xx,zz=np.meshgrid(ix,iz);xx[::2]+=step/2
        q=(xx+1j*zz).ravel()
        to_xy=lambda w:np.stack((w.real,w.imag),axis=-1)
        inside_xy=to_xy(inside);inside_hull=Delaunay(inside_xy)
        q=q[(inside_hull.find_simplex(to_xy(q))>=0)&(abs(q)>1.3*step)]
        q=q[cKDTree(inside_xy).query(to_xy(q))[0]>.46*step]
        theta=np.arange(16)*2*np.pi/16
        core=(step*np.array([1/16,1/8,1/4,1/2,1.0])[:,None]*np.exp(1j*theta)).ravel()
        plume=np.r_[inside,q,core,0j];mesh=Delaunay(to_xy(plume))
        target={tuple(sorted((i,(i+1)%na))) for i in range(na)}
        if {tuple(sorted(map(int,e))) for e in mesh.convex_hull}!=target:raise ArithmeticError('planar inner-ring boundary lost')
        tri=mesh.simplices
        append(v+tri,to_xy(plume)[tri],2)
        self.pole=v+len(plume)-1;self.size=self.pole+1
        self.f=np.concatenate(self.f);self.kind=np.concatenate(self.kind);self.Xref=np.concatenate(self.Xref)
        self.jac=self.Xref[:,1:]-self.Xref[:,:1]
        self.Jmin=np.inf
        self.waist_heights=np.broadcast_to(self.ys[:,None],ids.shape).ravel()

    def metric(self,i,bc):
        i=np.asarray(i);q=self.Xref[i]
        pt=np.einsum('...j,fjk->fk',bc,q) if np.ndim(bc)==1 else np.einsum('fj,fjk->fk',bc,q)
        kind=self.kind[i];y=pt[:,1]
        g=np.zeros((len(i),2,2));g[:,0,0]=1.;g[:,1,1]=1.
        for tp in (0,1):
            take=kind==tp
            if not np.any(take):continue
            s=pt[take,0];v=y[take]
            ss,rev=np.unique(s,return_inverse=True)
            Z,N=self.obj.waist_complex(ss);Z=Z[rev];N=N[rev]
            k=-np.real(Z[:,3]*np.conj(N[:,0]))
            if tp==0:
                wall=v<=self.obj.H
                u=np.clip((v-self.obj.strip_start)/self.obj.strip_width,0,1);x=2*u-1
                w=self.obj.amplitude*(1-x*x)**3;wp=-12*self.obj.amplitude*x*(1-x*x)**2/self.obj.strip_width
                a=1+w*k;b=np.sqrt(1+wp**2)
                if np.any(~wall):
                    uu=v[~wall]-self.obj.H;depth=np.zeros(len(uu))
                    for lo,hi,func in self.obj.sections:
                        hit=(uu>=lo-1e-14)&(uu<=hi+1e-14)
                        if np.any(hit):depth[hit]=func(uu[hit])[0]
                    a[~wall]=1-depth*k[~wall];b[~wall]=1.
                g[take,0,0]=a*a;g[take,1,1]=b*b
            else:
                B=Z[:,0]-self.obj.depth*N[:,0]
                Bs=(1-self.obj.depth*k)*Z[:,1]
                fac=self.fac;na=self.na;d=self.P/na;ja=np.floor(s/d).astype(int);x=s/d-ja;ja%=na
                C=fac*((1-x)*self.top[ja]+x*self.top[(ja+1)%na])
                Cs=fac*(self.top[(ja+1)%na]-self.top[ja])/d
                T=v*Bs+(1-v)*Cs;U=B-C
                g[take,0,0]=abs(T)**2;g[take,1,1]=abs(U)**2
                g[take,0,1]=g[take,1,0]=np.real(T*np.conj(U))
        J=self.jac[i]
        gm=J@g@J.swapaxes(1,2)
        det=gm[:,0,0]*gm[:,1,1]-gm[:,0,1]**2
        self.Jmin=min(self.Jmin,float(det.min()))
        if np.any(det<=0):raise ArithmeticError('nonpositive curved metric')
        return gm,det

    def solve(self):
        F=self.f;m=len(F);idx=np.arange(m);local=np.zeros((m,3,3));self.face_area=np.zeros(m)
        d=np.array([[-1.,-1.],[1.,0.],[0.,1.]])
        for bc,wt in QUAD:
            G,det=self.metric(idx,bc);jac=.5*np.sqrt(det)*wt;self.face_area+=jac
            inv=np.linalg.inv(G)
            local+=jac[:,None,None]*(d@inv@d.T)
        K=coo_matrix((local.ravel(),(np.repeat(F,3,axis=1).ravel(),np.tile(F,(1,3)).ravel())),shape=(self.size,self.size)).tocsc()
        free=np.setdiff1d(np.arange(self.size),self.boundary);rhs=np.zeros(self.size);rhs[self.pole]=2*np.pi
        self.u=np.zeros(self.size);self.u[free]=spsolve(K[free][:,free],rhs[free])
        r=K@self.u-rhs
        self.report=dict(nodes=self.size,elements=len(F),components=[int(np.sum(self.kind==j)) for j in (0,1,2)],area=float(self.face_area.sum()),
            pole_value=float(self.u[self.pole]),interior_min=float(np.min(self.u[free])),linear_residual=float(np.max(abs(r[free]))),
            outer_flux=float(-r[self.boundary].sum()),minimum_metric_determinant=float(self.Jmin))
        self.fu=self.u[F];self.u_grad=self.fu[:,1:]-self.fu[:,:1]
        self.low=self.fu.min(axis=1);self.high=self.fu.max(axis=1)
        return self.report

    def trace(self,t):
        ids=np.flatnonzero((self.low<t)&(self.high>t))
        u=self.fu[ids];edges=[];e=np.eye(3)
        for j in range(3):
            a,b=u[:,j],u[:,(j+1)%3];hit=(a<t)!=(b<t)
            xi=np.flatnonzero(hit);frac=(t-a[hit])/(b[hit]-a[hit])
            at=np.full((len(u),3),np.nan)
            at[xi]=(1-frac[:,None])*e[j]+frac[:,None]*e[(j+1)%3]
            edges.append(at)
        count=np.zeros(len(u),int);ends=np.empty((2,len(u),3))
        for at in edges:
            ok=np.flatnonzero(np.isfinite(at[:,0]))
            ends[count[ok],ok]=at[ok];count[ok]+=1
        if np.any(count!=2):raise ArithmeticError('missing level edge')
        D=ends[1,:,1:]-ends[0,:,1:];grad=self.u_grad[ids]
        FL=LL=AA=0.;gmin=np.inf;gmax=0.
        for x,w in ((.5-np.sqrt(.15),5/18),(.5,4/9),(.5+np.sqrt(.15),5/18)):
            bc=(1-x)*ends[0]+x*ends[1];G,det=self.metric(ids,bc);inv=np.linalg.inv(G)
            dl=np.sqrt(np.einsum('ni,nij,nj->n',D,G,D))
            g=np.sqrt(np.einsum('ni,nij,nj->n',grad,inv,grad))
            LL+=w*dl.sum();FL+=w*(dl*g).sum();AA+=w*(dl/g).sum()
            gmin=min(gmin,float(g.min()));gmax=max(gmax,float(g.max()))
        # A level entirely above the actual frozen |y| <= 1.09 band admits full-circle physical variations.
        vref=self.Xref[ids,:,1]
        free=bool(np.all((self.kind[ids]!=0)|(vref.min(axis=1)>1.09)))
        return [FL,LL,AA,gmin,gmax,float(free)]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:P=float(z['period'])
    obj=RoundedReleasedDisk(root,P,cfg)
    for i,(na,nv,space) in enumerate(cfg['green_levels']):
        objm=PhysicalHemisphere(obj,na,nv,space);rep=objm.solve()
        xmax=min(11.,float(objm.u[objm.pole])*.985)
        nlevel=cfg['level_resolution'];t=(np.arange(nlevel)+.5)*xmax/nlevel
        val=np.array([objm.trace(x) for x in t]);dt=xmax/nlevel
        fl,le,ar,mins,maxs,free=val.T
        local=fl*ar-le**2
        if local.min() < -1e-9:raise ArithmeticError('level Cauchy inequality')
        track=np.flatnonzero((free>0)&(np.abs(fl-2*np.pi)<.04)&(t<5))
        if not len(track):track=np.flatnonzero((free>0)&(t<5))
        if not len(track):raise ArithmeticError('no complete free Green level located')
        probe=int(track[np.argmax(le[track]*maxs[track]-2*np.pi)])
        for size in (nlevel//2,nlevel):
            if size==nlevel: ff,ll,aa=fl,le,ar
            else:
                tc=(np.arange(size)+.5)*xmax/size
                ff,ll,aa=np.array([objm.trace(x) for x in tc]).T[:3]
            dh=xmax/size
            rep['coarea_'+str(size)]=dict(raw_area_flux_price=float(2*np.pi*rep['area']-dh*np.sum(ll**2)),
                positive_level_price=float(dh*np.sum(ff*aa-ll**2)),captured_area=float(dh*aa.sum()))
        rep.update(free_level_peak=dict(level=float(t[probe]),length=float(le[probe]),flux=float(fl[probe]),g_range=[float(mins[probe]),float(maxs[probe])],
            negative_trace_price=float(2*np.pi-le[probe]*maxs[probe]),positive_trace_price=float(2*np.pi-le[probe]*mins[probe])),
            max_flux_error_between_point_one_and_three=float(np.max(abs(fl[(t>.1)&(t<3)]-2*np.pi))))
        emit('ONE_REAL_GREEN_AND_COMPLETE_PHYSICAL_LEVEL_COAREA',**rep)
        np.savez_compressed(out/f'complete-physical-Green-levels-and-flat-roof-raw-{i}.npz',field=objm.u,faces=objm.f,material_nodes=objm.Xref,
            area=objm.face_area,kind=objm.kind,levels=t,prices=val,physical_report=json.dumps(rep),period=P)


if __name__=='__main__':main()
