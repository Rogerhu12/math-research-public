"""Keep the certified R433 annulus and move the complementary three charts with true seam conditions."""
import argparse,hashlib,importlib.util,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly,BSpline
from scipy.linalg import cholesky,solve_triangular
from scipy.sparse.linalg import LinearOperator,lsmr

sp=importlib.util.spec_from_file_location('half',Path(__file__).with_name('3f95_short_waist_three_form_closed_positions.py'))
W=importlib.util.module_from_spec(sp);sp.loader.exec_module(W)
H=W.H
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def angular(c,u,order):
    k=np.arange(c.shape[-2]);A=np.exp(1j*np.outer(k,u))*((1j*k)**order)[:,None]
    A[1:]*=2
    return np.einsum('...kc,ku->...uc',c,A,optimize=True).real


class Closed:
    def __init__(self,body,old,front,width,decay=0.,jetwidths=(1.,1.,1.)):
        self.arc=W.Arc(body);self.body=body
        with np.load(front,allow_pickle=False) as f:
            self.front=BPoly.from_derivatives(f['v'],f['coef'])
            self.v0=float(f['v'][0]);k=f['coef'].shape[-2]
            F=f['coef'][0].copy();last=f['coef'][-1].copy();v=f['v'].copy()
            delta=-311/880453727150931968
            # This independent realization has the identical exact rational adjustment.
            from fractions import Fraction as Q
            assert Q(last[1,0,2].real)*Q(400,391)-Q(last[2,0,2].real)==Q(-311,880453727150931968)
            self.last_h=v[-1]-v[-2]
            self.seam=BPoly.from_derivatives([v[-2],1.],[[0,0,0],[0,0,delta]])
        self.q0=self.arc.at(5,np.array([self.v0]))[0]
        with np.load(old,allow_pickle=False) as f:
            q=f['q'];c=f['coef']
            c=np.pad(c,((0,0),(0,0),(0,k-c.shape[-2]),(0,0)))
            self.bare=BPoly.from_derivatives(q,c)
        e,_,_,_,Ev=H.metric(body,5,[self.v0]);a=e[0]
        F[2]=(F[2]-(Ev[0]/(2*a*a))*F[1])/(a*a)
        F[1]/=a
        delta=F-np.stack([self.bare(self.q0,j) for j in range(3)])
        self.gaps=np.max(np.linalg.norm(delta,axis=-1),axis=1)
        self.widths=self.q0*width/np.sqrt(1+(decay*np.arange(k))**2)
        self.jetwidths=jetwidths
        self.delta=delta

    def qcoeff(self,q,j):
        r=self.bare(q,j)
        for a,coef in enumerate(((0,0,0,10,-15,6),(0,0,0,-4,7,-3),(0,0,0,.5,-1,.5))):
            H=self.widths*self.jetwidths[a]
            t=1+(q[:,None]-self.q0)/H;mask=t>0
            d=np.polynomial.polynomial.polyder(coef,j)
            f=np.polynomial.polynomial.polyval(np.maximum(0,t),d)*H**(a-j)*mask
            r+=f[:,:,None]*self.delta[a]
        return r

    def xjets(self,j,x,u,h=0.):
        flip=j<3;k=5-j if flip else j;t=(1-x) if flip else x
        q=self.arc.at(k,t);alpha,f,_,_,Ev=H.metric(self.body,k,t)
        outside=(t>=self.v0) if k==5 else np.zeros(len(x),bool)
        s=-1 if flip else 1;rows=[]
        for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            y=np.empty((len(x),len(u),3))
            i=~outside
            if i.any():
                data=angular(self.qcoeff(q[i],a),u-h,b)
                if a==1:data*=s*alpha[i,None,None]
                if a==2:
                    data*=alpha[i,None,None]**2
                    data+=(Ev[i]/(2*alpha[i]))[:,None,None]*angular(self.qcoeff(q[i],1),u-h,0)
                y[i]=data
            if outside.any():
                v=t[outside];data=angular(self.front(v,a),u-h,b)
                if b==0:
                    valid=v>=1-self.last_h
                    data[valid,:,2]+=self.seam(v[valid],a)[:,None]
                y[outside]=s**a*data
            cs,sn=np.cos(h),np.sin(h);R=np.array([[cs,sn,0],[-sn,cs,0],[0,0,-1 if flip else 1]])
            rows.append(y@R)
        base=np.stack(rows,axis=-2)
        if j in (1,4):
            r=self.body.ref
            base+=r._jets(j,x,u,0.,None,True)-r._jets(j,x,u,0.,None,False)
        return base


