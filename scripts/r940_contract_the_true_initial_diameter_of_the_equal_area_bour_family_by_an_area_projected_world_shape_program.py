"""Change the true initial shape while maintaining the full area and the hard open strip."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import brentq
from scipy.sparse import csc_matrix,eye,vstack
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
from scipy.spatial import cKDTree
import osqp
import physical_area as pa
import scalar_graph as g
from sections import local,log_metric,signed_witness

T=2*np.pi
RHO=.267
GOAL=2.66965
P=[1.0452110403813963,.31807054136181295,-.006982015727655463,.029349320350420195,1.1252274715993116,-.25510090476425257,-.04170874138316143,-.27134088042310617,.06067661340946321,.2683941618330342,.05938261620589232,.0066256605022413035,-.013172503795656527,-.008053318069059179,-.0050268644807046,-.6616636459683186,.42381543078421907]
def basis(u,q):
    u,q=np.broadcast_arrays(u,q);d=np.angle(np.exp(1j*q))
    t=np.clip((abs(d)-.075)/.72,0,1)
    e=t**4*(35+t*(-84+t*(70-20*t)))
    de=np.sign(d)*140*t**3*(1-t)**3/.72
    dde=420*t**2*(1-t)**2*(1-2*t)/.72**2
    def bump(x,c):
        co=np.cos((x-c)/2);si=np.sin((x-c)/2)
        return co**8,-4*co**7*si,14*co**6*si**2-2*co**8
    terms=[]
    for i in range(8):
        a,b,c=bump(u,i*T/8)
        for j in range(1,6):
            v,y,z=bump(q,j*T/6)
            f=e*v;fu=de*v+e*y;fuu=dde*v+2*de*y+e*z
            terms.append(np.stack([a*f,b*f,a*fu,c*f,b*fu,a*fuu],-1))
    return np.stack(terms,-1)
def field(F,B,x):return F+np.einsum('...ij,jk->...ik',B,x,optimize=True)
def blockmax(a,k=14):
    ans=[]
    for ii in np.array_split(np.arange(a.shape[0]),k):
        for jj in np.array_split(np.arange(a.shape[1]),k):
            sub=a[np.ix_(ii,jj)];i,j=np.unravel_index(np.argmax(sub),sub.shape)
            ans.append(np.ravel_multi_index((ii[i],jj[j]),a.shape))
    return np.asarray(ans,int)
def focal(W,L,Q,sder):
    Tn=W[...,1:3,:];N=np.cross(Tn[...,0,:],Tn[...,1,:]);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    G=Tn@Tn.swapaxes(-1,-2);II=np.einsum('...ic,...c->...i',W[...,3:,:],N)[...,[0,1,1,2]].reshape(G.shape)
    e,V=np.linalg.eigh(G);H=(V/np.sqrt(e)[...,None,:])@V.swapaxes(-1,-2)
    kval,V=np.linalg.eigh(H@II@H);dir=H@V
    def get(a,ix):return a.reshape((kval.shape[0]*kval.shape[1],)+a.shape[2:])[ix]
    rr=[];ss=[]
    for j in (0,1):
        z=RHO*abs(kval[...,j]);ix=blockmax(z,16);ix=ix[z.ravel()[ix]>.70]
        kk=get(kval,ix)[:,j];t=get(dir,ix)[:,:,j];nn=get(N,ix);Wj=get(W,ix);Tj=get(Tn,ix)
        d2=np.stack((t[:,0]**2,2*t[:,0]*t[:,1],t[:,1]**2),1)
        Z=np.einsum('si,sic->sc',d2,Wj[:,3:,:]);fac=np.linalg.solve(get(G,ix),np.einsum('sic,sc->si',Tj,Z)[...,None])[...,0]
        tangent=np.einsum('si,sic->sc',t,Tj)
        p2=d2[...,None]*nn[:,None,:]
        p1=-fac[...,None]*nn[:,None,:]-2*kk[:,None,None]*t[...,None]*tangent[:,None,:]
        load=RHO*np.sign(kk)[:,None,None]*np.concatenate([np.zeros_like(p2[:,:1]),p1,p2],axis=1)
        direct=np.einsum('sid,sib->sbd',load,get(L,ix)).reshape(len(ix),-1)
        extra=np.einsum('sid,sid->s',load,get(Q,ix))
        rr.append(direct+extra[:,None]*sder[None,:]);ss.append(z.ravel()[ix])
    return np.vstack(rr),np.concatenate(ss),float(RHO*np.max(abs(kval)))
def diameter(W,L,Q,sder,need=True):
    X=W[...,0,:].reshape(-1,3);hi=ConvexHull(X).vertices;V=X[hi];best=-1.;pairs=[]
    for start in range(0,len(V),160):
        dis=cdist(V[start:start+160],V);js=dis.argmax(1);ks=np.arange(len(js));ds=dis[ks,js];best=max(best,float(ds.max()))
        if need:pairs.extend(zip(hi[start:start+len(js)],hi[js],ds))
    if not need:return best
    pairs=[(i,j,d) for i,j,d in pairs if d>best-.035]
    if len(pairs)>600:
        ids=np.unique(np.r_[np.argsort([-x[2] for x in pairs])[:180],np.linspace(0,len(pairs)-1,460,dtype=int)])
        pairs=[pairs[i] for i in ids]
    ii,jj,z=map(np.asarray,zip(*pairs));n=(X[ii]-X[jj])/z[:,None]
    bl=L[...,0,:].reshape(len(X),-1);rad=Q[...,0,:].reshape(-1,3)
    M=((bl[ii]-bl[jj])[:,:,None]*n[:,None,:]).reshape(len(z),-1)
    return best,M+np.einsum('sc,sc->s',rad[ii]-rad[jj],n)[:,None]*sder,z
def balls(W):
    Tn=W[...,1:3,:];N=np.cross(Tn[...,0,:],Tn[...,1,:]);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    X=W[...,0,:].reshape(-1,3);N=N.reshape(-1,3);A=X+RHO*N;C=X-RHO*N;tr=cKDTree(X)
    return [float(tr.query(A,workers=2)[0].min()-RHO),float(tr.query(C,workers=2)[0].min()-RHO),float(cKDTree(A).query(C,workers=2)[0].min()-2*RHO)]
class Station:
    def __init__(self,z,v,radius,target,nu,order,bins,nh,nq,shift=0):
        self.m=pa.build(z,v,radius,4096);self.target=target
        q,w=pa.profile_angles(order,bins);U=np.arange(nu)*T/nu
        _,self.W,ls,self.weight=pa.sleeve(self.m,nu,q,w);self.Q=ls[0];self.L=basis(U[:,None],q[None,:])
        us=(np.arange(nh)+shift)*T/nh
        qs=np.unique(np.r_[(np.arange(nq)+shift)*T/nq-np.pi,0.,np.geomspace(1e-5,.82,25),-np.geomspace(1e-5,.82,25),np.linspace(.00008,.00016,9),-np.linspace(.00008,.00016,9)])
        self.F,ls=pa.load_field(self.m,us[:,None],qs[None,:]);self.B=ls[0];self.H=basis(us[:,None],qs[None,:])
    def solve(self,x,grad=False):
        W=field(self.W,self.L,x);a=pa.Area(W,self.Q,self.weight);s=a.solve(self.target)
        if s is None:raise RuntimeError('physical area no longer bracketed')
        if not grad:return s
        Z=W+s*self.Q;Tn=Z[...,1:3,:];G=Tn@Tn.swapaxes(-1,-2)
        cov=np.linalg.solve(G,Tn)*np.sqrt(np.linalg.det(G))[...,None,None]
        aa=np.einsum('ij,ijvc,ijvb->bc',np.broadcast_to(self.weight,cov.shape[:2]),cov,self.L[...,1:3,:],optimize=True)
        return s,-aa.ravel()/a.evaluate(s,True)[1]
    def assess(self,x,with_rows=False):
        if with_rows:s,ds=self.solve(x,True)
        else:s=self.solve(x)
        W=field(self.F,self.H,x)+s*self.B
        if not with_rows:return W,s
        f,f0,k=focal(W,self.H,self.B,ds);d,D,D0=diameter(W,self.H,self.B,ds)
        return W,s,k,d,f,f0,D,D0

def qp(M,h,D,d,step,n):
    # Last unknown is the absolute diameter; each competing pair contributes one inequality.
    A=csc_matrix(np.vstack((np.c_[M,np.zeros(len(M))],np.c_[D,-np.ones(len(D))])))
    upp=np.r_[.999965-h,-d]
    mat=vstack([A,eye(n+1)],format='csc')
    lo=np.r_[np.full(len(upp),-np.inf),np.full(n,-step),0.]
    hi=np.r_[upp,np.full(n,step),5.]
    diag=np.r_[np.full(n,1.5),.00001]
    from scipy.sparse import diags
    opt=osqp.OSQP();opt.setup(P=diags(diag,format='csc'),q=np.r_[np.zeros(n),1.],A=mat,l=lo,u=hi,verbose=False,eps_abs=2e-7,eps_rel=2e-7,max_iter=30000,polishing=True)
    sol=opt.solve();return (None if sol.x is None or not sol.info.status.lower().startswith('solved') else sol.x[:-1]),sol.info.status
def smooth(v):
    h=np.clip((v-.18795673299539378)/(.30521427782927824-.18795673299539378),0,1)
    return h**3*(10+h*(-15+6*h))
def main():
    inp=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    data=json.loads((inp/'true-full-area-radius-continuation.json').read_text());rows=data['held']
    z=dict(par=P,side=1);target=rows[0]['actual_area'];v0=rows[0]['pitch'];radius=rows[0]['radius']
    work=Station(z,v0,radius,target,73,5,24,119,141)
    x=np.zeros((40,3));history=[];record=dict(fixed_ball_radius=RHO,target=target,history=history,initial=np.asarray(rows[0]['diameter']).item())
    def save(): (out/'area_preserving_reduction_of_initial_diameter.json').write_text(json.dumps(record,indent=1))
    for turn in range(13):
        W,s,pk,d,M,h,D,ds=work.assess(x,True);best=None;trials=[]
        for scale in (.007,.003,.001):
            step,status=qp(M,h,D,ds,scale,x.size)
            if step is None:trials.append(dict(status=status));continue
            for fac in (1,.5,.25,.125,.0625):
                trial=x+fac*step.reshape(x.shape);A,ss=work.assess(trial)
                peak=RHO*float(local(A)[2].max())
                if peak>1.-5e-7:trials.append(dict(factor=fac,k=peak));continue
                dd=diameter(A,None,None,None,False)
                if dd>d-2e-7:continue
                b=balls(A)
                trials.append(dict(factor=fac,k=peak,D=dd,balls=b))
                if min(b)>=-2e-10 and (best is None or dd<best[0]):best=(dd,trial,ss,peak,b)
            if best is not None:break
        history.append(dict(turn=turn,D=d,k=pk,proposed=trials,accepted=None if best is None else [best[0],best[2],best[3],best[4]]));save()
        print('true area-projected initial diameter step',turn,d,pk,None if best is None else best[0],flush=True)
        if best is None:break
        x=best[1];record['xyz_coefficients']=x.tolist();save()
        if best[0]<GOAL-.00025:break
    from scipy.interpolate import PchipInterpolator
    phases=[a['pitch'] for a in rows]
    rs=PchipInterpolator(phases[::-1],[a['radius'] for a in rows][::-1])
    phases=sorted(set(phases+[(phases[0]+phases[1])/2,(phases[1]+phases[2])/2]),reverse=True)
    held=[];marks=[];grams=[]
    for i,v in enumerate(phases):
        st=Station(z,v,float(rs(v)),target,137,6,35,197,221,.5)
        cx=x*smooth(v);W,s=st.assess(cx);kk=RHO*float(local(W)[2].max());D0=diameter(W,None,None,None,False)
        b=balls(W);u=np.arange(65)*T/65;q=np.unique(np.r_[np.arange(73)*T/73-np.pi,0.,1e-6,-1e-6]);uu,qq=np.meshgrid(u,q,indexing='ij')
        U,V=g.material_map(st.m,g.J(uu,1,0),g.J(qq,0,1));F,L=pa.load_field(st.m,U.a[0],V.a[0]);F=field(F,basis(U.a[0],V.a[0]),cx)+s*L[0]
        t1=F[...,1,:]*U.a[1][...,None]+F[...,2,:]*V.a[1][...,None]
        t2=F[...,1,:]*U.a[2][...,None]+F[...,2,:]*V.a[2][...,None]
        grams.append(np.stack([(t1*t1).sum(-1),(t1*t2).sum(-1),(t2*t2).sum(-1)],-1))
        if i in (0,len(phases)-1):marks.append(F[...,0,:].reshape(-1,3)[::5])
        near=abs(qq)<1.1e-6;exact=g.asarray(g.hard(st.m,g.J(uu,1,0),g.W.scale*g.J(qq,0,1)),uu.shape)
        hard=max(float(abs(F[...,0,:][near]-exact[...,0,:][near]).max()),float(abs(t1[near]-exact[...,1,:][near]).max()),float(abs(t2[near]-exact[...,2,:][near]).max()))
        qh,wh=pa.profile_angles(8,45);uis,Fa,Ls,aw=pa.sleeve(st.m,163,qh,wh);Fa=field(Fa,basis(uis[:,None],qh[None,:]),cx)
        anew=pa.Area(Fa,Ls[0],aw).evaluate(s)
        held.append(dict(pitch=v,return_radius=float(rs(v)),area_scalar=s,area=anew,area_error=anew-target,D=D0,kappa_radius=kk,balls=b,hard=hard))
        record['held']=held;save()
        print('independent physical area and diameter',i,v,anew-target,D0,kk,b,flush=True)
    pro=[signed_witness(*marks,j) for j in (1,-1)]
    record.update(real_log_range=max(float(log_metric(a,b).max()) for i,a in enumerate(grams) for b in grams[:i]),physical_marked_lower=min(a['lower'] for a in pro)/held[0]['D'],procrustes=pro,unmarked_diameter_lower=abs(held[-1]['D']-held[0]['D'])/2)
    print('actual post-projection family',held[0]['D'],max(s['kappa_radius'] for s in held),min(min(s['balls']) for s in held),record['real_log_range'],record['physical_marked_lower'],flush=True);save()
if __name__=='__main__':main()
