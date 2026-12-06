"""Whole receiver-free cap shape, with moving axial and transverse coordinates and a positive periodic material clock."""
import json, sys, time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog,brentq
from numpy.polynomial import Polynomial as Poly
import r940_preserve_all_four_certified_mirror_rails_during_a_whole_latitude_shape_change_and_invert_the_true_positive_material_arclength_in_the_original_rim_chart as old
base=old.base;rail=old.rail;J=old.J;app=old.app;TAU=2*np.pi
class World(old.World):
    def jet(self,u,t):
        u=float(np.asarray(u).ravel()[0]);t=np.asarray(t,dtype=float).ravel();U=J.param(np.full(len(t),u),1);T=J.param(t,2)
        if u>=1:return base.World.jet(self,np.full(len(t),u),t)
        eps=.0005;v=np.tanh(u/eps)
        S=U.fn(np.full(len(t),app.W+eps*v),np.full(len(t),1-v*v),np.full(len(t),-2*v*(1-v*v)/eps))
        _,B,_=rail.charts(self.rim.jet(S.v[0],t));B[0]=t+(B[0]-t+np.pi)%TAU-np.pi
        ang=rail.compose(B,S,T);ang=ang+U.poly(rail.step)*(T-ang)
        if np.min(ang.v[2])<=0:raise ArithmeticError('angle orientation')
        W=base.World.jet(self,U.v[0],ang.v[0])
        return np.stack([rail.compose(W[:,:,j],U,ang).v for j in range(3)],axis=2)
def clock(u):
    if u<=.015 or u>=.985:return np.zeros(3)
    def smooth(a,b):
        z=np.clip((u-a)/(b-a),0,1)
        if z==0 or z==1:return np.array([z,0,0])
        return np.array([rail.step(z),rail.step.deriv()(z)/(b-a),rail.step.deriv(2)(z)/(b-a)**2])
    return smooth(.015,.12) if u<=.5 else smooth(.985,.88)
def prod(a,b):
    return np.stack((a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]))
def chords(w,field=None):
    delta=lambda v:np.roll(v,-1,axis=0)-v
    v=delta(w[0]);vu=delta(w[1]);vuu=delta(w[3]);ll=np.linalg.norm(v,axis=1);T=v/ll[:,None]
    dot=lambda x,y:(x*y).sum(axis=1)
    s=dot(T,vu);ss=dot(T,vuu)+(dot(vu,vu)-s*s)/ll
    if field is None:return np.vstack((ll,s,ss))
    f=delta(field[0]);fu=delta(field[1]);a=dot(T,f);aa=(dot(f,f)-a*a)/ll;sa=dot(T,fu)+(dot(vu,f)-s*a)/ll
    return np.array([ll.sum(),s.sum(),ss.sum(),a.sum(),aa.sum(),sa.sum()])
def solve_radius(w,V,gate,own,goal):
    if gate[0]==0:return np.zeros(3)
    target=own+prod(gate,goal-own)
    der=chords(w,V)[3]
    if der<=.00005:raise ArithmeticError(('physical branch',der))
    L=lambda a:np.linalg.norm(np.roll(w[0]+a*V[0],-1,axis=0)-w[0]-a*V[0],axis=1).sum()
    hi=.025
    while L(hi)<target[0]:hi*=2
    a=brentq(lambda a:L(a)-target[0],0,hi,xtol=1e-14) if target[0]>own[0]+5e-14 else 0.
    l,s,ss,da,daa,dsa=chords(w+a*V,V);ap=(target[1]-s)/da
    return np.array([a,ap,(target[2]-ss-2*dsa*ap-daa*ap*ap)/da])
def elementary(w,t):
    theta=J.param(t,2);sn=(2*theta).sin();m=sn*sn*sn*sn;V=w.copy();V[0,:,2]-=base.Z;V[:,:,0]=0
    for k in range(6):
        b=m*(2*k*theta).cos()
        yield np.stack([(J(V[:,:,i])*b).v for i in range(3)],axis=2)
        axial=np.zeros_like(w);axial[:,:,0]=b.v;yield axial
