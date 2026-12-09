"""Pull back polar position and its derivatives to arbitrary observed gradient and curvature feet."""
import numpy as np
from scipy.special import logsumexp

# Cardinal polynomials for position, first and second physical derivative
# at the two ends of a normalized quintic Hermite interval.
P5=np.array([[1.,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
             [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]]).T


class Samples:
    def __init__(self,primary,l,u):
        self.shape=(len(l),6,3);self.groups=[]
        nodes=primary.l;theta=primary.d['material_angle'];N=len(theta);freq=np.arange(N//2+1)
        ins=(l>=nodes[0])&(l<=nodes[-1]);ids=np.flatnonzero(ins);x=l[ins]
        left=np.clip(np.searchsorted(nodes,x,side='right')-1,0,len(nodes)-2)
        for j in np.unique(left):
            for right in (False,True):
                test=(left==j)&((x>(nodes[j]+nodes[j+1])/2)==right)
                jj=ids[test]
                if not len(jj):continue
                a,b=(j+1,j) if right else (j,j+1);h=nodes[b]-nodes[a];t=(l[jj]-nodes[a])/h
                # The two endpoint orders (0,1,2) use physical, not parametric, units.
                ht=h**np.array([0,1,2,0,1,2],float)
                H=[]
                for dc in range(3):
                    pol=np.polynomial.polynomial.polyder(P5,m=dc,axis=0)
                    H.append((np.vander(t,N=len(pol),increasing=True)@pol)*ht/h**dc)
                shifted=np.exp(1j*(u[jj]-theta[0])[:,None]*freq)
                E=[np.fft.irfft(np.conj(shifted*(1j*freq)**k),n=N,axis=1) for k in range(3)]
                self.groups.append((jj,a,b,np.asarray(H),E))
    def forward(self,delta):
        ans=np.zeros(self.shape)
        for jj,a,b,H,E in self.groups:
            y=np.stack([delta[row,:,j] for row in (a,b) for j in (0,2,5)],axis=1)
            for angular in range(3):
                v=(E[angular]@y.reshape(y.shape[0],-1)).reshape(-1,6,3)
                for depth,slot in enumerate(((0,2,5),(1,4),(3,))[angular]):
                    ans[jj,slot]=np.einsum('nk,nkc->nc',H[depth],v)
        return ans
    def transpose(self,z,outer):
        for jj,a,b,H,E in self.groups:
            q=np.zeros((outer.shape[1],6,3))
            for angular in range(3):
                v=np.zeros((len(jj),6,3))
                for depth,slot in enumerate(((0,2,5),(1,4),(3,))[angular]):
                    v+=H[depth,:,:,None]*z[jj,slot,None,:]
                q+=(E[angular].T@v.reshape(len(jj),18)).reshape(-1,6,3)
            for h,row in enumerate((a,b)):
                for k,slot in enumerate((0,2,5)):outer[row,:,slot]+=q[:,3*h+k]
        return outer


def polar_field(l,u,cut):
    v=np.stack([np.cos(u),np.sin(u)],axis=1);v1=np.stack([-np.sin(u),np.cos(u)],axis=1)
    x=l/cut;t=np.maximum(0.,1.-x*x);f=l*t**4;fp=t**4-8*x*x*t**3;fpp=(-24*x*t**3+48*x**3*t**2)/cut
    return np.stack([f[:,None]*v,f[:,None]*v1,fp[:,None]*v,-f[:,None]*v,fp[:,None]*v1,fpp[:,None]*v],axis=1)


def weighted_max(values,tau,zero=False):
    w=values/tau
    e=logsumexp(w)
    if zero:e=np.logaddexp(e,0.)
    return float(tau*e),np.exp(w-e)


def global_pressure(W,f,r,D,orient,ray,gt=.0015,ft=.00025,xt=.0002):
    # Full trace-free and scalar Gram errors, signed normal and both focal cones.
    # Every point participates in one global soft maximum for its true matrix.
    f=f[:,None];X=W[:,0];U=W[:,1]/f;V=W[:,2];A=W[:,3]/f**2;B=W[:,4]/f;C=W[:,5]
    dot=lambda a,b:np.einsum('ni,ni->n',a,b)
    n=np.cross(U,V);area=np.maximum(np.linalg.norm(n,axis=1),1e-14);n/=area[:,None]
    g=np.stack([dot(U,U),dot(U,V),dot(U,V),dot(V,V)],axis=1).reshape(-1,2,2)
    II=np.stack([dot(n,A),dot(n,B),dot(n,B),dot(n,C)],axis=1).reshape(-1,2,2)
    eig,vectors=np.linalg.eigh(g-np.eye(2))
    cost,p=weighted_max(np.concatenate([eig,-eig],axis=1),gt)
    wt=p[:,:2]-p[:,2:];G=(vectors*wt[:,None,:])@vectors.transpose(0,2,1)
    Z=np.zeros_like(G)
    for s in (-1.,1.):
        ev,E=np.linalg.eigh(g+s*r*II)
        v,p=weighted_max(.001-ev,ft,True);cost+=3*v
        gg=-3*(E*p[:,None,:])@E.transpose(0,2,1);G+=gg;Z+=s*r*gg
    aa=orient*n;sup=dot(aa,X*ray)-r*dot(n,n*ray)
    v,p=weighted_max(.012-sup,ft,True);cost+=3*v;sv=-3*p
    norm=np.maximum(np.linalg.norm(X,axis=1),1e-16);point=2*norm-D
    v,p=weighted_max(point+.00030,xt,True);cost+=1.5*v;op=1.5*p
    dn=Z[:,0,0,None]*A+2*Z[:,0,1,None]*B+Z[:,1,1,None]*C
    dn+=sv[:,None]*(orient*X*ray-2*r*n*ray)
    cr=(dn-n*dot(n,dn)[:,None])/area[:,None]
    dX=sv[:,None]*aa*ray+2*op[:,None]*X/norm[:,None]
    du=2*G[:,0,0,None]*U+2*G[:,0,1,None]*V+np.cross(V,cr)
    dv=2*G[:,1,1,None]*V+2*G[:,1,0,None]*U+np.cross(cr,U)
    loads=np.stack([dX,du/f,dv,Z[:,0,0,None]*n/f**2,2*Z[:,0,1,None]*n/f,Z[:,1,1,None]*n],axis=1)
    chol=np.linalg.inv(np.linalg.cholesky(g));k=np.linalg.eigvalsh(chol@II@chol.transpose(0,2,1))
    return cost,loads,dict(gram=float(abs(eig).max()),focal=float(r*abs(k).max()),point=float(point.max()),support=float(sup.min()))

def physical_feet(carrier,mapper,metric,primitive,phase,rmax,material):
    from actual_paired_coordinates import metric_jets,second
    batches=[]
    for st in range(0,len(material),2800):
        z=material[st:st+2800];Q=mapper(z);q=Q[:,0,0]+1j*Q[:,0,1];r=np.abs(q)
        keep=(r>1e-8)&(r<=rmax)
        if not np.any(keep):continue
        z,Q,q,r=z[keep],Q[keep],q[keep],r[keep];W=carrier.evaluate(z)
        sp,v1,f,ps,pss=metric_jets(metric,r);a=primitive(r);u=np.angle(q)+a[:,1]+phase
        ray=q/r;qr=ray*(1-1j*r*ps);qrr=ray*(-2j*ps-r*ps*ps-1j*r*pss)
        qq=np.stack([q,1j*q,qr/sp,-q,1j*qr/sp,qrr/sp**2-qr*v1/sp**3],axis=1)
        targ=np.stack([qq.real,qq.imag],axis=2);I=np.linalg.inv(Q[:,1:3]);du=targ[:,1:3]@I
        X=W.copy();X[:,1:3]=du@W[:,1:3]
        for j,(b,c) in enumerate(((0,0),(0,1),(1,1))):
            U,V=du[:,b],du[:,c];d2=np.einsum('ni,nij->nj',targ[:,3+j]-second(Q,U,V),I)
            X[:,3+j]=np.einsum('ni,nij->nj',d2,W[:,1:3])+second(W,U,V)
        batches.append((X,f,a[:,0],u,z))
    return tuple(np.concatenate(y) for y in zip(*batches))


def ranked(W,f,m,n):
    U=W[:,1]/f[:,None];V=W[:,2];cross=np.cross(U,V);N=cross/np.linalg.norm(cross,axis=1)[:,None]
    T=np.stack([U,V],axis=1);g=T@T.transpose(0,2,1);eg=np.linalg.eigvalsh(g)
    A=W[:,3]/f[:,None]**2;B=W[:,4]/f[:,None];C=W[:,5]
    dot=lambda a,b:np.sum(a*b,axis=1)
    sf=np.stack([dot(N,A),dot(N,B),dot(N,B),dot(N,C)],axis=1).reshape(-1,2,2)
    iv=np.linalg.inv(np.linalg.cholesky(g));ev=np.linalg.eigvalsh(iv@sf@iv.transpose(0,2,1))
    return np.unique(np.concatenate([np.argsort(row)[-n:] for row in [eg[:,1]-1,1-eg[:,0],m.r*abs(ev).max(axis=1),2*np.linalg.norm(W[:,0],axis=1)-m.D]]))


def relative_traces(m,state):
    # Preserve the new displacement itself before adding the large absolute
    # world coordinates. Converting back by subtraction loses tiny Hessian
    # loads in the closest pair of saved radial Hermite knots.
    z,za,pos,neg,abase,da=state;c,cp,cpp=m.c,m.cp,m.cpp
    P,C,V=pos[0],pos[1],pos[4];S,D,U=neg[0][::-1],neg[1][::-1],neg[4][::-1]
    mul=lambda A,x:np.einsum('...ij,...j->...i',A,x)
    a=mul(C-np.eye(3),abase)+mul(C,da);b=mul(D-np.eye(3),abase)+mul(D,da)
    out=np.zeros_like(m.W)
    out[:,:,0]=(1-c)*P+c*S
    out[:,:,2]=(1-c)*V+c*U+cp*(S-P)
    out[:,:,5]=(1-c)*a+c*b+2*cp*(U-V)+cpp*(S-P)
    return out

def pull_controls(m,cache,gx,gv,gh):
    from relative_frame_world import adjoint
    z,za,pos,neg,abase,da=cache
    dot=lambda a,b:np.sum(a*b,axis=-1)
    c,cp,cpp=m.c,m.cp,m.cpp;R,o=m.R,m.h
    gp=(1-c)*gx-cp*gv-cpp*gh;gs=c*gx+cp*gv+cpp*gh
    gvp=(1-c)*gv-2*cp*gh;gvs=c*gv+2*cp*gh
    base=abase+da;ga=(1-c)*gh;gb=c*gh;C=pos[1];D=neg[1][::-1]
    gC=ga[:,:,:,None]*base[:,:,None,:];gD=gb[:,:,:,None]*base[:,:,None,:]
    ff=np.einsum('...i,...ij->...j',ga,C)+np.einsum('...i,...ij->...j',gb,D)
    t,v,n=R[:,:,:,0],R[:,:,:,1],R[:,:,:,2]
    ac=(o[:,:,1,None]+z[:,:,1,None])*t-(o[:,:,3,None]+z[:,:,3,None])*n
    go=adjoint(m.l,R,o,z,pos,gp,gC,gvp)
    go+=adjoint(m.l[::-1],R[::-1],o[::-1],z[::-1],neg,gs[::-1].copy(),gD[::-1].copy(),gvs[::-1].copy())[::-1]
    go[:,:,0]+=dot(ff,ac);go[:,:,1]+=(o[:,:,0]+z[:,:,0])*dot(ff,t);go[:,:,3]-=(o[:,:,0]+z[:,:,0])*dot(ff,n)
    grad=np.einsum('ki,kub,uj->bij',m.S,go,m.A,optimize=True)
    grad[0]+=m.S1.T@dot(ff,v)@m.A
    return grad.ravel()


class FixedFeet:
    def __init__(self,m,X,f,l,u,p0,cut,n0):
        self.X=X;self.f=f;self.l=l;self.u=u
        self.polar=polar_field(l,u,cut);self.map=Samples(m,l,u)
    def at(self,m,delta,p):return self.X+self.map.forward(delta)+self.polar@p[m.nframe:].reshape(2,3)
    def sub(self,m,ids,p,cut):
        return FixedFeet(m,self.X[ids],self.f[ids],self.l[ids],self.u[ids],p,cut,0)


def main():
    import json,sys,time
    from pathlib import Path
    from scipy.optimize import brentq,minimize
    from relative_frame_world import Relative,true_polar_jets,continuous_correction,periodic
    from actual_paired_coordinates import load,restore,prim
    cp,root,out=map(Path,sys.argv[1:]);c=json.loads(cp.read_text());out.mkdir(exist_ok=True,parents=True)
    old=load(root/'actual-relative-physical-correction.npz');p=old['coefficients'].copy();original=p.copy()
    if str(old['pair'])!=c['actual_joint_state_sha256']:raise ValueError('incorrect frame parent')
    cut=float(old['polar_cutoff']);summary=json.loads((root/'summary.json').read_text())
    pole=true_polar_jets(load(root/'actual-polar-point-world-and-comparison.npz'),summary)
    fields=[Relative(load(root/f'parent-physical-orthogonal-four-generator-field-{j}.npz'),c['radial_controls'],c['angular_controls'],pole,cut) for j in range(3)]
    m=fields[1]
    if any(str(i.d['pair'])!=c['actual_joint_state_sha256'] for i in fields):raise ValueError('incorrect comparison map')
    base=m.actual(p)[0];delta=base-m.W-m.polar@p[m.nframe:].reshape(2,3)
    stored=old['delta_position_and_two_radial_traces']
    # This predecessor was rejected on genuine contacts. Its stored position,
    # not a repeated floating-point Cayley integration, determines contact rows.
    # The actual optimization parent below is the exactly zero relative field.
    routine_discrepancy=float(np.max(abs(stored-delta[:,:,[0,2,5]])))
    print('RETAINED_REJECTED_WITNESS_POSITION',json.dumps(dict(reconstruction_difference=routine_discrepancy)),flush=True)
    delta=np.zeros_like(m.W)
    for jj,slot in enumerate((0,2,5)):delta[:,:,slot]=stored[:,:,jj]
    carrier,mapper,metric,co,parent,pair=restore(root,c)
    dense=co.primitive.sol
    co.primitive.sol=lambda v: dense(v) if np.asarray(v).size else np.empty((1,0))
    rmax=brentq(lambda rr:float(co.depth(np.array([rr*rr]))[0])-float(parent['blend_core']),np.sqrt(.97),1.,xtol=4e-15)
    at=prim(metric,rmax);phase=float(co.six(np.array([[rmax,0.]]))[0,0,0])-at([rmax])[0,1]
    physical=np.unique(np.r_[parent['complete_mandatory_physical_points'],load(root/'independent-new-Cauchy-cap-witnesses.npz')['material_points']])
    groups=[]
    def add(X,f,l,u,n):
        full=FixedFeet(m,X,f,l,u,p,cut,n);current=full.at(m,delta,p)
        ids=ranked(current,f,m,n)
        subset=full.sub(m,ids,p,cut);groups.append((full,subset))
    X,f,l,u,zz=physical_feet(carrier,mapper,metric,at,phase,rmax,physical)
    add(X,f,l,u,c['old_witness_count_per_constraint'])
    for g in (fields[0],fields[2]):
        aa,bb=np.meshgrid(g.l,g.d['material_angle'],indexing='ij')
        ff=np.broadcast_to(g.f[:,None],aa.shape)
        add(g.W.reshape(-1,6,3),ff.ravel(),aa.ravel(),bb.ravel(),c['diagnostic_count_per_constraint'])
    # The previous correction worsened focal and metric on the authentic feet.
    # Keep it only to identify active rows; start the actual solve at the original parent.
    p=np.zeros_like(p)
    def objective(p):
        W,state=m.actual(p);pp=p[m.nframe:].reshape(2,3);delta=relative_traces(m,state)
        subsets=[v[1] for v in groups]
        Ws=[W.reshape(-1,6,3)]+[j.at(m,delta,p) for j in subsets]
        fs=[np.broadcast_to(m.f[:,None],W.shape[:2]).ravel()]+[j.f for j in subsets]
        val,loads,report=global_pressure(np.concatenate(Ws),np.concatenate(fs),m.r,m.D,m.orient,m.P)
        n=len(Ws[0]);primary=loads[:n].reshape(W.shape);gp=np.einsum('lusk,lusc->kc',m.polar,primary,optimize=True)
        GX=primary[:,:,0]-periodic(primary[:,:,1])+periodic(primary[:,:,3],2)
        GV=primary[:,:,2]-periodic(primary[:,:,4]);GH=primary[:,:,5].copy()
        add=np.zeros_like(W)
        for j,arr in zip(subsets,Ws[1:]):
            sub=loads[n:n+len(arr)];n+=len(arr)
            gp+=np.einsum('nsk,nsc->kc',j.polar,sub,optimize=True);j.map.transpose(sub,add)
        gf=pull_controls(m,state,GX+add[:,:,0],GV+add[:,:,2],GH+add[:,:,5])
        pd=m.pole[1:3]+pp;D=pd@pd.T-np.eye(2);val+=.01*np.sum(D*D);gp+=.04*D@pd
        return val,np.r_[gf,gp.ravel()]
    def price(p):
        W,st=m.actual(p);delta=relative_traces(m,st)
        rows=[m.energy(p,True,supplied=W)[0]]
        for full,_ in groups:
            _,_,a=global_pressure(full.at(m,delta,p),full.f,m.r,m.D,m.orient,m.P)
            rows.append(dict(peak_gram=a['gram'],focal=a['focal'],point=a['point'],support=a['support']))
        return rows
    def emit(k,x):print(k,json.dumps(x,allow_nan=False),flush=True)
    val,J=objective(p);rng=np.random.default_rng(931);v=rng.standard_normal(len(p));v/=np.linalg.norm(v)
    fd=[]
    for eps in (2e-5,5e-6,1e-6,5e-7,1e-7):
        h=(objective(p+eps*v)[0]-objective(p-eps*v)[0])/(2*eps);fd.append([eps,h,float(J@v),float(abs(h-J@v))])
    emit('ALL_ACTIVE_GLOBAL_PRESSURE_ADJOINT',fd)
    if min(a[3] for a in fd)>2e-6*max(1,abs(float(J@v))):raise ArithmeticError('global pressure adjoint did not pass')
    base=price(p);emit('RESTORED_ACCEPTED_FRAME_WITH_ORIGINAL_WITNESSES',base)
    history=[];last=base
    def norm(x):return (max(y['peak_gram'] for y in x),max(y['focal'] for y in x),max(y['point'] for y in x),min(y['support'] for y in x))
    for stage in range(c['stages']):
        curr=p.copy();bd=c['control_trust']/(1+stage/8)
        res=minimize(objective,curr,jac=True,method='L-BFGS-B',bounds=list(zip(curr-bd,curr+bd)),
                     options=dict(maxiter=c['inner_steps'],ftol=1e-12,gtol=5e-8,maxls=14))
        prev=norm(last);did=False
        for j in range(11):
            step=2.**(-j);trial=curr+step*(res.x-curr);rows=price(trial);nn=norm(rows)
            # The original off-grid focal factor may already exceed 1. Retain
            # only strict global metric descent with nonincreasing violation.
            ok=nn[0]<prev[0]-1e-9 and nn[1]<=max(1.,prev[1])+1e-10 and nn[2]<=max(0.,prev[2])+1e-10 and nn[3]>.012
            record=dict(stage=stage+1,factor=step,accepted=bool(ok),peak=nn,original_group_reports=rows)
            history.append(record);emit('FULL_SAMPLE_FRAME_PRESSURE_TRIAL',record)
            if ok:
                p=trial.copy();last=rows;did=True;ww,st=m.actual(p);pc=p[m.nframe:].reshape(2,3)
                dd=relative_traces(m,st)
                np.savez_compressed(out/'actual-relative-physical-correction.npz',coefficients=p,primary_angular=m.d['material_angle'],
                    primary_radial=m.l,polar_coefficient=pc,polar_cutoff=cut,delta_position_and_two_radial_traces=dd[:,:,[0,2,5]],
                    pair=c['actual_joint_state_sha256'],source_world=m.d['source_world'],source_comparison=m.d['source_comparison'])
                break
        (out/'summary.json').write_text(json.dumps(dict(parent=pair['actual_joint_state_sha256'],baseline=base,
                      gradient_audit=fd,history=history),indent=2))
        if not did:break
    emit('FINAL_SAME_FUNCTION_GLOBAL_PRESSURE',dict(stages=sum(int(v['accepted']) for v in history),baseline=norm(base),last=norm(last)))


if __name__=='__main__':main()
