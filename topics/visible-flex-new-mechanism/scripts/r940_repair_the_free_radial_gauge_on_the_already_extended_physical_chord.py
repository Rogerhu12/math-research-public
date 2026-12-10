"""Repair the radial gauge of the accepted extended physical disk under a linear chord constraint.
The new metric on each trial is one full radial profile, not the old frozen profile.
"""
from r940_correct_the_actual_c515_cap_by_nested_cartesian_position_fields_against_its_single_frozen_metric import *
from scipy.linalg import solveh_banded

def deviations(P,Q,stride=1):
    H=tensor(P,Q)
    mean=H[:,::stride].mean(axis=1)
    mean[:,1]=0.
    mean[0,2]=0.
    return H-mean[:,None,:],mean

def augmented(P,Q):
    H,mean=deviations(P,Q)
    H[:,:,0]+=gamma*mean[:,0,None]
    return H,mean

def eight(st,p):
    X=st.fields(p)[0];Q=X-2*quarter(X)
    E=np.linalg.norm(abs(X)-abs(Q),axis=2)
    r,s=np.unravel_index(E.argmax(),E.shape)
    return dict(bound=float(E[r,s]),at=[float(st.g.y[r]),float(st.g.t[s])],
                one=X[r,s].astype(float).tolist(),two=Q[r,s].astype(float).tolist())