def volume_direction(w,t):
    delta=lambda x:np.roll(x,-1,axis=0)-x
    v=delta(w[0]);d=delta(w[1]);a=delta(w[3]);length=np.linalg.norm(v,axis=1);T=v/length[:,None]
    dot=lambda x,y:np.einsum('ij,ij->i',x,y)
    dl=dot(T,d);T1=(d-T*dl[:,None])/length[:,None];ddl=dot(T,a)+dot(T1,d)
    T2=(a-T*ddl[:,None]-2*T1*dl[:,None])/length[:,None];jets=[]
    for col in elementary(w,t):
        c,u,uu=[delta(col[j]) for j in [0,1,3]]
        jets.append([dot(T,c).sum(),(dot(T1,c)+dot(T,u)).sum(),(dot(T2,c)+2*dot(T1,u)+dot(T,uu)).sum()])
    z=np.array(jets);D=np.sqrt(.01+z[:,0]@z[:,0]);D1=(z[:,0]@z[:,1])/D;D2=(z[:,1]@z[:,1]+z[:,0]@z[:,2]-D1**2)/D
    v=z[:,0]/D;u=(z[:,1]-v*D1)/D;uu=(z[:,2]-v*D2-2*u*D1)/D
    if z[:,0]@v<.00005:raise ArithmeticError(('all twelve physical shape gradients degenerate',z[:,0].tolist()))
    return np.column_stack((v,u,uu))
def combined(w,t,co):
    out=np.zeros_like(w)
    for f,(v,s,ss) in zip(elementary(w,t),co):
        out+=v*f;out[1]+=s*f[0];out[3]+=2*s*f[1]+ss*f[0];out[4]+=s*f[2]
    return out
class ChordClock:
    def __init__(self,w,g):
        f=chords(w);self.n=f.shape[1];self.h=TAU/self.n;self.L=f.sum(axis=1)
        cc=(f+np.roll(f,1,axis=1))/(2*self.h)
        cc=self.L[:,None]/TAU+prod(g[:,None],cc-self.L[:,None]/TAU)
        self.p=np.stack(((np.roll(cc,1,axis=1)+4*cc+np.roll(cc,-1,axis=1))/6,(-np.roll(cc,1,axis=1)+np.roll(cc,-1,axis=1))/2,(np.roll(cc,1,axis=1)-2*cc+np.roll(cc,-1,axis=1))/2,(-np.roll(cc,1,axis=1)+3*cc-3*np.roll(cc,-1,axis=1)+np.roll(cc,-2,axis=1))/6))
        self.intp=self.p/np.arange(1,5)[:,None,None];mass=self.h*self.intp.sum(0)
        self.summed=np.column_stack((np.zeros(3),np.cumsum(mass,axis=1)));self.L=self.summed[:,-1]
        if cc[0].min()<=0:raise ArithmeticError('positive periodic material density')
    def map(self,t):
        h=self.h;q=t/TAU;target=q*self.L[0];i=np.clip(np.searchsorted(self.summed[0],target,side='right')-1,0,self.n-1)
        lo=np.zeros_like(t);hi=np.ones_like(t)
        z=np.clip((target-self.summed[0,i])/(self.summed[0,i+1]-self.summed[0,i]),0,1)
        for _ in range(50):
            vec=np.asarray([z**j for j in range(4)])
            rho=(self.p[:,:,i]*vec[:,None]).sum(0);y=self.summed[:,i]+h*z*(self.intp[:,:,i]*vec[:,None]).sum(0)
            e=y[0]-target;act=np.abs(e)>5e-14
            if not np.any(act):break
            hi=np.where(act&(e>0),z,hi);lo=np.where(act&(e<0),z,lo);nxt=z-e/(h*rho[0]);z=np.where(act,np.where((nxt>lo)&(nxt<hi),nxt,(lo+hi)/2),z)
        if np.max(abs(e))>3e-11:raise ArithmeticError(('periodic polynomial inverse',np.max(abs(e))))
        rv=(self.p[1,0,i]+2*z*self.p[2,0,i]+3*z*z*self.p[3,0,i])/h
        A=(q*self.L[1]-y[1])/rho[0];B=self.L[0]/(TAU*rho[0])
        C=(q*self.L[2]-y[2]-2*rho[1]*A-rv*A*A)/rho[0]
        D=(self.L[1]/TAU-(rho[1]+rv*A)*B)/rho[0];E=-rv*B*B/rho[0]
        return J(np.vstack(((i+z)*h,A,B,C,D,E))),float(np.max(abs(e)))
