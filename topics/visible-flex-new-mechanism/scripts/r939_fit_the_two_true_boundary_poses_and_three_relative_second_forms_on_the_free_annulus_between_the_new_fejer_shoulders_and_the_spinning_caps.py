"""Double boundary problem in the actual initial metric, with all three relative second forms.

The Gauss residual is nonlinear. Both Codazzi residuals are linear. A separate
SE(3) meridian integration predicts the full pose on the receiving cap. All
finite candidates are recovered from actual position data before reporting
their metric or their curvature.
"""
import argparse
import hashlib
import json
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline,BPoly
from scipy.sparse.linalg import spsolve
from scipy.spatial.transform import Rotation
import r939_build_and_measure_the_whole_spinning_cap_and_equal_perimeter_waist_bridge_with_its_true_material_frame_over_the_complete_closed_spindle as disk


def hat(v):
    a,b,c=np.moveaxis(v,-1,0);z=0*a
    return np.stack((z,-c,b,c,z,-a,-b,a,z),axis=-1).reshape(v.shape[:-1]+(3,3))


def mv(R,v):return np.einsum('...ij,...j->...i',R,v)


def unit(v):return v/np.linalg.norm(v,axis=-1,keepdims=True)


def trans(v):return v.swapaxes(-2,-1)


def right_jac(v):
    h=hat(v);z=np.linalg.norm(v,axis=-1)
    c=.5*np.sinc(z/(2*np.pi))**2
    b=(1-np.sinc(z/np.pi))/np.maximum(z*z,1.e-24)
    b=np.where(z<1.e-4,1/6-z*z/120+z**4/5040,b)
    return np.eye(3)-c[...,None,None]*h+b[...,None,None]*(h@h)


def exp(v):
    return Rotation.from_rotvec(v.reshape(-1,3)).as_matrix().reshape(v.shape[:-1]+(3,3))


def geom(W):
    P=W[1:3].transpose(1,2,0,3);G=P@trans(P);D=np.linalg.solve(G,P)
    N=unit(np.cross(W[2],W[1]));II=np.einsum('qni,kqni->qnk',N,W[3:])
    gamma=np.einsum('qnai,kqni->qnka',D,W[3:])
    e=unit(W[1]);frame=np.stack((e,np.cross(N,e),N),axis=-1)
    C=np.linalg.inv(np.linalg.cholesky(G))
    return dict(P=P,G=G,D=D,N=N,II=II,gamma=gamma,F=frame,C=C,area=np.sqrt(np.linalg.det(G)))


def angular(a,step,order=1,axis=1):
    p=lambda i:np.roll(a,-i,axis=axis)
    if order==1:return (p(-2)-8*p(-1)+8*p(1)-p(2))/(12*step)
    return (-p(2)+16*p(1)-30*a+16*p(-1)-p(-2))/(12*step**2)


