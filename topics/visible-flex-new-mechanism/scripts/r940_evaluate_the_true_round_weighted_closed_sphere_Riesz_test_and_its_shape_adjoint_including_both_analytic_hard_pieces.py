"""Neumann half of the actual round-weighted closed-sphere Green test, with the full real waist and polar fillings."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from all_soft_release import H,C
from true_two_ends import screen,wall_screen


def stable_sech(x):
    e=np.exp(-np.abs(x));return 2*e/(1+e*e)


class TraceField:
    def __init__(self,q,kind,height,aliases):
        self.n=len(q);self.kind=kind;self.height=height;self.fq=np.fft.fft(q)
        self.k=np.arange(-aliases*self.n,aliases*self.n+1)
        self.idx=self.k%self.n;self.m=abs(self.k)
        self.interp=np.sinc(self.k/self.n)**2

    def evaluate(self,t,off):
        m=self.m;non=m>0;n=self.n
        if self.kind=='pole':
            a=np.exp(-m*t);b=-m*a;base=t;der=1.
        else:
            a=np.empty(len(m));b=np.empty(len(m));hh=self.height
            a[~non]=t/hh;b[~non]=1/hh;z=m[non]
            et=np.exp(-z*(hh-t));den=-np.expm1(-2*z*hh)
            a[non]=et*(-np.expm1(-2*z*t))/den;b[non]=z*et*(1+np.exp(-2*z*t))/den
            base=0.;der=0.
        fac=self.interp*np.exp((2j*np.pi*off/n)*self.k)
        def collapse(c):
            return np.bincount(self.idx,weights=c.real,minlength=n)+1j*np.bincount(self.idx,weights=c.imag,minlength=n)
        D=[collapse(fac*a),collapse(1j*self.k*fac*a),collapse(fac*b)]
        v=[np.fft.ifft(z*self.fq).real for z in D]
        return D,(v[0]+base,v[1],v[2]+der)

    @staticmethod
    def transpose(D,vals):
        return np.fft.ifft(sum(np.conj(z)*np.fft.fft(v) for z,v in zip(D,vals))).real


class AnalyticEnds:
    def __init__(self,u,n,hh,rows,extent,aliases,orientation):
        self.orientation=orientation
        self.n=n;self.h=2*np.pi/n;self.extent=extent;self.rows=[]
        nextid=len(u)
        def allocate():
            nonlocal nextid
            arr=np.arange(nextid,nextid+n);nextid+=n;return arr
        for kind,values,heights in (
            ('waist',u[:n],hh*(1.-np.linspace(1.,0.,rows+1)**1.45)),
            ('pole',u[-n:],extent*np.linspace(0.,1.,2*rows+1)**1.60)):
            ids=([allocate() for t in heights[:-1]]+[np.arange(n)]) if kind=='waist' else ([np.arange(len(u)-n,len(u))]+[allocate() for t in heights[1:]])
            field=TraceField(values,kind,hh,aliases)
            for l,(t,hi) in enumerate(zip(heights,heights[1:])):
                v=hi-t;h=self.h
                A,B=ids[l:l+2];Ap=np.roll(A,-1);Bp=np.roll(B,-1)
                for i,(ix,grad,nodes) in enumerate(((np.stack([A,Ap,Bp],axis=1),np.array([[-1/h,0],[1/h,-1/v],[0,1/v]]),np.array([[0,0],[1,0],[1,1]])),
                                                     (np.stack([A,Bp,B],axis=1),np.array([[0,-1/v],[1/h,0],[-1/h,1/v]]),np.array([[0,0],[1,1],[0,1]])))):
                    self.rows.append((kind,field,t,v,h,ix,grad,nodes))
            if kind=='pole':self.last=ids[-1]
        self.total_nodes=nextid
        self.tail_given_trace=np.sqrt(2*np.pi)*.07*(1+3*C*.07**2)*np.exp(-np.min(u[-n:])-2*extent)

    def stiffness(self):
        rr=[];cc=[];vv=[]
        for _,_,t,v,h,ids,B,_ in self.rows:
            rr.append(np.repeat(ids,3,axis=1).ravel());cc.append(np.tile(ids,(1,3)).ravel())
            vv.append(np.broadcast_to((h*v/2)*(B@B.T),(self.n,3,3)).ravel())
        rr.append(np.repeat(self.last,self.n));cc.append(np.tile(self.last,self.n))
        vv.append(screen(self.n)[0].ravel())
        return np.concatenate(rr),np.concatenate(cc),np.concatenate(vv)

    def work(self,psi=None,quad=3):
        n=self.n;rhs=np.zeros(self.total_nodes)
        traces={'pole':np.zeros(n),'waist':np.zeros(n)};hmin={'pole':np.inf,'waist':np.inf}
        weights=np.full((1,3),1/3) if quad==1 else (np.eye(3)/2+np.full((3,3),1/6))
        for kind,field,t,v,h,ids,B,points in self.rows:
            P=psi[ids]@B if psi is not None else None
            for off,y in weights@points:
                tt=t+y*v;D,(U,ux,ut)=field.evaluate(tt,off)
                speed=np.hypot(ux,ut);hmin[kind]=min(hmin[kind],np.min(speed))
                if speed.min()<1e-10:raise ArithmeticError(('vanishing continued Green derivative',kind,tt,speed.min()))
                physical=.07*np.exp(-tt)*(1+3*C*.07**2*np.exp(-2*tt)) if kind=='pole' else H/field.height
                alpha=self.orientation[kind]*h*v/(2*len(weights))*physical*stable_sech(U)/speed
                if P is None:
                    integrand=np.column_stack((-ut,ux))@B.T
                    for l in range(3):np.add.at(rhs,ids[:,l],alpha*integrand[:,l])
                else:
                    prod=ux*P[:,1]-ut*P[:,0]
                    a=-alpha*np.tanh(U)*prod
                    bx=alpha*(P[:,1]-prod*ux/speed**2);by=alpha*(-P[:,0]-prod*ut/speed**2)
                    traces[kind]+=TraceField.transpose(D,(a,bx,by))
        return (traces if psi is not None else rhs),hmin


def closed_test(z,rows=36,extent=8.,aliases=6,gradient=True):
    V,F,u=z['V'],z['F'],z['u'];s=z['s'];n=len(s)
    hh=2*np.pi*H/((s[1]-s[0])*n)
    L=len(V)
    orientation={}
    for name,start,fac in (('waist',0,1),('pole',L-n,-1)):
        sign=np.zeros(n,dtype=int)
        for k in range(3):
            i,j=F[:,k]-start,F[:,(k+1)%3]-start
            on=(i>=0)&(j>=0)&(i<n)&(j<n)
            i,j=i[on],j[on];forward=(j-i)%n==1;back=(i-j)%n==1
            np.add.at(sign,i[forward],1);np.add.at(sign,j[back],-1)
        if np.any(sign!=sign[0]) or abs(sign[0])!=1:raise ArithmeticError(('inconsistent actual material cut orientation',name,sign.tolist()))
        orientation[name]=int(fac*sign[0])
    ends=AnalyticEnds(u,n,hh,rows,extent,aliases,orientation)
    X=V[F];a=X[:,1]-X[:,0];b=X[:,2]-X[:,0];cross=np.cross(a,b);da=np.linalg.norm(cross,axis=1)
    if np.min(da)<=0:raise ArithmeticError('zero physical free cell')
    area=da/2;B=np.stack((np.cross(a-b,cross),np.cross(b,cross),np.cross(cross,a)),axis=1)/da[:,None,None]**2
    uv=u[F];du=uv-uv[:,:1];P=np.einsum('nij,ni->nj',B,du);speed=np.linalg.norm(P,axis=1)
    if np.min(speed)<1e-12:raise ArithmeticError('vanishing free Green derivative')
    D=(np.roll(du,1,axis=1)-np.roll(du,-1,axis=1))/2
    kt=area[:,None,None]*(B@B.swapaxes(1,2))
    r=np.repeat(F,3,axis=1).ravel();c=np.tile(F,(1,3)).ravel();kg=coo_matrix((kt.ravel(),(r,c)),shape=(L,L)).tocsc()
    er,ec,ea=ends.stiffness();N=ends.total_nodes
    K=coo_matrix((np.r_[kt.ravel(),ea],(np.r_[r,er],np.r_[c,ec])),shape=(N,N)).tocsc()
    del er,ec,ea,r,c,kt,X,a,b,cross
    # Only the additive Neumann constant is removed. Both internal cut circles are free.
    lu=splu(K[1:,1:]);values=[];phi=None;report={}
    for order in (1,3):
        wts=np.full((1,3),1/3) if order==1 else (np.eye(3)/2+np.full((3,3),1/6))
        cr=stable_sech(uv@wts.T).mean(axis=1)
        hs,minimum=ends.work(quad=order)
        hs[:L]+=np.bincount(F.ravel(),weights=(D*(cr/speed)[:,None]).ravel(),minlength=L)
        if abs(float(hs.sum()))>2e-10:raise ArithmeticError(('constant Neumann compatibility',hs.sum()))
        phi=np.r_[0.,lu.solve(hs[1:])];res=np.max(abs(K@phi-hs));value=float(phi@hs)
        if not np.isfinite(value) or value<0 or res>2e-7:raise ArithmeticError(('full weak solve',value,res))
        # J_full=(2 hemispheres) times half the upper Neumann work.
        values.append(value);report.update(test_residual=res,hard_minimum_coordinate_speed=minimum)
    report.update(signed_hard_cuts=orientation,full_sphere_prices=values,soft_nodes=L,all_upper_nodes=N,hard_radial_rows=rows,angular_aliases_each_side=aliases,
                  conformal_tail_extent=extent,upper_tail_dual_bound_given_discrete_traces=ends.tail_given_trace,
                  free_minimum_physical_speed=float(speed.min()),quadrature_change=values[1]-values[0])
    if not gradient:return values[-1],phi,None,report
    del K,lu
    dp=phi[F]-phi[F][:,:1];M=np.sum(D*dp,axis=1)
    Q=np.einsum('nij,ni->nj',B,dp);bP=np.einsum('nij,nj->ni',B,P);bQ=np.einsum('nij,nj->ni',B,Q)
    qu=uv@wts.T;sech=stable_sech(qu);dc=(-sech*np.tanh(qu))@wts/len(wts)
    loc=cr[:,None]*(np.roll(dp,-1,axis=1)-np.roll(dp,1,axis=1))/(2*speed[:,None])
    loc-=((cr*M)/speed**3)[:,None]*bP
    loc+=((M/speed)[:,None])*dc
    ru=np.bincount(F.ravel(),weights=loc.ravel(),minlength=L)
    hr,_=ends.work(psi=phi,quad=3);ru[:n]+=hr['waist'];ru[-n:]+=hr['pole']
    edge=np.arange(L-n,L);belt=np.arange(n)
    kg+=coo_matrix((np.r_[screen(n)[0].ravel(),wall_screen(n,hh)[0].ravel()],
                    (np.r_[np.repeat(edge,n),np.repeat(belt,n)],np.r_[np.tile(edge,n),np.tile(belt,n)])),shape=kg.shape).tocsc()
    p=splu(kg).solve(ru);report['original_harmonic_adjoint']=float(np.max(abs(kg@p-ru)))
    S=np.einsum('nij,ni->nj',B,p[F]-p[F][:,:1]);bS=np.einsum('nij,nj->ni',B,S)
    direct=(cr*M/speed**3)[:,None,None]*bP[:,:,None]*P[:,None,:]
    direct+=area[:,None,None]*(bQ[:,:,None]*Q[:,None,:]-.5*np.sum(Q*Q,axis=1)[:,None,None]*B)
    direct-=area[:,None,None]*(np.sum(P*S,axis=1)[:,None,None]*B-bP[:,:,None]*S[:,None,:]-bS[:,:,None]*P[:,None,:])
    G=2*np.stack([np.bincount(F.ravel(),weights=direct[:,:,j].ravel(),minlength=L) for j in range(3)],axis=1)
    report['fixed_hard_translation_power']=G.sum(axis=0).tolist()
    return values[-1],phi,G,report