class MaterialCap:
    def __init__(self,M,cfg):
        self.M=M;self.nodes=TAU*np.arange(cfg['polygon'])/cfg['polygon']
    def slice(self,u,t,coef,g,CC,co):
        ang,res=CC.map(t);W=self.M.jet(u,ang.v[0]);V=combined(W,ang.v[0],co);W=old.transform(W,V,coef)
        U=J.param(np.full(len(t),u),1)
        return np.stack([rail.compose(W[:,:,j],U,ang).v for j in range(3)],axis=2),res
def metric(W):
    f=app.fundamental(W);return f,float(abs(f[5]).max())
def annular_fields(t,b,nr,nt):
    # Two independent Cartesian physical fields, preserving the exact two axial
    # and two transverse meridians with their derivatives through order two.
    knots=np.r_[np.zeros(5),np.linspace(0,1,nr-3),np.ones(5)];N=len(knots)-6
    S=BSpline(knots,np.eye(N),5,extrapolate=False)
    rad=[np.nan_to_num(S(t,nu=i))[:,3:-3] for i in range(3)]
    phi=J.param(b,2);h=(2*phi).sin();mask=h*h*h*h
    ang=np.stack([(mask*(2*k*phi).cos()).v for k in range(nt)],axis=2)
    return np.stack([(rad[i][:,:,None]*ang[j][:,None,:]).reshape(len(t),-1) for i,j in [(0,0),(1,0),(0,2),(2,0),(1,2),(0,5)]])
def columns(W,t,theta,count=19,freq=5):
    # The scalar field is expressed in fixed material coordinates. Both the
    # axial direction and the transverse vector of the current fixed parent are real XYZ fields.
    B=annular_fields(t,theta,count,freq);V=W.copy();V[:,:,0]=0.;V[0,:,2]-=base.Z
    C=np.zeros((6,len(t),2*B.shape[2],3));n=B.shape[2];C[:,:,:n,0]=B
    for d,(i,j) in enumerate([(0,0),(1,0),(2,0),(3,0),(4,0),(5,0)]):
        a=B[d,:,:,None]*V[0,:,None,:]
        if d>0:a+=B[0,:,:,None]*V[d,:,None,:]
        if d==3:a+=2*B[1,:,:,None]*V[1,:,None,:]
        if d==4:a+=B[1,:,:,None]*V[2,:,None,:]+B[2,:,:,None]*V[1,:,None,:]
        if d==5:a+=2*B[2,:,:,None]*V[2,:,None,:]
        C[:,:,n:]=a
    return C