class Shape:
    def __init__(self,model,spans,modes):
        self.model=model;self.spans=spans;self.modes=modes;self.L=model.q0
        k=np.r_[np.zeros(5),np.linspace(0,1,spans+1),np.ones(5)]
        self.b=BSpline(k,np.eye(len(k)-6),5)
        self.columns=[(0,0),(0,2)]+[(3*m,a) for m in range(1,modes+1) for a in range(3)]
        n=len(k)-6;self.T=[]
        for _,axis in self.columns:
            M=np.zeros((n,n-4))
            if axis<2:
                M[0,0]=M[1,0]=1;M[2:-3,1:]=np.eye(n-5)
            else:
                M[1,0]=1;M[2,0]=3;M[3:-3,1:n-5]=np.eye(n-6)
            self.T.append(M)
        self.shape=(n-4,len(self.columns));self.size=np.prod(self.shape)

    def factors(self,q,u,order):
        # All vector angular arrays live in the moving Cartesian cylindrical frame.
        radial={};angulars={}
        for d in range(order+1):
            v=self.b(q/self.L,d)/self.L**d
            radial[d]=np.stack([v@T for T in self.T],axis=-1)
            A=[]
            for k,ax in self.columns:
                co=np.cos(k*u);si=np.sin(k*u);zero=0*co
                if ax==0:z=((co,zero,zero),(-k*si,co,zero),(-(k*k+1)*co,-2*k*si,zero))[d]
                elif ax==1:z=((zero,si,zero),(-si,k*co,zero),(-2*k*co,-(k*k+1)*si,zero))[d]
                else:z=((zero,zero,co),(zero,zero,-k*si),(zero,zero,-k*k*co))[d]
                A.append(np.stack(z,axis=-1))
            angulars[d]=np.stack(A,axis=-1)
        return radial,angulars


