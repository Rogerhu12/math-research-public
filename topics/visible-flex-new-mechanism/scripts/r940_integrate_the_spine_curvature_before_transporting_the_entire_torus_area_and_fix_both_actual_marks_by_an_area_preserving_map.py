"""Use spine primitives in a canonical area chart and an exact three-shear correction at both material marks."""
import json,time
from pathlib import Path
import numpy as np
from numpy.polynomial import chebyshev as ch
import conserved as M
f=M.f;V=M.V;L=M.L;R=M.R

class SpineIntegrals:
    def __init__(self,degree=14,order=30):
        self.degree=degree
        half=V/2;e=f.SMOOTH
        joins=[0.,f.SIDE,f.SIDE+e,half-e,half]
        self.cuts=np.unique(np.r_[joins,np.array(joins)+half,np.linspace(0,V,45)])
        cheb=np.cos(np.pi*(np.arange(order+1)+.5)/(order+1))
        self.coe=[];self.prefix=[np.zeros(2*(degree+1))]
        for a,b in zip(self.cuts[:-1],self.cuts[1:]):
            v=(a+b)/2+cheb*(b-a)/2
            co=ch.chebfit(cheb,self.slope(v)[0],order)
            prim=ch.chebint(co,scl=(b-a)/2,lbnd=-1.)
            self.coe.append(prim);self.prefix.append(self.prefix[-1]+ch.chebval(1.,prim))
        self.prefix=np.asarray(self.prefix)
    def slope(self,v):
        g,k,n=M.framejet(v);t=ch.chebvander(n[0],self.degree)
        d=ch.chebval(n[0],ch.chebder(np.eye(self.degree+1))).T*n[1][...,None]
        return np.concatenate([g[0][...,None]*t,k[0][...,None]*t],axis=-1),np.concatenate([g[1][...,None]*t+g[0][...,None]*d,k[1][...,None]*t+k[0][...,None]*d],axis=-1)
    def val(self,v):
        v=np.asarray(v);ix=np.clip(np.searchsorted(self.cuts,v,side='right')-1,0,len(self.coe)-1)
        Y=np.zeros((len(v),len(self.prefix[0])))
        for k in np.unique(ix):
            rows=ix==k;a,b=self.cuts[k:k+2]
            Y[rows]=self.prefix[k]+ch.chebval((2*v[rows]-a-b)/(b-a),self.coe[k]).T
        return Y