def update(W,t,theta,Gref,rng):
    f,peak=metric(W);T,G,N,A,II,K,U=f
    ids=np.unique(np.r_[np.argpartition(np.max(abs(K),axis=1),-min(240,len(t)))[-min(240,len(t)):],np.arange(rng%9,len(t),9)])
    C=columns(W[:,ids],t[ids],theta[ids]);Jc=C[1:3].transpose(1,0,2,3);Tc=T[ids];normal=N[ids];Ki=K[ids];rows=[];support=[]
    for h in range(2):
        v=U[ids,:,h];tang=np.einsum('ni,nij->nj',v,Tc)
        acc=W[3,ids]*v[:,0,None]**2+2*W[4,ids]*(v[:,0]*v[:,1])[:,None]+W[5,ids]*v[:,1,None]**2
        Da=C[3]*v[:,0,None,None]**2+2*C[4]*(v[:,0]*v[:,1])[:,None,None]+C[5]*v[:,1,None,None]**2
        coeff=np.linalg.solve(G[ids],np.einsum('nij,nj->ni',Tc,acc)[...,None])[...,0]
        dnormal=-np.einsum('ni,nimj,nj->nm',coeff,Jc,normal)
        DT=np.einsum('ni,nimj->nmj',v,Jc)
        rows.append(dnormal+np.einsum('nj,nmj->nm',normal,Da)-2*Ki[:,h,None]*np.einsum('nj,nmj->nm',tang,DT))
    R=np.concatenate(rows);v=np.concatenate((Ki[:,0],Ki[:,1]));Kscale=max(1,peak)
    L=np.linalg.inv(np.linalg.cholesky(Gref[ids]));Gwhite=L@G[ids]@L.transpose(0,2,1);lam,vec=np.linalg.eigh(Gwhite)
    metric_rows=[]
    for h in range(2):
        q=np.einsum('nji,nj->ni',L,vec[:,:,h]);a=np.einsum('ni,nij->nj',q,Tc);d=np.einsum('ni,nimj->nmj',q,Jc);metric_rows.append(2*np.einsum('nj,nmj->nm',a,d))
    H=np.concatenate(metric_rows);sv=np.concatenate([lam[:,0]-1,lam[:,1]-1]);Gscale=max(.01,np.abs(sv).max())
    stack=np.r_[R/Kscale,-R/Kscale,.85*H/Gscale,-.85*H/Gscale];basev=np.r_[v/Kscale,-v/Kscale,.85*sv/Gscale,-.85*sv/Gscale]
    res=linprog(np.r_[np.zeros(R.shape[1]),1.],A_ub=np.column_stack((stack,-np.ones(len(stack)))),b_ub=-basev,bounds=[(-.035,.035)]*R.shape[1]+[(0,None)],method='highs')
    return None if not res.success else res.x[:-1]
def apply(W,t,theta,c):
    result=W.copy()
    for i in range(0,len(t),128):
        z=slice(i,i+128);result[:,z]+=np.einsum('lnmc,m->lnc',columns(W[:,z],t[z],theta[z]),c)
    return result
def hard(M):
    h=app.native.disk_obstacles(M.lam);del h['receiver']
    s,a=np.meshgrid(np.linspace(0,app.W,9),TAU*(np.arange(491)+.193)/491,indexing='ij')
    w=M.rim.jet(s,a);n=np.cross(w[1],w[2]);n/=np.linalg.norm(n,axis=1)[:,None];h['original-helical-annulus']=w[0],n;return h
