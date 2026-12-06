"""Move genuine closed unit-tangent latitudes while retaining both polar motion witnesses."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import entire
import inclined
import rect
import solve
import median


def products(a,b):
    return np.sum(a*b,axis=-1)


def phi(o,x):
    a=o.edges[5]+34/52*o.lengths[5];b=o.edges[5]+45/52*o.lengths[5]
    w,v,k=entire.quintic((x-a)/(b-a));d=2*np.pi*(123/144-.5)
    return np.pi+d*w,d*v/(b-a),d*k/(b-a)**2


def radial(o,x,raw):
    p=np.linalg.norm(raw[0,2]);dp=raw[0,2]@raw[0,4]/p
    j=min(5,np.searchsorted(o.edges[1:],x,side='right'));dd=0.
    if j in [1,5]:
        turn=o.body.nose if j==5 else o.body.flare
        co,si,rate,_=entire.turn_data(turn,(x-o.edges[j])/o.lengths[j])
        dd=(si if j==1 else -co)*rate/o.lengths[j]
    return p,dp,dd


def rotate_jets(raw,angle,axis,point):
    Y=inclined.spin(raw.reshape(-1,3),2.38).reshape(raw.shape)
    Y[...,0,2]-=.96
    if abs(angle)>0.:
        Y[...,0,:]-=point
        Y=np.cos(angle)*Y+np.sin(angle)*np.cross(axis,Y)+(1-np.cos(angle))*np.sum(Y*axis,axis=-1)[...,None]*axis
        Y[...,0,:]+=point
    return Y


def vec_coeff(v,u,primitive=False):
    n=len(v);f=np.fft.rfft(v,axis=0)/n;k=np.arange(len(f),dtype=float)
    if primitive:
        f[0]=0.;f[1:]/=(1j*k[1:]).reshape((-1,)+(1,)*(v.ndim-1))
    weight=np.full(len(k),2.);weight[0]=1.
    if n%2==0:weight[-1]=1.
    P=np.exp(1j*np.atleast_1d(u)[:,None]*k)*weight
    return np.einsum('jk,k...->j...',P,f).real


def full_source(q,c,x,u):
    raw,seed=q.source(x,u)
    seed+=np.stack([B@c for B in q.basis(x,u)],axis=1)
    return raw.reshape(len(x),len(u),6,3),seed.reshape(len(x),len(u),6,3)


def reference_pose(q,c):
    o=q.o;h=np.array([m.raw[0,0] for m in o.hard()])
    h=inclined.spin(h,2.38);h[:,2]-=.96;axis=h[1]-h[0];axis/=np.linalg.norm(axis)
    x=o.edges[5]+o.lengths[5]*np.array([.15,.28,.41,.54,.67,.80,.89]);u=np.arange(64)*2*np.pi/64
    raw,body=full_source(q,c,x,u)
    R=rotate_jets(raw,0.,axis,h[0])
    def obs(Y):
        Y=Y[:,:,:3].copy();Y[:,:,0]-=h[0]
        Y[:,:,1:]*=(.14/np.linalg.norm(raw[:,:,1:3],axis=-1))[:,:,:,None]
        Y=Y.reshape(-1,3);return Y-(Y@axis)[:,None]*axis
    a=obs(R);b=obs(body);X=np.sum(a*b);Y=np.sum(np.cross(axis,a)*b)
    candidate=np.arctan2(Y,X);left=-np.pi/8;right=7*np.pi/64
    angle=max([left,right,np.clip(candidate,left,right)],key=lambda v:X*np.cos(v)+Y*np.sin(v))
    return float(angle),axis,h[0]


def angular_fields(o,x,u):
    # Physical spans omit the entire certified middle strip, the static entrance and the pole.
    bands=[(o.edges[0]+.02*o.lengths[0],o.edges[4]),(o.edges[5],o.edges[5]+.895*o.lengths[5])]
    ns=len(u);W=np.zeros((ns,6,3,24))
    cs=np.array([np.cos(u),np.sin(u),np.cos(2*u),np.sin(2*u)]).T
    cp=np.array([-np.sin(u),np.cos(u),-2*np.sin(2*u),2*np.cos(2*u)]).T
    for j,(a,b) in enumerate(bands):
        z=(x-a)/(b-a)
        if z<=0 or z>=1:continue
        f=z*(1-z);v=1-2*z
        h=64*f**3;hp=192*f*f*v/(b-a);hpp=384*f*(v*v-f)/(b-a)**2
        for k in range(4):
            for d in range(3):
                col=12*j+3*k+d
                W[:,0,d,col]=h*cs[:,k];W[:,1,d,col]=hp*cs[:,k]
                W[:,2,d,col]=h*cp[:,k];W[:,3,d,col]=hpp*cs[:,k]
    return W


class Slice:
    def __init__(self,o,x,u,raw,body,pose):
        self.o=o;self.x=x;self.us=u;self.p,self.dp,self.ddp=radial(o,x,raw)
        self.b,self.d,self.dd=phi(o,x);f=(x-o.edges[5])/o.lengths[5]
        self.polar=f>=.895;self.raw=raw;self.pose=pose
        target=rotate_jets(raw,*pose);w,wx,wxx=entire.quintic((f-.065)/.83)
        width=.83*o.lengths[5];wx/=width;wxx/=width**2
        diff=target-body;self.X=body+w*diff
        self.X[:,1]+=wx*diff[:,0];self.X[:,3]+=2*wx*diff[:,1]+wxx*diff[:,0]
        self.X[:,4]+=wx*diff[:,2];self.W=angular_fields(o,x,u)

    def get(self,angle,c,deriv=False):
        if self.polar:
            Y=rotate_jets(self.o.sample(np.array([self.x]),angle),*self.pose)[0]
            return Y,np.zeros((len(angle),6,3,len(c))) if deriv else None,dict(closure=0.,min_relative_separation=1.)
        X=self.X;Ws=self.W;W=Ws@c
        G,rep=median.row_samples(X,self.p,self.dp,self.ddp,self.b,self.d,self.dd,W)
        Y=G(angle)
        if not deriv or not np.any(Ws):return Y,np.zeros((len(angle),6,3,len(c))) if deriv else None,rep
        D=X[:,2]+W[:,0];dx=X[:,4]+W[:,1];v=D-rep['c'];rho=np.linalg.norm(v,axis=1);t=v/rho[:,None]
        H=(np.eye(3)[None]-t[:,:,None]*t[:,None,:])/rho[:,None,None];J=H.mean(0);V=dx-rep['cx']
        dc=np.linalg.solve(J,(H@Ws[:,0]).mean(0));v1=Ws[:,0]-dc
        dt=H@v1;dr=np.einsum('ni,nic->nc',t,v1)
        H1=-(np.einsum('nic,nj->nijc',dt,t)+np.einsum('ni,njc->nijc',t,dt)+np.einsum('nij,nc->nijc',H,dr))/rho[:,None,None,None]
        K=np.einsum('nijc,nj->nic',H1,V)+H@Ws[:,1];dcx=np.linalg.solve(J,K.mean(0))
        dtx=K-H@dcx
        du=X[:,5]+W[:,2];tu=np.einsum('nij,nj->ni',H,du)
        tx=np.einsum('nij,nj->ni',H,V)
        dtu=np.einsum('nijc,nj->nic',H1,du)+H@Ws[:,2]
        ru=products(t,du);ru1=np.einsum('nic,ni->nc',dt,du)+np.einsum('ni,nic->nc',t,Ws[:,2])
        hu=-(np.einsum('ni,nj->nij',tu,t)+np.einsum('ni,nj->nij',t,tu)+H*ru[:,None,None])/rho[:,None,None]
        hu1=-(np.einsum('nic,nj->nijc',dtu,t)+np.einsum('ni,njc->nijc',tu,dt)
              +np.einsum('nic,nj->nijc',dt,tu)+np.einsum('ni,njc->nijc',t,dtu)
              +H1*ru[:,None,None,None]+np.einsum('nij,nc->nijc',H,ru1)
              +np.einsum('nij,nc->nijc',hu,dr))/rho[:,None,None,None]
        tv=products(t,V);V1=Ws[:,1]-dcx
        dtv=np.einsum('nic,ni->nc',dt,V)+np.einsum('ni,nic->nc',t,V1)
        dB=-2*(np.einsum('ni,nc->nic',tx,dtv)+dtx*tv[:,None,None])/rho[:,None,None]
        dB+=2*np.einsum('ni,nc->nic',tx*tv[:,None]/rho[:,None]**2,dr)
        dB-=dt*products(tx,tx)[:,None,None]+2*np.einsum('ni,nc->nic',t,np.einsum('ni,nic->nc',tx,dtx))
        dcore=np.einsum('nijc,nj->nic',H1,W[:,3])+H@Ws[:,3]-np.einsum('nijc,nj->nic',hu1,X[:,3])+dB
        z=dcore-np.einsum('nijc,j->nic',H1,rep['cxx'])
        dcxx=np.linalg.solve(J,z.mean(0));integ=z-H@dcxx;boundary=np.einsum('nijc,nj->nic',H1,X[:,3])
        aa=np.r_[angle,self.b]
        apart=lambda v:vec_coeff(v,aa,True)[:-1]-vec_coeff(v,[self.b],True)[0]
        w=apart(dt);w1=apart(dtx)-self.d*vec_coeff(dt,[self.b])[0]
        f=vec_coeff(boundary,aa);w2=apart(integ)+f[:-1]-f[-1]
        w2-=2*self.d*vec_coeff(dtx,[self.b])[0]+self.d**2*vec_coeff(dtu,[self.b])[0]+self.dd*vec_coeff(dt,[self.b])[0]
        tA=vec_coeff(dt,angle);txA=vec_coeff(dtx,angle);tuA=vec_coeff(dtu,angle)
        fields=np.stack([self.p*w,self.dp*w+self.p*w1,self.p*tA,self.ddp*w+2*self.dp*w1+self.p*w2,
                          self.dp*tA+self.p*txA,self.p*tuA],axis=1)
        return Y,fields,rep


class Map:
    def __init__(self,o,q,c,x,ns,pose):
        self.o=o;self.x=x;self.s=[]
        self.u=np.arange(ns)*2*np.pi/ns
        for i in range(0,len(x),6):
            xx=x[i:i+6];raw,Z=full_source(q,c,xx,self.u)
            self.s.extend([Slice(o,float(z),self.u,a,b,pose) for z,a,b in zip(xx,raw,Z)])

    def get(self,u,c,jac=False):
        pieces=[m.get(u,c,jac) for m in self.s]
        Y=np.array([v[0] for v in pieces]);sep=min(v[2]['min_relative_separation'] for v in pieces)
        cl=max(v[2]['closure'] for v in pieces);P=self.o.sample(self.x,u)
        h=np.linalg.norm(P[:,:,1],axis=-1);p=np.linalg.norm(P[:,:,2],axis=-1)
        T=np.stack([Y[:,:,1]/h[:,:,None],Y[:,:,2]/p[:,:,None]],axis=-1)
        vals,rays=np.linalg.eigh(T.swapaxes(-2,-1)@T-np.eye(2))
        scores=rect.geom(Y,h.ravel(),p.ravel(),entire.complements(self.o,len(u)),self.o.cfg['ball_radius'])
        info=dict(spectrum=scores[0],curvature=scores[1],ordered=scores[2],min_relative_speed=sep,
                  closure=cl,angular=float(np.max(abs(np.sum(Y[:,:,2]**2,axis=-1)/p**2-1))))
        if not jac:return Y,info,None
        all_d=np.array([v[1] for v in pieces]);deriv=all_d[:,:,1:3].copy();deriv[:,:,0]/=h[:,:,None,None];deriv[:,:,1]/=p[:,:,None,None]
        ids=np.argsort(abs(vals).ravel())[-min(vals.size,1100):]
        i,j,k=np.unravel_index(ids,vals.shape);v=rays[i,j,:,k];tv=(T[i,j]@v[:,:,None])[:,:,0]
        d=np.einsum('nisd,ni,ns->nd',deriv[i,j],v,tv)*2
        sign=np.where(vals[i,j,k]>=0,1.,-1.)
        return Y,info,(d*sign[:,None],abs(vals[i,j,k]),all_d)


def extra_rows(M,Y,D,r):
    # Real curvature and ordered normal-ball directions. Use the material-unit principal ray.
    jet=Y.reshape(-1,6,3);dv=D.reshape(-1,6,3,D.shape[-1])
    X,P,Q,H,Mix,U=jet.transpose(1,0,2);T=np.stack([P,Q],axis=-1)
    G=T.swapaxes(1,2)@T;C=np.cross(Q,P);area=np.linalg.norm(C,axis=1);N=C/area[:,None]
    dC=np.cross(dv[:,2].swapaxes(1,2),P[:,None,:])+np.cross(Q[:,None,:],dv[:,1].swapaxes(1,2))
    dN=(dC-np.einsum('nki,ni->nk',dC,N)[:,:,None]*N[:,None,:])/area[:,None,None]
    L,M0,C0=[np.einsum('ni,ni->n',N,q) for q in [H,Mix,U]]
    II=np.stack([L,M0,M0,C0],axis=-1).reshape(-1,2,2)
    B=np.linalg.inv(np.linalg.cholesky(G));k,vec=np.linalg.eigh(B@II@B.swapaxes(1,2));vec=B.swapaxes(1,2)@vec
    i,j=np.unravel_index(np.argsort(abs(k).ravel())[-300:],k.shape)
    a,b=vec[i,:,j].T;tv=P[i]*a[:,None]+Q[i]*b[:,None]
    dT=dv[i,1]*a[:,None,None]+dv[i,2]*b[:,None,None]
    hh=H[i]*a[:,None]**2+Mix[i]*(2*a*b)[:,None]+U[i]*b[:,None]**2
    dh=dv[i,3]*a[:,None,None]**2+dv[i,4]*(2*a*b)[:,None,None]+dv[i,5]*b[:,None,None]**2
    dk=np.einsum('nkx,nx->nk',dN[i],hh)+np.einsum('nx,nxk->nk',N[i],dh)-2*k[i,j,None]*np.einsum('nx,nxk->nk',tv,dT)
    dcurv=r*np.sign(k[i,j,None])*dk;curv=r*abs(k[i,j])-1
    xy,no=entire.complements(M.o,Y.shape[1]);Xall=np.vstack([X,xy]);Nall=np.vstack([N,no]);n=len(X)
    tree=rect.cKDTree(Xall);Js=[];vs=[];mx=(-1.e90,None)
    for sig in [-1.,1.]:
        distances,indices=tree.query(Xall+sig*r*Nall,k=2)
        rows=np.arange(len(Xall));order=(indices[:,0]==rows).astype(int)
        dest=indices[rows,order];cost=1-(distances[rows,order]/r)**2
        rows=np.argsort(cost)[-65:];dst=dest[rows];disp=Xall[dst]-Xall[rows]
        v=2*(sig*r*Nall[rows]-disp)/r**2
        A=np.zeros((len(rows),D.shape[-1]));live=rows<n;end=dst<n
        A[live]-=np.einsum('nxi,nx->ni',dv[rows[live],0],v[live])
        A[end]+=np.einsum('nxi,nx->ni',dv[dst[end],0],v[end])
        A[live]+=2*sig/r*np.einsum('nix,nx->ni',dN[rows[live]],disp[live])
        Js.append(A);vs.append(cost[rows]);at=np.argmax(cost[rows])
        if cost[rows[at]]>mx[0]:mx=(float(cost[rows[at]]),[sig,int(rows[at]),int(dst[at]),n])
    return (dcurv,curv),(np.vstack(Js),np.concatenate(vs)),mx


def main(old,prior,state,out):
    out.mkdir(parents=True,exist_ok=True);j=old['joint'];o=entire.Body(j['old'])
    opt=entire.Body(dict(j['old'],modes=j['modes'],radial_knots=j['radial_knots']))
    cfg=json.loads(next(state.rglob('actual-terminal-spatial-basis.json')).read_text())
    coeff=np.load(next(state.rglob('whole-binormal-controls-1.000000.npz')))['c']
    f=np.load(next(prior.rglob('rectified-original-bend-sleeves-1.00000000.npz')))
    q=solve.Shape(o,opt,f,cfg);pose=reference_pose(q,coeff);c=np.zeros(24);groups=[];outlist=[]
    print('ACTUAL_MARKED_CAP_POSE',float(pose[0]),flush=True)
    for name,n,den in [('work',96,1),('held',128,1),('final',192,1)]:
        fields=np.load(next(state.rglob('whole-binormal-elbow-1.000000-'+name+'.npz')))
        x,u=fields['x'][::den],fields['u'];m=Map(o,q,coeff,x,n,pose)
        Y,base,_=m.get(u,c)
        np.savez_compressed(out/('median-closed-latitudes-'+name+'-baseline.npz'),x=x,u=u,actual=Y)
        print('ENTIRE_NEW_PHYSICAL_LATITUDES',name,json.dumps(base),flush=True)
        groups.append((m,u,base));outlist.append(dict(layout=name,baseline=base))
    W,u,_=groups[0];H,h,_=groups[1];r=o.cfg['ball_radius']
    work,held=[z[2] for z in groups[:2]];sc=np.maximum(.01,np.array([max(work['spectrum'],held['spectrum']),
                r*max(work['curvature'],held['curvature'])-1.,1.]))
    def merit(vals):
        a,b=vals
        return max(a['spectrum'],b['spectrum'])/sc[0]+.8*(r*max(a['curvature'],b['curvature'])-1.)/sc[1]+.6*max(a['ordered'],b['ordered'])
    steps=[]
    for it in range(3):
        Y,work,F=W.get(u,c,True);J,g,D=F
        (Jc,k),(Jb,b),pair=extra_rows(W,Y,D,r)
        if it==0:
            z=np.cos(.3+np.arange(len(c)));ix=len(W.s)//2
            while ix+1<len(W.s) and not np.any(W.s[ix].W):ix+=1
            test=W.s[ix];vv,dd,_=test.get(u,c,True);dt=2.e-6
            fd=(test.get(u,c+dt*z)[0]-test.get(u,c-dt*z)[0])/(2*dt)
            error=float(np.max(abs(fd-dd@z)/(1+abs(fd))))
            if error>2.e-5:raise ArithmeticError(('actual six-jet direction',error))
            print('TRUE_FULL_MEDIAN_DIFFERENTIAL',error,'and source curvature/ball',float(k.max()),pair,flush=True)
        blocks=[J,Jc,Jb];res=[g,k,b];nc=len(c)
        A=np.vstack([np.column_stack([D0,-np.eye(3)[[j]]*np.ones((len(D0),1))]) for j,D0 in enumerate(blocks)])
        sol=linprog(np.r_[np.zeros(nc),[1/sc[0],.8/sc[1],.6]],
                    A_ub=A,b_ub=-np.concatenate(res),bounds=[(-.08,.08)]*nc+[(0,None)]*3,method='highs',
                    options={'time_limit':15.})
        if not sol.success:steps.append(dict(solver=sol.message));break
        dx=sol.x[:nc];best=None;start=merit([work,held])
        for amp in [1.,.5,.25,.125,.0625]:
            try:
                v=[W.get(u,c+amp*dx)[1],H.get(h,c+amp*dx)[1]]
            except (ValueError,np.linalg.LinAlgError):continue
            cost=merit(v)
            if cost<start-2.e-7 and (best is None or cost<best[0]):best=cost,amp,v
        if best is None:steps.append(dict(rejected=True));break
        cost,amp,(work,held)=best;c+=amp*dx
        steps.append(dict(cost=cost,amplitude=amp,work=work,held=held))
        print('REAL_MEDIAN_STEP',json.dumps(steps[-1]),flush=True)
        np.savez_compressed(out/'true-spatial-median-controls.npz',c=c,twist=pose[0])
    for idx,(m,ang,base) in enumerate(groups):
        Y,now,_=m.get(ang,c);v=outlist[idx];v['final']=now
        np.savez_compressed(out/('whole-physical-median-final-'+v['layout']+'.npz'),x=m.x,u=ang,jet=Y)
    # Both actual marked points have x- and angle-dependent base anchors.
    mark=[]
    for mm in o.hard():
        one=Map(o,q,coeff,mm.x,192,pose);target=inclined.spin(mm.raw[0,0][None],2.38)[0]+[0,0,-.96]
        val=one.s[0].get(mm.u,c)[0][0,0]
        mark.append(float(np.linalg.norm(val-target)))
    report=dict(states=outlist,steps=steps,marker_error=mark,pose_angle=pose[0],coefficient=c.tolist())
    (out/'actual-median-physical-latitudes-report.json').write_text(json.dumps(report))
    print('COMPLETE_TERMINAL_MEDIAN',json.dumps(report),flush=True)


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),*[Path(v) for v in sys.argv[2:]])