class AreaCoordinates:
    def __init__(self,time,bank,res=768):
        self.bank=bank;self.t=time;self.beta=.075*time;self.res=res
        N=bank.degree+1;eta=np.cos(np.pi*(np.arange(N)+.5)/N)[:,None]
        V0=np.linalg.inv(ch.chebvander(eta[:,0],bank.degree))
        theta=np.linspace(0,2*np.pi,res,endpoint=False);sn=np.sin(theta);cs=np.cos(theta)
        sb=np.sin(self.beta);cb=np.cos(self.beta)
        h=1-2*sb*eta*sn*cs-sb**2*(1-eta**2)*cs**2
        rc=M.RHO-R+M.AMP*cs**768;xc=(M.RHO-R)*cs+M.AMP*cs**769/769
        U=rc*np.sqrt(h)+R*cb/h
        B=xc*U+R*cb*rc*cs*(1-2*sb*eta*sn*cs)/h+R**2*cb**2*cs/h**1.5
        U=V0@U;B=V0@B
        area=2*np.pi*np.mean(bank.prefix[-1,:N]@U+bank.prefix[-1,N:]@B)
        ds=2*np.pi*np.mean(bank.prefix[-1,N:]@U)
        self.area=L*bank.prefix[-1,0];self.a=(self.area-area)/ds if time else 0.
        coef=np.concatenate([U,B+self.a*U])
        self.ft=np.fft.rfft(coef,axis=1)/res
        self.k=np.arange(1,res//2)
        # Normalize using the calculated integral at this fixed quadrature resolution.
        self.full=bank.prefix[-1]@self.ft;self.total=float(2*np.pi*self.full[0].real)
        nx,ny=f.ring(0.,np.array([(1+time)*L/4]))[6:8]
        self.anchor=np.pi/2 if time==0 else np.pi if time==1 else float(np.arctan2(ny[0],nx[0])%(2*np.pi))
        self.phase=np.exp(1j*self.k*self.anchor)
        self.grid=self.anchor+2*np.pi*np.arange(res+1)/res
        cf=np.zeros(res//2+1,dtype=complex);cf[1:-1]=self.full[1:-1]*self.phase/(1j*self.k)
        v=np.fft.irfft(cf,n=res)*res
        self.tab=(self.full[0].real*(self.grid-self.anchor)+np.r_[v,v[0]]-v[0])/self.total
        assert np.min(np.diff(self.tab))>0
    def angular(self,th,full=True):
        # The physical Fourier tail above 190 is negligible at both retained resolutions.
        z=np.exp(1j*np.outer(th,self.k))
        a=self.full[1:-1]
        q=(self.full[0].real*(th-self.anchor)+2*((z-self.phase)@(a/(1j*self.k))).real)/self.total
        dq=(self.full[0].real+2*(z@a).real)/self.total
        if not full:return q,dq
        ddq=2*(z@(a*(1j*self.k))).real/self.total
        ft=self.ft[:,1:-1].T
        C=self.ft[:,0].real+2*(z@ft).real
        Ct=2*(z@(ft*(1j*self.k[:,None]))).real
        Ctt=2*(z@(ft*(-self.k[:,None]**2))).real
        return q,dq,ddq,C,Ct,Ctt
    def coords(self,v,th,ac=None):
        if ac is None:ac=self.angular(th)
        q,dq,ddq,C,Ct,Ctt=ac
        B=self.bank.val(v);Bv,Bvv=self.bank.slope(v);bf=self.bank.prefix[-1]
        H=np.sum(B*C,axis=1);D=C@bf;Dt=Ct@bf
        p=H/D;pv=np.sum(Bv*C,axis=1)/D;pt=(np.sum(B*Ct,axis=1)-p*Dt)/D
        pvv=np.sum(Bvv*C,axis=1)/D;pvt=(np.sum(Bv*Ct,axis=1)-pv*Dt)/D
        ptt=(np.sum(B*Ctt,axis=1)-p*(Ctt@bf)-2*pt*Dt)/D
        n=len(v);J=np.zeros((n,2,2));NN=np.zeros((n,2,2,2))
        J[:,0,0]=pv;J[:,0,1]=pt;J[:,1,1]=dq
        NN[:,0,0,0]=pvv;NN[:,0,0,1]=NN[:,0,1,0]=pvt;NN[:,0,1,1]=ptt;NN[:,1,1,1]=ddq
        return np.stack([p,q],axis=1),J,NN
    def inverse(self,Y):
        p=np.mod(Y[:,0],1.);q=np.mod(Y[:,1],1.);th=np.interp(q,self.tab,self.grid)
        for _ in range(3):
            v,d=self.angular(th,False);th+=(q-v)/d
        ac=self.angular(th);C=ac[3];D=C@self.bank.prefix[-1]
        v=p*V;lo=v*0;hi=lo+V
        for _ in range(42):
            val=np.sum(self.bank.val(v)*C,axis=1)/D;diff=val-p
            if np.max(abs(diff))<2e-14:break
            slope=np.sum(self.bank.slope(v)[0]*C,axis=1)/D
            hi=np.where(diff>0,v,hi);lo=np.where(diff<0,v,lo)
            new=v-diff/slope
            v=np.where(abs(diff)<1e-15,v,np.where((new>=lo)&(new<=hi),new,(lo+hi)/2))
        dst,J,H=self.coords(v,th,ac)
        assert max(np.max(abs(dst[:,0]-p)),np.max(abs(dst[:,1]-q)))<3e-11
        return v,th,J,H

def shear(Y,J,H,i,f,fp,fpp):
    j=1-i;val=Y[:,j];dy=J[:,j].copy();ddy=H[:,j].copy()
    H[:,i]+=fp(val)[:,None,None]*ddy+fpp(val)[:,None,None]*dy[:,:,None]*dy[:,None,:]
    J[:,i]+=fp(val)[:,None]*dy;Y[:,i]+=f(val)

def constant_hamiltonian(Y,J,H,h0,h1):
    beta=(1/np.tan(np.pi*h0)-1/np.tan(np.pi*h1))/np.pi
    def rhs(state):
        x,j,h=state;p,q=x.T
        a=np.sin(2*np.pi*p)/(2*np.pi);ap=np.cos(2*np.pi*p);app=-(2*np.pi)**2*a;appp=-(2*np.pi)**2*ap
        b=np.sin(np.pi*q)**2;bp=np.pi*np.sin(2*np.pi*q);bpp=2*np.pi**2*np.cos(2*np.pi*q);bppp=-(2*np.pi)**2*bp
        f=np.stack([-a*bp,ap*b],axis=1);n=len(x)
        d=np.stack([-ap*bp,-a*bpp,app*b,ap*bp],axis=1).reshape(n,2,2)
        e=np.stack([-app*bp,-ap*bpp,-ap*bpp,-a*bppp,appp*b,app*bp,app*bp,ap*bpp],axis=1).reshape(n,2,2,2)
        return f,d@j,np.einsum('nab,nbij->naij',d,h)+np.einsum('nabc,nbi,ncj->naij',e,j,j)
    state=(Y,J,H);ds=beta/40
    def add(x,k,w):return tuple(a+w*b for a,b in zip(x,k))
    for i in range(40):
        k1=rhs(state);k2=rhs(add(state,k1,ds/2));k3=rhs(add(state,k2,ds/2));k4=rhs(add(state,k3,ds))
        state=tuple(a+ds*(b+2*c+2*d+e)/6 for a,b,c,d,e in zip(state,k1,k2,k3,k4))
    Y[:],J[:],H[:]=state

def marked_shears(Y,J,H,h0,h1,alpha=.18):
    def first(size,q):
        s=size/np.sin(np.pi*q)**2
        shear(Y,J,H,0,lambda z:s*np.sin(np.pi*z)**2,lambda z:s*np.pi*np.sin(2*np.pi*z),lambda z:s*2*np.pi**2*np.cos(2*np.pi*z))
    first(alpha,h0)
    k=(h1-h0)/np.sin(2*np.pi*alpha)
    shear(Y,J,H,1,lambda z:k*np.sin(2*np.pi*z),lambda z:k*2*np.pi*np.cos(2*np.pi*z),lambda z:-k*(2*np.pi)**2*np.sin(2*np.pi*z))
    first(-alpha,h1)

def registered(zero,cur,v,th,alpha=.18):
    v0,th0=np.broadcast_arrays(v,th);sh=v0.shape;v=v0.ravel();th=th0.ravel()
    if cur.t==0:return (*M.raw(v0,th0,0.,0.),np.stack([v0,th0],axis=-1))
    # Bound peak allocation of complex Fourier arrays independently of layout size.
    if len(v)>640:
        pieces=[registered(zero,cur,v[k:k+640],th[k:k+640],alpha) for k in range(0,len(v),640)]
        return tuple(np.concatenate([z[j] for z in pieces]).reshape(sh+suffix) for j,suffix in enumerate(((6,3),(3,),(2,))))
    Y,J,H=zero.coords(v,th)
    h0=zero.angular(np.array([zero.anchor+np.pi]),False)[0][0];h1=cur.angular(np.array([cur.anchor+np.pi]),False)[0][0]
    if alpha==0:constant_hamiltonian(Y,J,H,h0,h1)
    else:marked_shears(Y,J,H,h0,h1,alpha)
    vv,tt,JJ,HH=cur.inverse(Y);inv=np.linalg.inv(JJ)
    A=inv@J;BB=np.einsum('nik,nkjl->nijl',inv,H-np.einsum('ncab,nai,nbj->ncij',HH,A,A))
    W,N=M.raw(vv,tt,cur.a,cur.beta)
    first=np.einsum('nai,nad->nid',A,W[:,1:3]);hess=W[:,[3,4,4,5]].reshape(-1,2,2,3)
    new=np.einsum('naij,nad->nijd',BB,W[:,1:3])+np.einsum('nai,nbj,nabd->nijd',A,A,hess)
    out=np.concatenate([W[:,:1],first,np.stack([new[:,0,0],new[:,0,1],new[:,1,1]],axis=1)],axis=1)
    return out.reshape(sh+(6,3)),N.reshape(sh+(3,)),np.stack([vv,tt],axis=1).reshape(sh+(2,))

def numbers(z,cur,v,th,alpha,base=None):
    Y,N,Q=registered(z,cur,v,th,alpha)
    if base is None:base=M.raw(v,th,0.,0.)[0]
    T=Y[...,1:3,:];T0=base[...,1:3,:]
    iv=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(-1,-2)))
    S=np.linalg.svd(iv@T,compute_uv=False);ev=S**2
    area=np.linalg.norm(np.cross(T[...,0,:],T[...,1,:]),axis=-1)/np.linalg.norm(np.cross(T0[...,0,:],T0[...,1,:]),axis=-1)
    gram=T@T.swapaxes(-1,-2);ii=-np.einsum('...d,...id->...i',N,Y[...,3:,:])
    II=ii[...,[0,1,1,2]].reshape(gram.shape);eig=np.linalg.eigvals(np.linalg.solve(gram,II)).real
    return dict(t=cur.t,eig=[float(ev.min()),float(ev.max())],log_max=float(abs(np.log(ev)).max()),log_rms=float(np.sqrt(np.mean(np.log(ev)**2))),
               area_form_max=float(abs(area-1).max()),kmax=float(abs(eig).max()),area=cur.total,shift=cur.a),Y,N,Q