def main(cfg,out):
    out.mkdir(exist_ok=True);start=time.perf_counter();W=[World(l,cfg) for l in cfg['phases']];M=[MaterialCap(w,cfg) for w in W]
    import os
    hardparts=[];layouts=[];rows=[];saved=[]
    for i in range(len(W)):
        z=np.load(Path(os.environ['RUNNER_TEMP'])/'registered'/f'retained-source-disks-and-rectifying-annulus-{i}.npz');hardparts.append({key:(z[key+'_X'],z[key+'_N']) for key in ['upper','lower','original-helical-annulus']})
    for j,(nx,nb,off) in enumerate(cfg['shape_layouts']):
        us=np.unique(np.r_[np.linspace(.008,.992,nx),0,.0005,.006,.997,1.,1.22,1.61,1.97]);theta=TAU*(np.arange(nb)+off)/nb
        ds=[];allw=[[] for _ in M];seam=[];physical=[];maxerr=0;held=[]
        for u in us:
            work=[m.M.jet(u,m.nodes) for m in M];CO=[volume_direction(w,m.nodes) for w,m in zip(work,M)];V=[combined(w,m.nodes,co) for w,m,co in zip(work,M,CO)]
            own=[chords(w).sum(axis=1) for w in work];v=np.stack(own);av=v.mean(0);D=v-av;norm=np.sqrt(.0001+D[:,0]@D[:,0]);p=D[:,0]@D[:,1]/norm
            goal=av+np.array([norm,p,(D[:,1]@D[:,1]+D[:,0]@D[:,2]-p*p)/norm])
            g=clock(u);params=[];pval=[]
            for i,(m,w,f,owed) in enumerate(zip(M,work,V,own)):
                par=solve_radius(w,f,g,owed,goal);params.append(dict(radial=par.tolist(),physical_coefficients=CO[i].tolist()));ww=old.transform(w,f,par);CC=ChordClock(ww,g)
                tg=(m.nodes+.231*TAU/len(m.nodes))%TAU;wc=m.M.jet(u,tg);wc=old.transform(wc,combined(wc,tg,CO[i]),par);pval.append(float(chords(wc)[0].sum()))
                o,e=m.slice(u,theta,par,g,CC,CO[i]);maxerr=max(maxerr,e);allw[i].append(o)
                if u==0:seam.append(np.max(abs(o-m.M.rim.jet(np.full(len(theta),app.W),theta)),axis=(1,2)).tolist())
            physical.append(params);held.append(pval)
        t=np.repeat(us,nb);b=np.tile(theta,len(us));allw=[np.concatenate(ww,axis=1) for ww in allw]
        gg=np.mean([metric(ww)[0][1] for ww in allw],axis=0)
        for i,ww in enumerate(allw):np.savez_compressed(out/f'initial-registered-whole-cap-{j}-{i}.npz',t=t,u=b,W=ww,reference=gg)
        layouts.append((t,b,gg,allw));saved.append(dict(material_inverse=maxerr,seam=seam,held_perimeter=held,physical=physical))
        (out/'radial-registration-audit.json').write_text(json.dumps(saved,default=lambda a:a.tolist())+'\n')
    def read(w,j):
        t,b,g,_=layouts[j];f,pk=metric(w);Q=np.linalg.inv(np.linalg.cholesky(g));v=np.linalg.eigvalsh(Q@f[1]@Q.transpose(0,2,1))-1
        return np.array([pk,abs(v).max()])
    from scipy.spatial import cKDTree
    trees=[{key:cKDTree(parent[0]) for key,parent in obj.items()} for obj in hardparts]
    def rolling(w,i):
        N=app.fundamental(w)[2];Q=cKDTree(w[0]);low=.991
        for sign in [-1.,1.]:
            C=w[0]+sign*base.r*N;low=min(low,float(Q.query(C)[0].min()))
            for key,(X,n) in hardparts[i].items():
                low=min(low,float(trees[i][key].query(C)[0].min()),float(Q.query(X+sign*base.r*n)[0].min()))
        return low
    history=[]
    for i in range(len(M)):
        for it in range(cfg['physical_steps']):
            t,b,g,ww=layouts[0];parent=[z[3][i] for z in layouts];before=np.stack([read(w,j) for j,w in enumerate(parent)]);c=update(parent[0],t,b,g,it)
            if c is None:break
            old_ball=np.array([rolling(w,i) for w in parent])
            for a in [1.,.45,.2,.08,.03]:
                trial=[apply(w,L[0],L[1],a*c) for w,L in zip(parent,layouts)];after=np.stack([read(w,j) for j,w in enumerate(trial)])
                if np.all(after[:,0]<before[:,0]-1e-7) and np.all(after[:,1]<1.025*before[:,1]+.003):
                    new_ball=np.array([rolling(w,i) for w in trial])
                    if np.all(new_ball>=old_ball-1e-9):break
            else:history.append([i,it,'rejected',before.tolist()]);break
            for j,z in enumerate(trial):layouts[j][3][i]=z
            np.savez_compressed(out/f'physical-step-{i}-{it}.npz',coeff=a*c)
            history.append([i,it,a,before.tolist(),after.tolist(),old_ball.tolist(),new_ball.tolist()])
    for j,(t,b,g,X) in enumerate(layouts):
        scores=[read(w,j).tolist() for w in X];signed,diam=app.cap_stats(X,hardparts,np.maximum(2-t,.0001))
        for i,w in enumerate(X):np.savez_compressed(out/f'physical-and-material-whole-cap-{j}-{i}.npz',t=t,u=b,W=w,reference=g)
        rows.append(dict(layout=j,shape_and_common_metric=scores,ordered_rolling_balls=signed,initial_diameter_lower=diam))
    report=dict(layouts=rows,history=history,elapsed=time.perf_counter()-start);print('TRUE_FINITE_DENSITY_AND_FOUR_RAIL_SHAPE',json.dumps(report),flush=True);(out/'summary.json').write_text(json.dumps(report)+'\n')
if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