def modes(values,angles,new_angles,k=0):
    n=len(angles);freq=np.arange(n//2+1);c=np.fft.rfft(values,axis=1)/n
    if n%2==0:c[:,-1]*=.5
    weights=np.exp(1j*(new_angles[:,None]-angles[0])*freq[None])*(1j*freq[None])**k
    weights[:,0]*=.5
    return 2*np.einsum('uk,rkj->ruj',weights,c,optimize=True).real


def correction(sites,angles,controls,x,u):
    # controls[radial, (value, first, second radial derivative), angle, XYZ].
    c=BPoly.from_derivatives(sites,controls)
    a=[c(x,nu=i) for i in range(3)]
    return np.stack([modes(a[i],angles,u,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])



def pose_disk(t,c):
    d=disk.MovingDisk(t,c['fit'],35);p=c.get('physical_pose',[0.,0.,0.])
    a=t*p[2];ca,sa=np.cos(a),np.sin(a);o=np.array([[ca,-sa,0.],[sa,ca,0.],[0.,0.,1.]])
    d.O=o@d.O;d.P=d.P+t*np.array([p[0],p[1],0.])
    return d


def best_turn(X,N,Y,M,U,r=.29627):
    # Incidence directions plus a constrained angular ascent in the tangent plane
    # to S2. This comparator screens candidate hardware on finite marked pairs.
    D=Y[None]-X[:,None];dist=np.linalg.norm(D,axis=-1)
    i,j=np.nonzero((U-dist<.38)&np.isfinite(U)&(dist>1.e-8))
    if not len(i):return (-100.,[])
    d=D[i,j];L=U[i,j]*1.000001000002
    S=d/dist[i,j,None];P=N[i];Q=M[j]
    scale=lambda x,v:np.sum(x*v,axis=-1)
    a=np.where(scale(S,P)>0,1.,-1.)[:,None]*P;b=np.where(scale(S,Q)>0,1.,-1.)[:,None]*Q
    best=(-100.,[]);v=unit(S+.24*(a+b))
    for k in range(11):
        w=[S,a,b,unit(S+.25*a),unit(S+.25*b)][k] if k<5 else v
        val=scale(w,d)-L;g=d.copy()
        for normal in (P,Q):
            p=np.clip(scale(normal,w),-1.,1.);ang=np.arcsin(np.abs(p));ch=np.minimum(ang,L/(2*r))
            val+=r*(ch-np.sin(ch))
            dev=np.where(ang<L/(2*r),r*np.sign(p)*(1-np.cos(ch))/np.sqrt(np.maximum(1.-p*p,1.e-16)),0.)
            g+=dev[:,None]*(normal-p[:,None]*w)
        ix=int(np.argmax(val))
        if val[ix]>best[0]:best=float(val[ix]),[int(i[ix]),int(j[ix]),w[ix].tolist()]
        if k>=5:v=unit(w+.41*(g-scale(g,w)[:,None]*w)/np.maximum(dist[i,j,None],.2))
    return best


def select_opening(a,c):
    from scipy.optimize import minimize
    ends=c['selection'];n=48;mark=np.arange(n)*2*np.pi/n;op=Openings(a,1.,c)
    with np.load(a.input/'route'/'registered-initial-upper-bounds.npz') as f:U0=f['waist'][:48]
    with np.load(a.input/'graph'/ends['graph_member']['name']) as f:
        v=f['upper']/int(f['scale']);U23=v[np.ix_(np.arange(48),np.r_[48+np.arange(48),144+np.arange(48)])]
    fine=c['fine_terminal']
    with np.load(a.input/'shoulder'/fine['name']) as f:s=f['s'];Y=f['W'];k=geom(Y)
    II=k['II'][:,:,[0,1,1,2]].reshape(k['G'].shape)
    peak=np.max(abs(np.linalg.eigvalsh(k['C']@II@trans(k['C']))),axis=(1,2))
    rings=list(range(8));ports=[]
    for layout in ('work','held'):
        x,u,W,wa=load_geometry(a,layout,1.);idx=np.arange(1,10)
        old=np.stack([modes(k[idx],u,mark) for k in W]);wa48=np.stack([modes(k[None],u,mark)[0] for k in wa])
        new=old+op.shoulder(x[idx],mark,wa48)
        N=unit(np.cross(new[2],new[1]));orig=modes(W[0,[1,24]],u,mark).reshape(-1,3)
        D=np.linalg.norm(old[0,:,:,None]-orig[None,None],axis=-1)+2.e-6
        edge=np.full_like(D,np.inf);ok=D<2*.2979;edge[ok]=2*.2979*np.arcsin(D[ok]/(2*.2979))
        ceilings=np.min(edge[:,:,:,None]+np.r_[U0,U23][None,None],axis=2)
        # The first circle is the exact waist. Also include its original upper route
        # directly, without a cost for evaluating a short chord of length zero.
        ceilings[0]=np.minimum(ceilings[0],U0)
        ports.append((new[0],N,ceilings))
    P=pose_disk(1.,c);U=disk.variables(mark,2);alpha=disk.Jet.constant(0*mark+.83)
    point,ef=P.material(alpha,U);cap=disk.pack(point)[0];normal=disk.pack(ef[-1])[0]
    sig=np.array([1.,1.,-1.]);zP=P.P.copy()
    def costs(v,choose):
        co,si=np.cos(v[2]),np.sin(v[2]);rot=np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])
        D=(cap-zP)@rot.T+zP+np.r_[v[:2],0.];N=normal@rot.T
        changed=np.r_[D,D*sig];dirs=np.r_[N,N*sig]
        return [max(best_turn(X[it],Nx[it],changed,dirs,up[it])[0] for X,Nx,up in ports) for it in choose]
    checks=[];pick=None
    for ring in rings:
        sr=op.end+1.24*x[1+ring]
        include=s<=sr+2e-12;kp=float(peak[include].max())
        if ring and kp>1/.29628-.002:
            checks.append(dict(ring=ring,curvature=kp));continue
        req=sorted(set((0,ring,ring//2)));zero=np.zeros(3);initial=costs(zero,req)
        v=zero.copy();res=initial
        if max(initial)>-.00035 and ring:
            objective=lambda g:max(costs(g,req))
            opt=minimize(objective,v,method='Powell',bounds=[(-.035,.035),(-.035,.035),(-.075,.075)],
                         options=dict(maxiter=5,maxfev=120,xtol=6e-5,ftol=8e-5))
            if opt.fun<max(initial):v=opt.x;res=costs(v,req)
        row=dict(ring=ring,curvature=kp,actual_s=float(sr),rims=req,prior_slacks=[-x for x in initial],
                 new_slacks=[-x for x in res],pose=v.tolist())
        checks.append(row)
        if max(res)<-.0002:pick=row
    if pick is None:raise ArithmeticError(('No waist/shoulder terminal cut passes the sampled turn gate',checks))
    return pick,checks


def cap_delta(x,u,t,c):
    a,b=np.meshgrid(x,u,indexing='ij')
    U=disk.variables(b.ravel(),2);Q=.83+(1-disk.variables(a.ravel(),1))*1.24/1.10
    # The true donor is only evaluated around and beyond its actual marked rim.
    old=disk.MovingDisk(0.,c['fit'],35);new=pose_disk(t,c)
    A=old.material(Q,U)[0];B=new.material(Q,U)[0]
    return disk.pack([v-w for v,w in zip(B,A)]).reshape(6,len(x),len(u),3)


def load_geometry(a,name,t):
    with np.load(a.input/name/'reference.npz') as h:x,u,W=h['x'],h['u'],h['W']
    with np.load(a.input/name/('waist-'+str(t)+'.npz')) as h:D=h['W'][:,0]-W[:,0]
    d=np.zeros_like(D);d[[0,2,5]]=D[[0,2,5]]
    return x,u,W,d


class Openings:
    def __init__(self,a,t,c):
        self.t=t;self.c=c
        with np.load(a.input/'shoulder'/c['shoulder_members'][str(t)]['name']) as h:
            self.s=h['s'];self.u=h['u'];self.j=h[c['shoulder_control_key']]
        self.end=self.s[-1];self.L=1.24

    def shoulder(self,x,u,wa):
        L=self.L
        coords=self.end+L*x
        if np.min(coords)<-2.e-12 or np.max(coords)>self.end+2.e-12:raise ValueError('Outside restored shoulder')
        a=correction(self.s,self.u,self.j,np.clip(coords,0.,self.end),u)
        a*=np.array([1,L,1,L**2,L,1])[:,None,None,None]
        return a+wa[:,None]

    def rim(self,x,u,W,wa):
        low=self.shoulder(x[:1],u,wa);high=cap_delta(x[-1:],u,self.t,self.c)
        return np.concatenate([W[:,:1]+low,W[:,-1:]+high],axis=1)


class Trial:
    def __init__(self,x,u,W,bound,nb):
        self.x=x;self.u=u;self.W=W;self.bound=bound;self.m=nb
        self.g=geom(W);edges=geom(bound)
        self.Rin=edges['F'][0]@trans(self.g['F'][0]);self.Rout=edges['F'][1]@trans(self.g['F'][-1])
        lo=edges['II'][0]-self.g['II'][0];hi=edges['II'][1]-self.g['II'][-1]
        s0,s1=x[[0,-1]];y=(x-s0)/(s1-s0);self.hi=hi
        self.seed=(1-y[:,None,None])*lo+y[:,None,None]*hi
        self.seedd=np.broadcast_to((hi-lo)/(s1-s0),self.seed.shape)
        knots=np.r_[np.zeros(4),np.linspace(0.,1.,nb)[1:-1],np.ones(4)]
        basis=BSpline(knots,np.eye(len(knots)-4),3)
        self.F=basis(y)[:,1:-1];self.Fd=basis(y,1)[:,1:-1]/(s1-s0)
        if self.F.shape[1]!=nb:raise ArithmeticError('Wrong clamped basis size')
        self.dof=3*nb;self.n=len(u);self.p=len(x);self.du=2*np.pi/len(u)
        self.quad=(np.r_[0.,np.diff(x)]+np.r_[np.diff(x),0.])*.5
        self.Wt=np.sqrt(self.quad[:,None]*self.g['area']/(np.sum(self.quad)/(len(x))))/np.sqrt(self.p)
        self.B=np.einsum('pc,ik->pick',self.F,np.eye(3)).reshape(self.p,3,-1)
        self.Bd=np.einsum('pc,ik->pick',self.Fd,np.eye(3)).reshape(self.p,3,-1)

    def forms(self,V):
        return self.seed+np.einsum('pic,nc->pni',self.B,V),self.seedd+np.einsum('pic,nc->pni',self.Bd,V)

    def integrate(self,H,jac):
        x,W,g=self.x,self.W,self.g;n,c=self.n,self.dof
        A=H[:,:,0,None]*g['D'][:,:,0]+H[:,:,1,None]*g['D'][:,:,1]
        spin=np.cross(A,g['N']);Dspin=np.cross(g['D'],g['N'][:,:,None,:])
        R=self.Rin.copy();Y=self.bound[0,0].copy()
        rot=[R];pos=[Y]
        if jac:
            U=np.zeros((n,3,c));V=U.copy();rr=[U];yy=[V]
            ds=np.einsum('pnia,pic->pnac',Dspin,self.B[:,:2])
        for i,dx in enumerate(np.diff(x)):
            q=.5*dx*(spin[i]+spin[i+1]);E=exp(q);half=exp(q/2)
            d=W[0,i+1]-W[0,i];T=R@half
            if jac:
                dq=.5*dx*(ds[i]+ds[i+1])
                Uh=trans(half)@U+right_jac(q/2)@(dq/2)
                V=V-T@hat(d)@Uh
                U=trans(E)@U+right_jac(q)@dq
                rr.append(U);yy.append(V)
            Y=Y+mv(T,d);R=R@E
            rot.append(R);pos.append(Y)
        return (np.array(rot),np.array(pos),np.array(rr),np.array(yy)) if jac else (np.array(rot),np.array(pos),None,None)


class Blocks:
    def __init__(self,n,c,jac):
        self.n=n;self.c=c;self.need=jac;self.rows=[];self.cols=[];self.entries=[]
        self.vector=[];self.count=0;self.stat={}

    def add(self,name,val,d):
        a=np.asarray(val)
        if a.ndim!=3 or a.shape[1]!=self.n or not np.all(np.isfinite(a)):
            raise ArithmeticError((name,a.shape))
        self.stat[name]=dict(rms=float(np.sqrt(np.mean(a*a))),maximum=float(np.max(abs(a))))
        self.vector.append(a.ravel())
        if self.need:
            ids=self.count+np.arange(a.size).reshape(a.shape)
            for off,q in d.items():
                q=np.broadcast_to(q,a.shape+(self.c,))
                if q.ndim!=4:raise ValueError(name)
                js=(np.arange(self.n)+off)%self.n
                cj=js[None,:,None,None]*self.c+np.arange(self.c)[None,None,None]
                take=np.abs(q)>1.e-15
                self.rows.append(np.broadcast_to(ids[...,None],q.shape)[take]);self.cols.append(np.broadcast_to(cj,q.shape)[take])
                self.entries.append(q[take])
        self.count+=a.size

    def finish(self):
        r=np.concatenate(self.vector)
        if not self.need:return r,None,self.stat
        J=sparse.coo_matrix((np.concatenate(self.entries),(np.concatenate(self.rows),np.concatenate(self.cols))),
                            shape=(len(r),self.n*self.c)).tocsr()
        return r,J,self.stat


def model(S,V,sc,jac=False):
    x,u,W,g=S.x,S.u,S.W,S.g
    H,Hx=S.forms(V);R,Y,dR,dY=S.integrate(H,jac);H0=g['II'];G=g['G'];area=g['area']
    B,Bd,step=S.B,S.Bd,S.du
    st={-2:1/(12*step),-1:-8/(12*step),1:8/(12*step),2:-1/(12*step)}
    block=Blocks(S.n,S.dof,jac)
    # xi is the body variation, R_new=R exp([xi]). The logarithm derivative uses the right Jacobian.
    E=trans(S.Rout)@R[-1];ang=Rotation.from_matrix(E).as_rotvec()
    q=Y[-1]-S.bound[0,-1]
    block.add('cap_position',sc['end']*q[None],{0:sc['end']*dY[-1:]} if jac else {})
    block.add('cap_frame',sc['end']*ang[None],{0:sc['end']*np.linalg.solve(right_jac(ang),dR[-1])[None]} if jac else {})
    Z=Y-W[0];U=W[2];bad=angular(Z,step)-(mv(R,U)-U)
    weights=(sc['curl']*S.Wt/np.linalg.norm(U,axis=-1))[:,:,None]
    cols={}
    if jac:
        cols={o:weights[...,None]*w*np.roll(dY,-o,axis=1) for o,w in st.items()}
        cols[0]=weights[...,None]*(R@hat(U)@dR)
    block.add('integrated_angular_tangent',weights*bad,cols)

    # With the radial direction isometric, the true two Gram residuals in
    # the initial orthonormal meridian/tangential frame are a and b.
    Xs=W[1];T=mv(R,Xs);speed=np.linalg.norm(Xs,axis=-1)
    ex=T/speed[...,None];alpha=g['G'][:,:,0,1]/g['G'][:,:,0,0]
    perp=area/speed;Vtan=U+angular(Z,step)
    p=(Vtan-alpha[...,None]*T)/perp[...,None]
    ar=np.sum(ex*p,axis=-1);br=np.sum(p*p,axis=-1)-1.
    vals=np.stack((ar,br/2),axis=-1);coef=sc['metric']*S.Wt[:,:,None]
    cols={}
    if jac:
        DT=-R@hat(Xs)@dR
        for off in (0,*st):
            if off==0:
                DP=-alpha[:,:,None,None]*DT/perp[:,:,None,None]
                da=np.einsum('pni,pnic->pnc',p,DT)/speed[:,:,None]
            else:
                DP=st[off]*np.roll(dY,-off,axis=1)/perp[:,:,None,None]
                da=np.zeros_like(DP[:,:,0])
            da+=np.einsum('pni,pnic->pnc',ex,DP)
            db=np.einsum('pni,pnic->pnc',p,DP)
            cols[off]=coef[...,None]*np.stack((da,db),axis=2)
    block.add('two_radial_gram_errors',coef*vals,cols)
    # Covariant exterior derivative of the relative second form:
    # outputs are a covector in (x,u) and one area two-form.
    A,BB,C=np.moveaxis(H,-1,0);ga=g['gamma'];L0,M0,N0=np.moveaxis(H0,-1,0)
    Co=np.stack((ga[:,:,1,0],ga[:,:,1,1]-ga[:,:,0,0],-ga[:,:,0,1],
                 ga[:,:,2,0],ga[:,:,2,1]-ga[:,:,1,0],-ga[:,:,1,1]),axis=-1).reshape(H.shape[:2]+(2,3))
    raw=Hx[:,:,[1,2]]-angular(H[:,:,[0,1]],step)+mv(Co,H)
    norm=sc['codazzi']*S.Wt[:,:,None,None]*g['C']/area[:,:,None,None]
    cols={}
    if jac:
        cols={o:-w*(norm@B[:,None,:2]) for o,w in st.items()}
        cols[0]=norm@(Co@B[:,None]+Bd[:,None,1:3])
    block.add('codazzi',mv(norm,raw),cols)
    fac=sc['gauss']*S.Wt/area**2
    rr=fac*(L0*C+N0*A-2*M0*BB+A*C-BB*BB)
    cols={}
    if jac:
        gradient=np.stack((N0+C,-2*(M0+BB),L0+A),axis=-1)
        cols[0]=fac[:,:,None,None]*np.einsum('pni,pic->pnc',gradient,B)[:,:,None,:]
    block.add('gauss',rr[:,:,None],cols)
    # Both signed generalized principal-curvature bounds of the proposed form.
    total=H0+H;II=total[:,:,[0,1,1,2]].reshape(H.shape[:2]+(2,2))
    cur,e=np.linalg.eigh(g['C']@II@trans(g['C']));rays=trans(g['C'])@e
    sign=np.array([-1.,1.]);violation=np.maximum(0.,sign*cur-sc['limit'])
    fac=sc['bend']*S.Wt[:,:,None];cols={}
    if jac:
        a,b=rays[:,:,0],rays[:,:,1];coef=np.stack((a*a,2*a*b,b*b),axis=-1)
        cols[0]=(fac*(violation>0)*sign)[...,None]*(coef@B[:,None])
    block.add('signed_principal',fac*violation,cols)
    scale=sc['strain']*S.Wt[:,:,None]
    # Bound the size of h-h0 in the actual initial orthonormal frame.
    E0=np.array([[[1.,0.],[0.,0.]],[[0.,1.],[1.,0.]],[[0.,0.],[0.,1.]]])
    adj=np.einsum('pnai,kij,pnbj->pnabk',g['C'],E0,g['C']).reshape(H.shape[:2]+(4,3))
    block.add('change_of_form',scale*mv(adj,H),{0:scale[...,None]*(adj@B[:,None])} if jac else {})
    r,J,report=block.finish()
    report.update(raw_end_position=float(np.linalg.norm(q,axis=-1).max()),raw_end_frame=float(np.linalg.norm(ang,axis=-1).max()),
                  raw_angular_tangent=float(np.max(np.linalg.norm(bad,axis=-1)/np.linalg.norm(U,axis=-1))),
                  predicted_gram=float(np.max((abs(br)+np.sqrt(br**2+4*ar**2))*.5)),signed_range=[float(cur.min()),float(cur.max())],gauss_max=float(np.max(abs((L0*C+N0*A-2*M0*BB+A*C-BB*BB)/area**2))))
    return r,J,report


def iterate(S,V,sc,maxiter,fd=False):
    trace=[];damping=1.e-4
    for it in range(maxiter):
        r,J,report=model(S,V,sc,True);base=r@r
        if fd and it==0:
            rng=np.random.default_rng(2906);w=rng.normal(size=V.shape);w/=np.linalg.norm(w)
            eps=3.e-6
            plus=model(S,V+eps*w,sc)[0];minus=model(S,V-eps*w,sc)[0]
            observed=(plus-minus)/(2*eps);pred=J@w.ravel()
            err=np.linalg.norm(observed-pred)/max(np.linalg.norm(pred),1.e-12)
            report['relative_fd']=float(err)
            if err>5.e-5:raise ArithmeticError(('Real SE3 and Gauss-Codazzi variation',err))
        G=(J.T@J).tocsc();D=np.maximum(G.diagonal(),.03);f=-J.T@r
        accepted=None
        for trial in range(3):
            d=spsolve(G+sparse.diags(damping*D),f).reshape(V.shape)
            cap=min(1.,2.6/max(np.max(abs(d)),1.e-15));d*=cap
            for step in (1.,.5,.25,.125,.0625):
                prop=V+step*d;q=model(S,prop,sc)[0];obj=q@q
                if obj<base-1.e-12*max(1.,base):
                    V=prop;accepted=[float(step),float(obj),float(cap),float(damping)]
                    break
            if accepted is not None:
                damping=max(damping*.45,1.e-7);break
            damping*=12.
        trace.append(dict(iteration=it,objective=float(base),accepted=accepted,physical=report))
        if accepted is None:break
    return V,trace


def flatten_trace(x,b,c):
    w=np.clip((x-b)/(c-b),0.,1.);d=c-b
    return w**3*(10+w*(-15+6*w)),30*w*w*(1-w)**2/d,60*w*(1-w)*(1-2*w)/(d*d)


def blended(A,B,x,b,c):
    s,t,v=flatten_trace(x,b,c);w=s[None,:,None,None]
    d=B-A;Y=A+w*d;t=t[:,None,None];v=v[:,None,None]
    Y[1]+=t*d[0];Y[3]+=2*t*d[1]+v*d[0];Y[4]+=t*d[2]
    return Y


def real_surface(x,u,W,wa,op,sites,angles,controls,c):
    xa=sites[0];xx=x[1];end=-xa
    lo_end=xa+min(.028,end*.75);lo_start=xa+min(.002,end*.08)
    hi_start=.84;hi_end=.989
    # Native and analytic donors themselves provide both complete marked openings.
    Y=np.empty_like(W);inside=(x>=xa)&(x<=1.)
    D=correction(sites,angles,controls,x[inside],u);Y[:,inside]=W[:,inside]+D
    lower=x<=lo_end;new=W[:,lower].copy()
    keep=x[lower]>=xx-1.e-13
    new[:,keep]+=op.shoulder(x[lower][keep],u,wa)
    new[:,~keep]+=wa[:,None]
    Y[:,x<xa]=new[:,x[lower]<xa]
    over=lower&inside
    Y[:,over]=blended(new[:,x[lower]>=xa],Y[:,over],x[over],lo_start,lo_end)
    high=x>=hi_start;cap=W[:,high]+cap_delta(x[high],u,op.t,c)
    Y[:,x>1.]=cap[:,x[high]>1.]
    sel=high&inside;Y[:,sel]=blended(Y[:,sel],cap[:,x[high]<=1.],x[sel],hi_start,hi_end)
    return Y


def field_controls(S,V):
    H,_=S.forms(V);R,Y,_,_=S.integrate(H,False)
    T=mv(R,S.W[1]);A=mv(R,S.W[3]+H[:,:,0,None]*S.g['N'])
    return np.stack((Y-S.W[0],T-S.W[1],A-S.W[3]),axis=1),R


def metrics(W,Y,x,u):
    Q=W.reshape(6,-1,3);A=Q[1:3].transpose(1,0,2);G=A@trans(A)
    h=np.broadcast_to((x<=x[1]+1.e-9)[:,None],W.shape[1:3]).ravel()
    k=np.broadcast_to((x>=1.)[:,None],W.shape[1:3]).ravel()
    return disk.reading.measure(Y.reshape(6,-1,3),G,h,k)



def radial_disagreement(S,controls,rotation,x,u,W,Y):
    keep=(x>=S.x[0])&(x<=1.);sel=x[keep]
    j=np.clip(np.searchsorted(S.x,sel,side='right')-1,0,len(S.x)-2)
    f=((sel-S.x[j])/(S.x[j+1]-S.x[j]))[:,None,None,None]
    mat=(1-f)*rotation[j]+f*rotation[j+1]
    M=modes(mat.reshape(len(sel),S.n,9),S.u,u).reshape(len(sel),len(u),3,3)
    left,sing,right=np.linalg.svd(M);sign=np.linalg.det(left@right);left[:,:,:,-1]*=sign[:,:,None]
    T=mv(left@right,W[1,keep]);den=np.linalg.norm(W[1,keep],axis=-1)
    d=correction(S.x,S.u,controls,sel,u)[1]
    def read(z):
        err=np.linalg.norm(z-T,axis=-1)/den;i,j=np.unravel_index(err.argmax(),err.shape)
        return dict(peak=float(err[i,j]),at=[float(sel[i]),float(u[j])],rms=float(np.sqrt(np.mean(err**2))))
    return dict(unsealed=read(W[1,keep]+d),sealed=read(Y[1,keep]),min_interpolated_frame_singular=float(sing.min()))


def save_npz(path,**items):
    np.savez_compressed(path,**items);return [path.name,path.stat().st_size,hashlib.sha256(path.read_bytes()).hexdigest()]


def main(a,c):
    start=time.perf_counter();op0=c['bvp'];out=dict(status='computing',frames=[],reference=c['inputs']['reference']['artifact'])
    def save():
        out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    save()
    pick,screen=select_opening(a,c);op0['ring']=pick['ring'];c['physical_pose']=pick['pose']
    out['selected_pose_and_cut']=pick;out['hard_screen']=screen;save()
    for actual_time in op0['times']:
        t=float(actual_time);op=Openings(a,t,c);x,u,W,wa=load_geometry(a,'work',t)
        # x[0] is the waist center, x[1] is the native entrance at s=0.
        # Subsequent native knots up through the old ring 23 are present exactly.
        lo=1+int(op0['ring']);assert x[lo]<0 and abs(x[24])<1.e-13
        stop=int(np.nonzero(x==1.)[0][0]);rad=np.arange(lo,stop+1)
        # Use all old radial sampling stations, including the thin interface collar.
        usel=np.arange(0,len(u),int(op0['angular_stride']))
        assert len(u)%int(op0['angular_stride'])==0
        W0=W[:,rad][:,:,usel];actual=op.rim(x[rad],u[usel],W0,wa[:,usel])
        S=Trial(x[rad],u[usel],W0,actual,op0['radial_free'])
        V=np.zeros((S.n,S.dof));record=dict(t=t,ring=op0['ring'],x_lower=float(S.x[0]),stations=S.p,angles=S.n,stage=[])
        out['frames'].append(record);save()
        for j,scheme in enumerate(op0['stages']):
            V,tr=iterate(S,V,scheme,scheme['steps'],fd=j==0);row=dict(weights=scheme,trace=tr,fields=[])
            record['stage'].append(row)
            controls,rotation=field_controls(S,V)
            fp=a.out/f'true-forms-and-integrated-rods-{t}-{j}.npz'
            row['controls']=save_npz(fp,V=V,x=S.x,u=S.u,net=controls,rotations=rotation,forms=S.forms(V)[0])
            for label in ('work','held'):
                xv,uv,orig,wd=load_geometry(a,label,t)
                yy=real_surface(xv,uv,orig,wd,op,S.x,S.u,controls,c)
                radial_check=radial_disagreement(S,controls,rotation,xv,uv,orig,yy)
                raw=metrics(orig,yy,xv,uv)
                if t==1.:yy=disk.reading.compression(yy.reshape(6,-1,3),1.36,1.42).reshape(orig.shape)
                actual=metrics(orig,yy,xv,uv)
                where=np.unravel_index(actual['worst_bend_point'],orig.shape[1:3])
                stretch=np.unravel_index(actual['worst_stretch_point'],orig.shape[1:3])
                ff=a.out/f'genuine-sealed-six-jets-{t}-{j}-{label}.npz'
                row['fields'].append(dict(layout=label,raw=raw,actual=actual,radial_check=radial_check,worst_bend=[float(xv[where[0]]),float(uv[where[1]])],
                    worst_stretch=[float(xv[stretch[0]]),float(uv[stretch[1]])],file=save_npz(ff,x=xv,u=uv,W=yy)))
            save()
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('config','input','out'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