def main():
    tic=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    directed=M.proof();bank=SpineIntegrals();z=AreaCoordinates(0.,bank);times=np.linspace(0,1,9)
    pilot=[];testv,testu=np.meshgrid(np.linspace(0,V,18,endpoint=False)+.013,np.linspace(np.pi/2,5*np.pi/2,32,endpoint=False),indexing='ij')
    for alpha in [0.,.10,.17,.24,.30,-.17]:
        measures=[numbers(z,AreaCoordinates(t,bank),testv,testu,alpha)[0] for t in (.25,.50,.75,1.)]
        pilot.append((max(q['log_max'] for q in measures),sum(q['log_rms'] for q in measures),alpha,measures))
    peak,_,alpha,_=min(pilot,key=lambda row:row[:2])
    vs=np.unique(M.M.layout(53,8,.318)[0][:,0]);ts=np.unique(np.r_[np.pi/2,3*np.pi/2,np.pi/2+2*np.pi*(np.arange(88)+.213)/88])
    v,u=np.meshgrid(vs,ts,indexing='ij')
    base=M.raw(v,u,0,0)[0];W=[];N=[];poses=[];rows=[]
    for t in times:
        cur=AreaCoordinates(t,bank);row,w,n,pp=numbers(z,cur,v,u,alpha,base);i0=list(ts).index(np.pi/2);i1=list(ts).index(3*np.pi/2)
        row['mark_chord']=float(np.linalg.norm(w[0,i0,0]-w[0,i1,0]));row['actual_mark_angles']=pp[0,[i0,i1]].tolist()
        W.append(w);N.append(n);poses.append(pp);rows.append(row);print('REGISTERED_WHOLE_AREA_TORUS',row,flush=True)
    W=np.array(W);common,C=M.common_center(W)
    fd=[];cur=AreaCoordinates(.38,bank);uv=np.array([.079,.17,.27,.62,1.07,5.15,7.77,9.61]);ut=np.array([1.707,2.33,2.91,3.74,4.68,5.88,6.45,7.63])
    w=registered(z,cur,uv,ut,alpha)[0]
    for dv,du,ij in [(3.e-6,0,[(0,1),(1,3),(2,4)]),(0,3.e-6,[(0,2),(1,4),(2,5)])]:
        plus=registered(z,cur,uv+dv,ut+du,alpha)[0];minus=registered(z,cur,uv-dv,ut-du,alpha)[0]
        for a,b in ij:fd.append(float(np.max(abs((plus[:,a]-minus[:,a])/(2*(dv+du))-w[:,b]))))
    conv=[];b2=SpineIntegrals(18,36);z2=AreaCoordinates(0,b2,1024)
    for t in (.375,1.):
        a=registered(z,AreaCoordinates(t,bank),uv,ut,alpha)[0];b=registered(z2,AreaCoordinates(t,b2,1024),uv,ut,alpha)[0]
        conv.append(np.max(abs(a-b),axis=(0,2)).tolist())
    report=dict(directed=directed,chosen=float(alpha),pilot=pilot,rows=rows,common=common,finite_difference=fd,spectral_refinement=conv,seconds=time.monotonic()-tic)
    # Archive every diagnostic before evaluating the independent consistency gates.
    np.savez_compressed(out/'canonical-registered-nine-time-complete-torus.npz',v=vs,theta=ts,t=times,six=W,outward=np.array(N),physical_parameter=np.array(poses),peak_center=C)
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print('CONSERVATIVE_TWO_MARK_TORUS_FINAL',json.dumps(dict(alpha=alpha,peak=max(x['log_max'] for x in rows),det=max(x['area_form_max'] for x in rows),common=common,spectral=conv,fd=fd,seconds=report['seconds'])),flush=True)
    assert max(x['area_form_max'] for x in rows)<2.e-6
if __name__=='__main__':main()