class Grid:
    def __init__(self,S,count,nu,offset,order=2,include_ends=False):
        self.shape=S
        self.q=[];self.f=[]
        for j,end in ((3,1.),(4,1.),(5,S.model.v0)):
            t=(np.arange(count)+offset)/count*end
            if include_ends:t=np.unique(np.r_[0.,t,end])
            q=S.model.arc.at(j,t);self.q.extend(q);self.f.extend(H.metric(S.model.body,j,t)[1])
        self.q=np.array(self.q);self.f=np.array(self.f)
        u=(np.arange(nu)+offset)*2*np.pi/(3*nu)
        self.rad,self.ang=S.factors(self.q,u,order)
        R=np.stack((np.cos(u),np.sin(u)),axis=-1)
        def run(a,b):
            z=angular(S.model.qcoeff(self.q,a),u,b)
            return np.stack((z[...,0]*R[:,0]+z[...,1]*R[:,1],-z[...,0]*R[:,1]+z[...,1]*R[:,0],z[...,2]),axis=-1)
        self.pva=[run(a,b) for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        self.nu=nu

    def move(self,c,a,b):
        return np.einsum('rc,ukc->ruk',np.einsum('rnc,nc->rc',self.rad[a],c),self.ang[b],optimize=True)

    def back(self,D,a,b):
        rc=np.einsum('ruk,ukc->rc',D,self.ang[b],optimize=True)
        return np.einsum('rnc,rc->nc',self.rad[a],rc)

    def calc(self,c,full=False):
        P,V,U,A,H,D=self.pva
        v=V+self.move(c,1,0);u=(U+self.move(c,0,1))/self.f[:,None,None]
        dot=lambda a,b:np.einsum('...i,...i->...',a,b)
        e=dot(v,v)-1;f=dot(v,u);g=dot(u,u)-1
        err=(abs(e+g)+np.hypot(e-g,2*f))/2
        if not full:return np.stack((e,np.sqrt(2)*f,g),axis=-1),v,u,err
        n=np.cross(v,u);area=np.linalg.norm(n,axis=-1);n/=area[...,None]
        L=dot(n,A+self.move(c,2,0));M=dot(n,H+self.move(c,1,1))/self.f[:,None]
        K=dot(n,D+self.move(c,0,2))/self.f[:,None]**2
        tr=(L*(1+g)-2*M*f+K*(1+e))/area**2
        cur=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(L*K-M*M)/area**2)))/2
        ii,jj=np.unravel_index(np.argmax(err),err.shape)
        return [float(err.max()),float(cur.max()),float(self.q[ii]),int(jj),[float(e[ii,jj]),float(f[ii,jj]),float(g[ii,jj])]]


    def curvature_contacts(self,c,trial,limit):
        def physics(x):
            V=self.pva[1]+self.move(x,1,0);U=(self.pva[2]+self.move(x,0,1))/self.f[:,None,None]
            A=self.pva[3]+self.move(x,2,0);B=(self.pva[4]+self.move(x,1,1))/self.f[:,None,None]
            D=(self.pva[5]+self.move(x,0,2))/self.f[:,None,None]**2
            normal=np.cross(V,U);area=np.linalg.norm(normal,axis=-1);normal/=area[...,None]
            return V,U,A,B,D,normal,area
        dot=lambda a,b:np.einsum('...i,...i->...',a,b)
        v,u,A,B,D,N,area=physics(trial)
        l=np.sqrt(dot(v,v));b=dot(v,u)/l;m=area/l
        L=dot(A,N);M=dot(B,N);K=dot(D,N)
        ll=L/l**2;mm=(M/l-b*ll)/m;kk=(K-2*b*M/l+b*b*ll)/m**2
        tr=ll+kk;sg=np.where(tr>=0,1.,-1.)
        w=.5*np.arctan2(2*sg*mm,sg*(ll-kk))
        ray2=np.sin(w)/m;ray1=(np.cos(w)-b*ray2)/l
        cur=(abs(tr)+np.hypot(ll-kk,2*mm))/2
        # Include distinct spatial sectors even when the highest overshoot is confined to a single ring.
        candidates=set(np.argpartition(cur.ravel(),-48)[-48:].tolist())
        for r in range(0,len(cur),3):
            for k in range(0,self.nu,5):
                a=cur[r:r+3,k:k+5];i,j=np.unravel_index(np.argmax(a),a.shape)
                if a[i,j]>limit:candidates.add((r+i)*self.nu+k+j)
        ids=sorted(i for i in candidates if cur.ravel()[i]>limit)
        if not ids:return np.empty((0,self.shape.size)),np.empty(0)
        i,k=np.unravel_index(ids,cur.shape)
        V,U,A,B,D,N,area=physics(c)
        V,U,A,B,D,N,area=[t[i,k] for t in (V,U,A,B,D,N,area)]
        s=ray1[i,k];t=ray2[i,k];sign=sg[i,k]
        T=s[:,None]*V+t[:,None]*U;norm=np.linalg.norm(T,axis=1);s/=norm;t/=norm;T/=norm[:,None]
        acc=s[:,None]**2*A+2*(s*t)[:,None]*B+t[:,None]**2*D
        cur0=dot(acc,N);tangent=acc-cur0[:,None]*N
        pv=np.cross(U,tangent)/area[:,None]-2*(cur0*s)[:,None]*T
        pu=(np.cross(tangent,V)/area[:,None]-2*(cur0*t)[:,None]*T)/self.f[i,None]
        J=np.zeros((len(ids),*self.shape.shape))
        for a,b,cov in ((1,0,pv),(0,1,pu),(2,0,s[:,None]**2*N),
                        (1,1,(2*s*t/self.f[i])[:,None]*N),(0,2,(t/self.f[i])[:,None]**2*N)):
            jac=self.rad[a][i]*np.einsum('ki,kic->kc',cov,self.ang[b][k])[:,None,:]
            J+=jac
        return (sign[:,None,None]*J).reshape(len(ids),-1),limit-sign*cur0

    def direction(self,c,trust,iters,prices):
        y,v,u,err=self.calc(c);w=1+5*(err/max(err.max(),1e-15))**3;w=np.sqrt(w/w.mean())[:,:,None]
        S=self.shape;pre=[]
        for j,(k,ax) in enumerate(S.columns):
            r=self.rad[0][...,j];rv=self.rad[1][...,j];rr=self.rad[2][...,j]
            a=rv.T@rv+(k*k+1)*(r/self.f[:,None]).T@(r/self.f[:,None])
            a+=.0001*(rr.T@rr+(k+1)**4*(r/self.f[:,None]**2).T@(r/self.f[:,None]**2))
            pre.append(cholesky(a+1e-7*np.eye(a.shape[0]),lower=True))
        def scale(z,adj=False):
            z=z.reshape(S.shape)
            return np.column_stack([solve_triangular(L if adj else L.T,z[:,j],lower=adj,check_finite=False) for j,L in enumerate(pre)])
        def mv(z):
            d=scale(z);dv=self.move(d,1,0);du=self.move(d,0,1)/self.f[:,None,None]
            dot=lambda a,b:np.einsum('...i,...i->...',a,b)
            return (w*np.stack((2*dot(v,dv),np.sqrt(2)*(dot(u,dv)+dot(v,du)),2*dot(u,du)),axis=-1)).ravel()
        def rmv(z):
            s=(w*z.reshape(y.shape));a,b,d=np.moveaxis(s,-1,0)
            pv=2*a[:,:,None]*v+np.sqrt(2)*b[:,:,None]*u
            pu=(np.sqrt(2)*b[:,:,None]*v+2*d[:,:,None]*u)/self.f[:,None,None]
            return scale(self.back(pv,1,0)+self.back(pu,0,1),True).ravel()
        if not hasattr(self,'tested'):
            rng=np.random.default_rng(407);p=rng.normal(size=S.size);z=rng.normal(size=y.size)
            fda=(self.calc(c+1e-6*scale(p))[0]-self.calc(c-1e-6*scale(p))[0])*(w/2e-6)
            print('operator',np.linalg.norm(fda.ravel()-mv(p))/np.linalg.norm(fda),
                  abs(mv(p)@z-p@rmv(z))/(1+np.linalg.norm(z)*np.linalg.norm(mv(p))),flush=True);self.tested=True
        rawrhs=-(y*w).ravel();pr=[];bounds=[];all_directions=[]
        for level in range(prices+1):
            C=np.vstack(pr) if pr else np.empty((0,S.size));cw=.25
            def mat(z):
                m=mv(z)
                return np.r_[m,cw*C@scale(z).ravel()] if len(C) else m
            def rmat(z):
                dy=rmv(z[:y.size])
                return dy+cw*scale(C.T@z[y.size:],True).ravel() if len(C) else dy
            A=LinearOperator((y.size+len(C),S.size),matvec=mat,rmatvec=rmat)
            rhs=np.r_[rawrhs,cw*np.concatenate(bounds)] if bounds else rawrhs
            z=lsmr(A,rhs,damp=trust,atol=5e-9,btol=5e-9,maxiter=iters)
            proposal=scale(z[0]);all_directions.append(proposal)
            print('priced',level,len(C),z[1],z[2],z[3],self.calc(c+.65*proposal,True)[:2],flush=True)
            if level==prices:break
            fits,goals=self.curvature_contacts(c,c+.65*proposal,2.675)
            if not len(fits):break
            pos=fits@proposal.ravel();need=pos>np.maximum(0,goals/.65)
            if not need.any():break
            rows=fits[need];rhs=np.maximum(0,goals[need]/.65)
            pre_norm=np.array([np.linalg.norm(scale(row,True)) for row in rows])
            norm=np.maximum(1.,pre_norm/12)
            pr.append(rows/norm[:,None]);bounds.append(rhs/norm)
        return all_directions


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('parent','old','front','out'):p.add_argument(n,type=Path)
    p.add_argument('--expected',required=True);p.add_argument('--spans',type=int,default=30);p.add_argument('--modes',type=int,default=7)
    p.add_argument('--steps',type=int,default=5);p.add_argument('--iters',type=int,default=140);p.add_argument('--width',type=float,default=.55)
    p.add_argument('--trust',type=float,default=.5);p.add_argument('--prices',type=int,default=2)
    p.add_argument('--jet-widths',type=float,nargs=3,default=[1.,1.,1.])
    p.add_argument('--decay',type=float,default=0.)
    p.add_argument('--grid',type=int,default=49);p.add_argument('--angles',type=int,default=39);p.add_argument('--restart',type=Path)
    o=p.parse_args()
    with np.load(o.parent,allow_pickle=False) as f:
        co=f['c'].copy()
        if H.C.F.R.sha(co)!=o.expected:raise ValueError('seed')
        body=H.C.F.Outer(int(f['spans']),co)
    src=(digest(o.old),digest(o.front),o.expected,o.width,o.decay)
    if tuple(o.jet_widths)!=(1.,1.,1.):src=src+(tuple(o.jet_widths),)
    base=Closed(body,o.old,o.front,o.width,o.decay,o.jet_widths);space=Shape(base,o.spans,o.modes)
    train=Grid(space,o.grid,o.angles,.5);test=Grid(space,o.grid+12,o.angles+10,.173)
    c=np.zeros(space.shape)
    if o.restart:
        with np.load(o.restart,allow_pickle=False) as f:
            if str(f['src'])!=str(src) or f['c'].shape!=c.shape:raise ValueError('wrong actual chart/initial field')
            c[:]=f['c']
    for j in range(o.steps):
        old=np.array([train.calc(c,True)[:2],test.calc(c,True)[:2]])
        print('current',j,old.tolist(),'width',o.width,'fixed front interface',base.gaps.tolist(),flush=True)
        directions=train.direction(c,o.trust,o.iters,o.prices)
        choices=[]
        for d,step in ((dr,st) for dr in directions for st in (1.,.75,.5,.25,.125,.0625,.03125,.015625,.0078125)):
            trial=c+step*d
            rows=[g.calc(trial,True) for g in (train,test)]
            new=np.array([r[:2] for r in rows])
            if np.all(new[:,0]<old[:,0]) and np.all(new[:,1]<np.maximum(old[:,1]+1e-6,2.697)):
                choices.append((new[:,0].max(),step,rows,trial))
        if not choices:print('no passing full-chart step',flush=True);break
        _,a,rows,c=min(choices,key=lambda k:k[0])
        np.savez(o.out,c=c,src=str(src),spans=o.spans,modes=o.modes,target='R395-original-angular-mean-and-original-inner-marks')
        print('accepted',j+1,a,rows,'coefficient',H.C.F.R.sha(c),flush=True)
