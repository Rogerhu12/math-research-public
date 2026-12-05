"""Single global material chart on each true compact-elbow sphere, including its two regular poles."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline, PchipInterpolator
from scipy.linalg import block_diag, null_space, solve
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from scipy.spatial.distance import pdist

import r938_retime_the_most_compact_elbow_at_the_initial_endpoint_and_trade_full_circular_radius_for_real_meridian_length as src

A=src.A
XC=src.CUT/A
TAU=2*np.pi
CONTROLS=np.array([.48129,.47482,.45526,.42214,.37458,.31121,.22998,.12780,0.])


def gauss(edges,n):
    r,w=np.polynomial.legendre.leggauss(n)
    d=np.diff(edges)[:,None]/2
    return (edges[:-1,None]+d*(1+r)).ravel(),(d*w).ravel()


def material_angle(x,order,kind=0):
    x=np.ravel(x);modes=np.repeat(np.arange(order+1),2)[1:]
    phase=np.arange(2*order+1)%2==0
    phase[0]=False
    return modes**kind*np.cos(x[:,None]*modes+kind*np.pi/2-phase*np.pi/2)


def source_breaks():
    grid=np.array([0,src.ref.EPS,.08,src.ref.XC-src.ref.WIDTH/2,src.ref.XC+src.ref.WIDTH/2,.97,1-src.ref.EPS,1])
    b=(src.D/2+src.L*grid)/A
    return np.unique(np.r_[-XC,-b[::-1],0,b,XC])


class PolarDomain:
    def __init__(self):
        e=src.el.profiles.EPS
        q=np.linspace(0,e,129)
        rad=src.el.CAP_RAD-src.el.CAP_STATE(q)[:,1]
        # Beyond the onset the physical radius is exactly cos(q-e/2) in unit cap coordinates.
        from scipy.integrate import cumulative_simpson
        x=np.r_[0,cumulative_simpson(1/rad,x=q)]
        self.x0=x[-1];self.small=PchipInterpolator(x,q)
    def material(self,x):
        xx=np.ravel(x);a=np.abs(xx);outer=a>XC
        s=A*np.clip(xx,-XC,XC);rho=np.full(len(xx),A)
        if np.any(outer):
            h=a[outer]-XC;e=src.el.profiles.EPS
            u=np.arctan(np.sinh(np.minimum(40,h-self.x0+np.arcsinh(np.tan(e/2)))))+e/2
            early=h<=self.x0
            u[early]=self.small(h[early])
            rr=np.cos(u-e/2)
            if np.any(early):rr[early]=src.el.CAP_RAD-src.el.CAP_STATE(u[early])[:,1]
            rho[outer]=A*rr/src.el.CAP_RAD
            s[outer]=np.sign(xx[outer])*(src.CUT+A*u/src.el.CAP_RAD)
        return s,rho,outer


class Sphere:
    def __init__(self,t,resolution):
        self.t=t;self.body=src.Circular(.08,.97);self.polar=PolarDomain()
        z=t*8;j=min(int(z),7);b=src.el.smoother(z-j)[0]
        self.ext=(1-b)*CONTROLS[j]+b*CONTROLS[j+1];self.drop=self.body.radius_drop(self.ext)
        self.order=resolution['order'];self.scale=1.
        layer=source_breaks()
        uniform=np.linspace(-XC,XC,resolution['radial']+1)
        # Multiplicity three over a quintic still keeps the inverse material map C2.
        knots=np.sort(np.r_[[-XC]*6,[XC]*6,uniform[1:-1],np.repeat(layer[1:-1],3)])
        # The middle knot can coincide with the odd symmetric layout; consolidate its multiplicity.
        unique,count=np.unique(knots,return_counts=True)
        count[1:-1]=np.minimum(count[1:-1],3)
        knots=np.repeat(unique,count);n=len(knots)-6
        self.spline=BSpline(knots,np.eye(n),5)
        self.maps=[];self.keys=np.repeat(np.arange(self.order+1),2)[1:]
        for k in range(self.order+1):
            ends=self.spline(np.array([-XC,XC]));d1=self.spline(np.array([-XC,XC]),1);d2=self.spline(np.array([-XC,XC]),2)
            bc=np.array([d1[0]-k*ends[0],d2[0]-k*k*ends[0],d1[1]+k*ends[1],d2[1]-k*k*ends[1]])
            if k==0:bc=np.vstack([bc,ends[0]])
            # Rescale rows independently because the shoulder spans 0.0009 true arclength.
            bc=bc/np.linalg.norm(bc,axis=1)[:,None]
            self.maps.append(null_space(bc,rcond=5e-14))
        x,wx=gauss(unique,resolution['quad']);nu=4*self.order+20;u=np.arange(nu)*TAU/nu
        X,U=np.meshgrid(x,u,indexing='ij');X=X.ravel();U=U.ravel()
        E,G=self.baseforms(X,U);p=np.sqrt(G/E);q=1/p
        bx=self.spline(x,1);bv=self.spline(x);ang=material_angle(u,self.order);da=material_angle(u,self.order,1)
        DX=[];DU=[];tail=[]
        for j,k in enumerate(self.keys):
            N=self.maps[k]
            DX.append(((bx@N)[:,None,:]*ang[None,:,j,None]).reshape(len(X),-1))
            DU.append(((bv@N)[:,None,:]*da[None,:,j,None]).reshape(len(X),-1))
            edge=self.spline(np.array([-XC,XC]))@N
            tail.append(np.pi*k*(edge.T@edge))
        dx=np.ascontiguousarray(np.concatenate(DX,axis=1));du=np.ascontiguousarray(np.concatenate(DU,axis=1))
        wt=np.repeat(wx,nu)*TAU/nu
        B=dx.T@((wt*p)[:,None]*dx)+du.T@((wt*q)[:,None]*du)+block_diag(*tail)
        rhs=np.column_stack([dx.T@(wt*(1-p)),du.T@(wt*(1-q))])
        sc=1/np.sqrt(np.diag(B));V=solve(sc[:,None]*B*sc[None,:],sc[:,None]*rhs,assume_a='pos')*sc[:,None]
        self.coeff=[];i=0
        for k in self.keys:
            N=self.maps[k];self.coeff.append(N@V[i:i+N.shape[1]]);i+=N.shape[1]
        self.coeff=np.stack(self.coeff,axis=1)
        self.ends=self.spline(np.array([-XC,XC]))@self.coeff.reshape(n,-1)
        self.ends=self.ends.reshape(2,-1,2)
        self.mean=self.spline(0.)@self.coeff[:,0,:]
        self.breaks=unique
        # The scaled correction is still a single field with its two polar tails.
        # Positive sampled determinant is an engineering guard and is reported as such.
        tested=np.unique(np.r_[unique,(unique[1:]+unique[:-1])/2,np.linspace(-XC-12,XC+12,233)])
        angular=(np.arange(81)+.081)*TAU/81
        X,U=np.meshgrid(tested,angular,indexing='ij')
        minimum=None
        for fac in [1.,.9,.75,.55,.35,.2,.08,0.]:
            self.scale=fac
            J=self.chart(X.ravel(),U.ravel())[1]
            minimum=float(np.min(np.linalg.det(J)))
            if minimum>.025:break
        self.det=minimum
    def baseforms(self,x,u):
        s,rho,outer=self.polar.material(x)
        E,G=self.body.metric(self.body.sections(s),s,u,self.t*np.pi,self.ext,self.drop)
        return np.where(outer,rho*rho,A*A*E),np.where(outer,rho*rho,G)
    def chart(self,x,u):
        x=np.ravel(x);u=np.ravel(u)
        ang=material_angle(u,self.order);da=material_angle(u,self.order,1)
        m=len(x);F=np.empty((m,2));Fx=np.empty((m,2));Fu=np.empty((m,2))
        inside=np.abs(x)<=XC
        for mask,sg in [(inside,0),(x>XC,1),(x<-XC,-1)]:
            if not mask.any():continue
            a=ang[mask];b=da[mask]
            if sg==0:
                def rad(k):
                    z=self.spline(x[mask],k)@self.coeff.reshape(len(self.coeff),-1)
                    return z.reshape(-1,len(self.keys),2)
                v=rad(0);w=rad(1)
            else:
                v=np.exp((XC-sg*x[mask,None])*self.keys)[:,:,None]*self.ends[int(sg>0)][None,:,:]
                w=-sg*self.keys[None,:,None]*v
            F[mask]=np.einsum('ni,nij->nj',a,v);Fx[mask]=np.einsum('ni,nij->nj',a,w)
            Fu[mask]=np.einsum('ni,nij->nj',b,v)
        Y=np.stack([x,u],axis=1)+self.scale*(F-self.mean)
        J=np.eye(2)[None,:,:]+self.scale*np.stack([Fx,Fu],axis=2)
        return Y,J
    def inverse(self,w,v):
        target=np.column_stack([w,v]);x=target.copy()
        for it in range(28):
            y,J=self.chart(x[:,0],x[:,1]);err=y-target
            before=np.linalg.norm(err,axis=1)
            if before.max()<2e-11:break
            d=np.linalg.solve(J,err[:,:,None])[:,:,0];factor=np.ones(len(x))
            pending=before>2e-11
            for line in range(11):
                if not pending.any():break
                loc=np.flatnonzero(pending)
                trial=x[loc]-factor[loc,None]*d[loc];yy,_=self.chart(trial[:,0],trial[:,1])
                ok=np.linalg.norm(yy-target[loc],axis=1)<before[loc]
                x[loc[ok]]=trial[ok];pending[loc[ok]]=False;factor[loc[~ok]]*=.5
        yy,J=self.chart(x[:,0],x[:,1]);res=float(np.max(np.abs(yy-target)))
        if res>2e-6:raise RuntimeError(f'global inverse residual {res:.7g}')
        return x,J,res
    def pull(self,w,u,az=0.,tz=0.):
        x,J,err=self.inverse(w+tz,u+az);E,G=self.baseforms(x[:,0],x[:,1]);K=np.linalg.inv(J)
        I=E[:,None,None]*K[:,0,:,None]*K[:,0,None,:]+G[:,None,None]*K[:,1,:,None]*K[:,1,None,:]
        s,_,_=self.polar.material(x[:,0]);X=self.body.true_jets(s,x[:,1]-np.pi*self.t/2,self.t,self.ext,self.drop,'symmetric')[0]
        return X,I,err

def conformal_map(points,c,scale):
    n2=np.einsum('ni,ni->n',points,points)
    den=1-2*(points@c)+(c@c)*n2
    if np.any(den<.2):raise RuntimeError('special conformal pole')
    return scale*(points-c[None,:]*n2[:,None])/den[:,None],scale/den


def scalar_density(g):
    return .25*np.log(np.linalg.det(g))


def controls(z,t,protected):
    if t==0:return 0.,0.,np.zeros(3),1.
    tz,az,cx,cy,cz,g=z;c=np.array([cx,cy,cz])
    scale=np.exp(g)
    if protected:scale*= (1+7.732*np.linalg.norm(c))**2
    return tz,az+np.pi*t/2,c,scale


def reference_fit(frames,cfg,out):
    from scipy.ndimage import map_coordinates
    nv=cfg['fit_angular'];ws=np.linspace(-XC-4,XC+4,cfg['fit_radial'])
    uv=np.arange(nv)*TAU/nv;W,U=np.meshgrid(ws,uv,indexing='ij')
    maps=[]
    for j,frame in enumerate(frames):
        X,g,err=frame.pull(W.ravel(),U.ravel())
        shape=W.shape;sig=scalar_density(g).reshape(shape)
        maps.append([np.pad(a,((0,0),(2,2)),mode='wrap')
            for a in [sig,*[X[:,k].reshape(shape) for k in range(3)]]])
    R,V=np.meshgrid(ws[3:-3:2],uv[::2],indexing='ij')
    R=R.ravel();V=V.ravel()
    def values(mp,frame,z,protected):
        dw,dv,c,scale=controls(z,frame.t,protected)
        grid=np.array([(R+dw-ws[0])/(ws[1]-ws[0]),((V+dv)%TAU)/(TAU/nv)+2])
        sig,x,y,z=[map_coordinates(f,grid,order=1,mode='nearest',prefilter=False) for f in mp]
        _,k=conformal_map(np.column_stack([x,y,z]),c,scale)
        return sig+np.log(k)
    results={}
    for tag,prot in [('ambient',False),('tube',True)]:
        z=np.zeros((len(frames),6));costs=[]
        lo=[-.65,-.9,-.045,-.045,-.045,0 if prot else -.14];hi=[.65,.9,.045,.045,.045,.16]
        for turn in range(cfg['passes']):
            cur=np.array([values(mp,f,v,prot) for mp,f,v in zip(maps,frames,z)])
            target=(np.max(cur,axis=0)+np.min(cur,axis=0))/2
            for j in range(1,len(z)):
                def res(v):
                    delta=values(maps[j],frames[j],v,prot)-target
                    return np.r_[delta+.70*delta**3,.0005*v]
                sol=least_squares(res,np.clip(z[j],np.array(lo)+1e-9,np.array(hi)-1e-9),
                    bounds=(lo,hi),max_nfev=cfg['iterations'],ftol=8e-7,xtol=4e-7)
                z[j]=sol.x
            val=np.array([values(mp,f,v,prot) for mp,f,v in zip(maps,frames,z)])
            costs.append(float(np.max(np.ptp(val,axis=0))))
        results[tag]=z
        print('CONFORMAL_FIT',tag,json.dumps(costs),flush=True)
    results['base']=np.zeros((len(frames),6))
    np.savez_compressed(out/'physical_and_material_controls.npz',**results)
    return results


def read_grid(frames,par,tag,w,u):
    forms=[];data=[];maxres=0
    for f,v in zip(frames,par):
        dw,dv,c,l=controls(v,f.t,tag=='tube')
        X,g,err=f.pull(w,u,dv,dw)
        Y,omu=conformal_map(X,c,l)
        I=g*omu[:,None,None]**2;forms.append(I)
        vals=np.linalg.eigvalsh(I)
        data.append(dict(scale=float(l),c=c.tolist(),local_anisotropy=float(np.max(vals[:,1]/vals[:,0])),
                         world_displacement=float(np.linalg.norm(Y-X,axis=1).max())))
        maxres=max(maxres,err)
    g=np.mean(np.array(forms)[::2],axis=0)
    V=np.linalg.inv(np.linalg.cholesky(g));vt=np.swapaxes(V,1,2)
    for f,h,row in zip(frames,forms,data):
        val=np.linalg.eigvalsh(V@h@vt)
        e=np.maximum(abs(val[:,0]-1),abs(val[:,1]-1));i=int(np.argmax(e))
        row.update(error=float(e[i]),worst_point=[float(w[i]),float(u[i])],
                   min_eigen=float(val.min()),max_eigen=float(val.max()))
    return data,maxres


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);times=cfg['times'];frames=[]
    for t in times:
        f=Sphere(t,cfg['basis']);frames.append(f)
        np.savez_compressed(out/('polar_chart_'+str(len(frames))+'.npz'),
            knots=f.spline.t,k=f.spline.k,coeff=f.coeff,mean=f.mean,scale=f.scale,ext=f.ext,drop=f.drop,t=t)
        print('HODGE_CHART',t,f.ext,f.drop,f.scale,f.det,flush=True)
    fit=reference_fit(frames,cfg,out);res={}
    for j,(nx,nu) in enumerate(cfg['grids']):
        wv=np.r_[np.linspace(-XC-4,XC+4,nx)+.001*j,-XC-9,XC+9,0]
        uv=TAU*(np.arange(nu)+.173*j)/nu
        W,U=np.meshgrid(wv,uv,indexing='ij');wlist=[W.ravel()];ulist=[U.ravel()]
        # Include the registered material locations of both sides of the narrow shoulders from every true time.
        for frame in frames:
            edge=source_breaks()
            e=np.unique(np.r_[edge,(edge[1:]+edge[:-1])/2])
            XX,UU=np.meshgrid(e,uv[::max(1,nu//14)],indexing='ij')
            y,_=frame.chart(XX.ravel(),UU.ravel())
            wlist.append(y[:,0]);ulist.append(y[:,1]-frame.t*np.pi/2)
        w=np.concatenate(wlist);u=np.concatenate(ulist)
        for tag,z in fit.items():
            dd,err=read_grid(frames,z,tag,w,u)
            res[str(j)+'_'+tag]=dict(rows=dd,inverse=err,points=len(w),worst=max(q['error'] for q in dd))
            print('HODGE_ACTUAL_WORLD',j,tag,res[str(j)+'_'+tag]['worst'],err,flush=True)
            (out/'summary.json').write_text(json.dumps(res,indent=2)+'\n')
    for tag,z in fit.items():
        end=[]
        for f,v in zip(frames, z):
            _,_,c,k=controls(v,f.t,tag=='tube')
            ps=f.body.true_jets(np.array([-src.RAD,src.RAD]),np.zeros(2),f.t,f.ext,f.drop,'symmetric')[0]
            ps,_=conformal_map(ps,c,k);end.append(float(np.linalg.norm(ps[0]-ps[1])))
        res[tag+'_ends']=dict(polar_chords=end,marked_lower=abs(end[-1]-end[0])/2,
            hausdorff_lower_using_original_compact_bound=max(0.,(end[-1]-7.311404)/2))
    res['registration_scope']='Two whole polar charts with harmonic tails, numerical determinant samples and inverse residual; one analytic mean of the five even time tensor functions evaluated at both layouts. Protected controls interpolate with the proven two-sided ball transfer. Physical D0 remains the exact compact base.'
    (out/'summary.json').write_text(json.dumps(res,indent=2)+'\n')
    print('HODGE_ENDPOINTS',json.dumps({k:v for k,v in res.items() if k.endswith('_ends')}),flush=True)

if __name__=='__main__':main()