def quarter(X):
    t=np.roll(X,-(X.shape[1]//4),axis=1)
    return .5*(X-np.stack([t[:,:,1],-t[:,:,0],t[:,:,2]],axis=2))

def amp(X,i):
    return float(X[i,0,2]-X[i,X.shape[1]//4,2])

def assess(g,X,P,Q,i):
    H,mean=deviations(P,Q,len(g.t)//192)
    a=mean[:,0]+1;c=mean[:,2]+1
    assert min(a.min(),c.min())>.1
    H[:,:,0]/=a[:,None];H[:,:,2]/=c[:,None];H[:,:,1]/=np.sqrt(a*c)[:,None]
    err=cost(H);r,s=np.unravel_index(err.argmax(),err.shape)
    return dict(peak=float(err[r,s]),peak_at=[float(g.y[r]),float(g.t[s])],
                chord=amp(X,i),rms=float(np.sqrt(np.mean(err*err))),
                radius=float(max(np.linalg.norm(X,axis=2).max(),np.linalg.norm(g.pole))),
                profile=(float(a.min()),float(a.max()),float(c.min()),float(c.max())))

class Stage:
    def __init__(self,g,n,k,at):
        self.g=g
        self.i=int(np.argmin(abs(g.y-at)))
        assert abs(g.y[self.i]-at)<2e-12
        B,D,C,T,axis=basis(g.y,g.t,n,k)
        knots=np.r_[np.zeros(5),np.linspace(0,1,n+1),np.ones(5)]
        W=BSpline(knots,np.r_[np.ones(3),np.zeros(n+2)],5)
        B=np.column_stack([W(g.y),B]);D=np.column_stack([W(g.y,1),D])
        self.U=B,D,C,T,axis
        self.fix=axis==2
        self.harm=tuple(quarter(a) for a in (g.X,g.P,g.Q))
        self.dim=(B.shape[1],len(axis))
        self.am0=amp(g.X,self.i)
        v=np.zeros(self.dim)
        v[:,self.fix]=B[self.i,:,None]*(C[0,self.fix]-C[len(C)//4,self.fix])
        v[0,:]=0.
        self.chord=np.r_[v.ravel(),amp(self.harm[0],self.i)]
    def shift(self,p):
        g=self.g
        q=p[:-1].reshape(self.dim).copy()
        q[0,self.fix]=0.
        x,s,t=movement(self.U,q)
        return (x+p[-1]*self.harm[0],s/g.h[:,None,None]+p[-1]*self.harm[1],
                t/g.r[:,None,None]+p[-1]*self.harm[2])
    def fields(self,p):
        return tuple(a+b for a,b in zip((self.g.X,self.g.P,self.g.Q),self.shift(p)))
    def report(self,p):
        g=self.g
        d=assess(g,*self.fields(p),self.i)
        mismatch=abs(d['chord']-self.am0-self.chord@p)
        if mismatch>3e-12:raise ArithmeticError('linear chord')
        return d

    def build(self,p,power):
        g=self.g;X,P,Q=self.fields(p)
        B,D,C,T,axis=self.U;J=len(axis);nr=B.shape[1]
        blocks=np.zeros((6,nr,J,J));rhs=np.zeros((nr,J));edge=rhs.copy()
        H,mean=augmented(P,Q);E=cost(H);peak=E.max()
        weights=.12+.88*(E/max(peak,1e-18))**power
        dx,du,dv=self.harm
        jq=.5*(tensor(P+du,Q+dv)-tensor(P-du,Q-dv))
        me=jq.mean(axis=1);me[:,1]=0;me[0,2]=0;me[:,0]*=(1-gamma);jq-=me[:,None,:]
        z2=0.;zf=0.;sq=0.
        for i in range(len(g.y)):
            active=np.flatnonzero((B[i]!=0)|(D[i]!=0))
            R,S=linear_rows(np.asarray(P[i],float),np.asarray(Q[i],float),C,T,axis)
            n=len(C)
            R[:n]-=(1-gamma)*R[:n].mean(axis=0)
            if i:S[2*n:]-=S[2*n:].mean(axis=0)
            a=D[i,active]/g.h[i];b=B[i,active]/g.r[i]
            f=np.asarray((H[i]*[1.,np.sqrt(2.),1.]).T.ravel(),float)
            z=np.asarray((jq[i]*[1.,np.sqrt(2.),1.]).T.ravel(),float)
            w=np.asarray(np.tile(weights[i],3),float)
            z2+=z@(w*z);zf-=z@(w*f);sq+=f@(w*f)
            if not len(active):continue
            rw=R.T*w;sw=S.T*w
            H11=rw@R;H12=rw@S;H22=sw@S
            rhs[active]-=np.outer(a,rw@f)+np.outer(b,sw@f)
            edge[active]+=np.outer(a,rw@z)+np.outer(b,sw@z)
            il,jl=np.tril_indices(len(active));d=active[il]-active[jl];j=active[jl]
            def add(x,y,G):blocks[d,j]+=(x[il]*y[jl])[:,None,None]*G
            add(a,a,H11);add(a,b,H12);add(b,a,H12.T);add(b,b,H22)

        rhs[0,self.fix]=0;edge[0,self.fix]=0
        # first radial direction is horizontal only
        blocks[:,0,:,self.fix]=0.
        blocks[0,0,self.fix,:]=0.
        band=np.zeros((6*J,nr*J),order="F")
        for d in range(6):
            low,high=np.indices((J,J));keep=d*J+low-high>=0
            low=low[keep];high=high[keep]
            for j in range(nr-d):
                band[d*J+low-high,j*J+high]=blocks[d,j,low,high]

        return band,edge.ravel(),z2,np.r_[rhs.ravel(),zf],sq,weights

    def direction(self,A,p,target,damp):
        band,en,z2,rhs,sq,w=A
        h=self.chord;reg=band.copy(order="F")
        diagonal=reg[0].copy()
        reg[0]+=damp*np.maximum(diagonal,1.e-11*diagonal.max())
        z2+=max(z2,1.e-12)*damp
        R=np.asfortranarray(np.column_stack([rhs[:-1],en,h[:-1]]))
        V=solveh_banded(reg,R,lower=True,overwrite_ab=True,overwrite_b=True,check_finite=True)
        schur=z2-en@V[:,1]
        if schur<=0:raise np.linalg.LinAlgError('Schur complement')
        u=np.r_[V[:,0],0.];v=np.r_[V[:,2],0.]
        e=np.r_[-V[:,1],1.]
        u+=e*((rhs[-1]-en@V[:,0])/schur)
        v+=e*((h[-1]-en@V[:,2])/schur)
        delta=target-self.am0-h@p
        return u+v*((delta-h@u)/(h@v))


    def gate(self,p,A):
        rng=np.random.default_rng(38922)
        v=rng.normal(size=len(p));v[-1]*=10.
        band,en,z2,rhs,sq,w=A
        z=v[:-1];x,s,t=self.fields(p);_,u,b=self.shift(v)
        j=(augmented(s+u,t+b)[0]-augmented(s-u,t-b)[0])*.5
        h=augmented(s,t)[0];m=np.array([1.,2.,1.])*w[:,:,None]
        linear=-np.sum(m*j*h);quad=np.sum(m*j*j)
        test=(band[0]@np.square(z)+z2*v[-1]**2+2*v[-1]*(en@z))
        for i in range(1,len(band)):test+=2*band[i,:-i]@(z[:-i]*z[i:])
        a=abs(linear-rhs@v)/max(abs(linear),1e-6)
        d=abs(test-quad)/quad
        emit('FREE_CHORD_VARIATION',dict(relative_linear=a,relative_quadratic=d))
        if a>3e-5 or d>1e-8:raise ArithmeticError('physical directional test')

def grade(d):return d['rms']+.18*d['peak']+gamma*max(abs(x-1) for x in d['profile'][:2])
def curved(st,p):
    g=st.g;X,P,Q=st.fields(p)
    class A:pass
    a=A();a.y=g.y;a.t=g.t;a.dy=P*g.h[:,None,None];a.dt=Q*g.r[:,None,None]
    a.P=P;a.Q=Q;a.X=X
    return shape_sample(a)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    global gamma
    gamma=cfg['gamma'];began=time.monotonic();file=Path(cfg["repair_state"]);ancestor=sha(file)
    if ancestor!=cfg["repair_state_sha256"] or np.finfo(LD).nmant<112:raise ArithmeticError("actual 113-bit parent")
    data=np.load(file,allow_pickle=False);K,N=int(data["K"]),int(data["N"])
    if (K,N)!=(48,260):raise ArithmeticError("unexpected actual basis")
    kn=data["radial_knots_decimal"].astype(LD);strings=data["background_integral_parameters_decimal"]
    y,_=prior.quadrature(kn,4)
    P=base.PClass(ext.Profile(),K,N,data["controls"],str(data["amplitude"]),strings.astype(LD),kn,y)
    P.background_decimal=strings
    z=data["local_state_decimal"].astype(LD)
    if abs(P.pole_amplitude(z)-P.amplitude)>LD("1e-28"):raise ArithmeticError("parent amplitude")
    modes=4*K+20
    cap=ext.HalfTurn(P.controlled,np.asarray(z,float),K,N,modes=modes,samples=4*modes+64,
                    position=prior.HybridPosition(P,z))
    # The previous 1369 by 1424 grid is the guard, not the entire acceptance diagnostic.
    def yy(n,o):return (1-np.cos(np.pi*(np.arange(n)+o)/n))/2

    fn=Path(cfg['prior_state']);assert sha(fn)==cfg['prior_sha256']
    f=np.load(fn,allow_pickle=False);assert str(f['source_sha256'])==ancestor
    levels=f['levels'].tolist();assert levels==[[64,8],[128,16],[256,32],[512,48]]
    fields=[(n,k,f['coefficients_%02d'%i].copy()) for i,(n,k) in enumerate(levels)]
    A=Grid(cap,yy(cfg["rows"],.45),cfg["columns"],8,'arclength_work');initial=A.audit(fields)
    ix=np.argmax(abs(A.X[:,0,2]-A.X[:,len(A.t)//4,2]));at=A.y[ix]
    if not .02<at<.995:raise ArithmeticError(('unexpected mark',at))
    g=Grid(cap,np.sort(np.r_[yy(509,.773),at]),576,9,'free_chord_guard')
    origin=g.audit(fields)
    if origin['peak']>6.e-8:raise ArithmeticError(('actual four layer restoration',origin))
    n,k=cfg["basis"];stage=Stage(A,n,k,at);guard=Stage(g,n,k,at)
    assert sha(Path(cfg['trial']))==cfg['trial_sha256']
    last=np.load(cfg['trial'],allow_pickle=False)
    assert last['n']==n and last['k']==k and abs(last['at']-at)<1.e-13
    p=last['field00'].copy();diag=stage.report(p)
    assert abs(diag['chord']-.04058263568382146)<1.e-13
    emit("FOUR_LAYERS",dict(initial=initial,at=at,work=diag,independent=guard.report(p),curvature=curved(guard,p)))
    sgn=np.sign(stage.am0);seq=[];bank={}
    for j,delta in enumerate(cfg['gains']):
        target=stage.am0+sgn*delta
        mat=stage.build(p,1.)
        if j==0:stage.gate(p,mat)
        proposals=[(grade(diag),p.copy(),None)] if j==0 else []

        for mu in cfg['damp']:
            try:vec=stage.direction(mat,p,target,mu)
            except np.linalg.LinAlgError:continue
            try:d=stage.report(p+vec)
            except ArithmeticError:continue
            except AssertionError:continue
            if np.isfinite(grade(d)) and d['radius']<2.25:proposals.append((grade(d),p+vec,mu))
        if not proposals:break
        _,cand,first_mu=min(proposals,key=lambda item:item[0])
        before=stage.report(cand);now=before;count=0
        for it in range(cfg["steps"]):
            mat=stage.build(cand,1.+(it%3)*.6)
            found=False;champ=grade(now)
            for mu in cfg['damp']:
                try:vec=stage.direction(mat,cand,target,mu)
                except np.linalg.LinAlgError:continue
                for den in (1,2,4,8,16,32):
                    trial=cand+vec/den
                    try:d=stage.report(trial)
                    except AssertionError:continue
                    if grade(d)<champ and d['radius']<2.25:
                        key=trial;value=d;champ=grade(d);found=True;break
                if found and champ<.85*grade(now):break
            if not found:break
            cand=key;now=value;count+=1
        u=guard.report(cand);shape=curved(guard,cand)

        if abs(u["chord"]-target)>3.e-8:raise ArithmeticError(("material mark",u,target))
        rec=dict(mark=at,step=j,first=first_mu,steps=count,target=target,predicted=before,work=now,guard=u,shape=shape,eight=eight(guard,cand),
                 scale=float(cand[-1]),elapsed=time.monotonic()-began)
        emit("CHORD_GROWTH",rec)
        bank[f'field{j:02d}']=cand.copy();seq.append(rec)
        np.savez_compressed(out/'reflected-physical-positions.npz',n=n,k=k,at=at,**bank)
        (out/'physical-diagnostic.json').write_text(json.dumps(dict(cfg=cfg,seq=seq),default=wire))
        if u['peak']>.012 or shape['sample']>8.0:break
        p=cand
    if not seq:raise ArithmeticError("no regular trial")
    Y=Grid(cap,np.sort(np.r_[yy(877,.1723),at]),960,10,'unseen')
    Y.audit(fields)
    audit=Stage(Y,n,k,at);data=[]
    for j,v in enumerate(bank.values()):
        row=dict(step=j,eight=eight(audit,v),unseen=audit.report(v),shape=curved(audit,v))
        emit("CHORD_CHECK",row);data.append(row)
    (out/'new-independent.json').write_text(json.dumps(data,default=wire))
    print("POSITIONS",sha(out/'reflected-physical-positions.npz'),flush=True)
if __name__=='__main__':main()
