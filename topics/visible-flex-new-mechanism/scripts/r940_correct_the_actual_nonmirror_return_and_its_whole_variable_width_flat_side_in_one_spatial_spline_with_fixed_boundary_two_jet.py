"""A single actual spatial map on the complete return and variable-width flat side.

The moving hard rim supplies all six boundary jets. The two higher tangential
derivatives in the lift are computed on the resolved native boundary grid.
All free spatial functions and their first two radial derivatives vanish at
the hard rim. Every trial uses the actual Gram and both principal curvatures.
"""
import json,sys
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline,CubicSpline
from scipy.sparse.linalg import spsolve
import belt,curved,tilted
from rounding import per

def angular_jets(name,eta,n):
    z=np.load(name)
    raw=z['jets'][-1][:,[0,2,1,5,4,3],:]
    raw=curved.shift(raw,eta);nn=len(raw);idx=np.arange(n)*nn//n
    if nn%n:raise ValueError((name,nn,n))
    def deriv(a,k):
        omega=(2j*np.pi*np.fft.fftfreq(nn,d=belt.PERIOD/nn))**k;omega[nn//2]=0
        return np.fft.ifft(np.fft.fft(a,axis=0)*omega[:,None],axis=0).real[idx]
    return [[raw[idx,0],raw[idx,1],raw[idx,3]],[raw[idx,2],raw[idx,4],deriv(raw[:,2],2)],
            [raw[idx,5],deriv(raw[:,5],1),deriv(raw[:,5],2)]]

def radial_lifts(t):
    width=.33;g=np.exp(-(t/width)**2);gp=-2*t*g/width**2;gpp=g*(-2/width**2+4*t*t/width**4)
    return [(np.ones_like(t),0*t,0*t),(t*g,g+t*gp,2*gp+t*gpp),
            (.5*t*t*g,t*g+.5*t*t*gp,g+2*t*gp+.5*t*t*gpp)]

def bs_angular(s,m,k):
    p=5;T=np.arange(-p,m+p+1)*belt.PERIOD/m;eye=np.eye(m)[np.arange(m+p)%m]
    return sp.csr_matrix(BSpline(T,eye,p)(s,nu=k))
def stack_blocks(mats,weights,ids=None):
    if ids is None:ids=np.arange(mats[0].shape[0])
    return sp.hstack([sum(sp.diags(w[ids,j])@a[ids] for a,w in zip(mats,weights)) for j in range(3)],format='csr')

class Patch:
    def __init__(self,n,m,dense,index,phase,ywarm,warm):
        A=curved.Return('retained/d180-phase0-whole-upper.npz',n,32)
        z=np.load('retained/d180-phase0-negative-belt.npz');s=A.s
        ids=np.arange(n);self.n=n;self.phase=phase
        hard=angular_jets('retained/d180-phase'+str(index)+'-negative-belt.npz',.32*phase/.95,n)
        old=angular_jets('retained/d180-phase0-negative-belt.npz',0.,n)
        rim=(np.asarray(hard)-np.asarray(old))
        bounds=np.array([.30,.34,.94,.98,1.22,1.34]);count=np.array([3,15,3,8,7])*dense
        yy=np.unique(np.concatenate([np.linspace(a,b,c+1) for (a,b),c in zip(zip(bounds,bounds[1:]),count)]))
        ref=[];v=[];target=[];hs=[]
        warmn=warm.shape[1]
        if n<=warmn:
            wgrid=warm[:,np.arange(n)*warmn//n]
        else:
            from scipy.signal import resample
            wgrid=resample(warm,n,axis=1)
        warmf=CubicSpline(ywarm,wgrid[:,:,0],axis=0)
        for y in yy:
            x,p,q,normal,_,_,_,_,pp,pq,qq,_=A.at(float(y))
            ref.append(np.stack((x,p,q,pp,pq,qq),axis=1));v.append(np.full(n,y))
            target.append(warmf(y));hs.append(0.)
        upper=ref[-1].copy();W=tilted.Cap(0,n).width().z[0]
        for a in np.linspace(0,1,13*dense+1)[1:]:
            r=upper.copy();vv=a*W;r[:,0]+=vv[:,None]*r[:,2]
            target.append(wgrid[-1,:,0]+vv[:,None]*wgrid[-1,:,2])
            ref.append(r);v.append(1.34+vv);hs.append(a)
        self.ref=np.concatenate(ref);v=np.concatenate(v);self.y=v;nn=len(v)
        self.target=np.concatenate(target);self.rows=len(ref);self.s=s
        iu=np.tile(ids,self.rows);t=v-.30
        base=self.ref.copy()
        # Orders are spatial value,s,v,ss,sv,vv, throughout.
        pairs=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        for k,coef in enumerate(radial_lifts(t)):
            for j,(a,b) in enumerate(pairs):
                base[:,j]+=coef[b][:,None]*rim[k,a,iu]
        self.base=base;self.held_top=np.where(np.array(hs)==1.)[0][0]*n+np.array([0,n//2])
        a=np.array([.30,.32,.34,.44,.58,.73,.85,.94,.98,1.06,1.15,1.22,1.28,1.34,1.54,1.82,2.20,2.64,3.12,3.45,3.72])
        T=np.sort(np.r_[[a[0]]*5,a,[a[-1]]*5,.34,.98,1.34]);nr=len(T)-6;self.nr=nr-3
        B=BSpline(T,np.eye(nr),5)
        bt=[B(v,nu=i)[:,3:] for i in range(3)]
        bs=[bs_angular(s,m,i)[iu] for i in range(3)]
        self.ops=[sp.hstack([sp.diags(bt[b][:,j])@bs[a] for j in range(nr-3)],format='csr') for a,b in pairs]
        P,Q=self.ref[:,1],self.ref[:,2];speed=np.linalg.norm(P,axis=1)
        self.ap=1/speed;self.b=per(P,Q)/speed**2
        self.aq=1/np.linalg.norm(Q-self.b[:,None]*P,axis=1)
        self.patches=nn
    def geometry(self,coef):
        F=self.base+np.stack([m@coef for m in self.ops],axis=1)
        X,P,Q,PP,PQ,QQ=F.transpose(1,0,2)
        n0=np.cross(P,Q);area=np.linalg.norm(n0,axis=1);N=n0/np.maximum(area[:,None],1e-20)
        e=self.ap[:,None]*P;f=self.aq[:,None]*(Q-self.b[:,None]*P)
        eq=np.array([per(e,e)-1,2**.5*per(e,f),per(f,f)-1])
        tr=(eq[0]+eq[2])/2
        err=abs(tr)+np.hypot((eq[0]-eq[2])/2,eq[1]/2**.5)
        uv=np.stack([P,Q],axis=1);G=uv@uv.transpose(0,2,1)
        chol=np.linalg.inv(np.linalg.cholesky(G))
        II=np.stack([per(N,PP),per(N,PQ),per(N,PQ),per(N,QQ)],axis=1).reshape(-1,2,2)
        eig,raw=np.linalg.eigh(chol@II@chol.transpose(0,2,1))
        dirs=chol.transpose(0,2,1)@raw
        chord=float(np.linalg.norm(np.diff(X[self.held_top],axis=0)))
        return F,N,eq,err,eig,dirs,G,e,f,area,chord
    def stats(self,z):
        F,N,eq,err,eig,dirs,G,e,f,area,chord=z
        κ=float(np.max(abs(eig)));cp=np.maximum(abs(eig)-1.045,0)
        gram=float(max(err));rms=float(np.sqrt(np.mean(eq*eq)))
        return dict(gram=gram,rms=rms,peak=κ,min_area=float(min(area)),
          top_pair=chord,merit=rms+.08*gram+.12*float(np.sqrt(np.mean(cp*cp)))+.002*max(κ-1.05,0)+.1*max(chord-3.827,0))
    def linear(self,z):
        F,N,eq,err,eig,dirs,G,e,f,area,chord=z
        X,P,Q,PP,PQ,QQ=F.transpose(1,0,2)
        O,S,V,SS,SV,VV=self.ops
        wa=(1+3*np.sqrt(err/max(max(err),1.e-12)))
        op=[];rr=[];zero=0*e
        for idx,(ps,vs) in enumerate(((2*self.ap[:,None]*e,zero),
              (2**.5*(self.ap[:,None]*f-(self.aq*self.b)[:,None]*e),2**.5*self.aq[:,None]*e),
              (-2*(self.aq*self.b)[:,None]*f,2*self.aq[:,None]*f))):
            op.append(sp.diags(wa)@stack_blocks([S,V],[ps,vs]));rr.extend(wa*eq[idx])
        for mode in range(2):
            mask=np.flatnonzero(abs(eig[:,mode])>1.043)
            if not len(mask):continue
            a,b=dirs[:,:,mode].T;k=eig[:,mode];sign=np.sign(k)
            d=a[:,None]*P+b[:,None]*Q
            h=a[:,None]**2*PP+(2*a*b)[:,None]*PQ+b[:,None]**2*QQ
            h1,h2=np.linalg.solve(G,np.stack([per(h,P),per(h,Q)],axis=1)[:,:,None]).squeeze(-1).T
            scale=.32*sign
            vec=[-h1[:,None]*N-2*(k*a)[:,None]*d,-h2[:,None]*N-2*(k*b)[:,None]*d,
                 (a*a)[:,None]*N,(2*a*b)[:,None]*N,(b*b)[:,None]*N]
            op.append(stack_blocks([S,V,SS,SV,VV],[p*scale[:,None] for p in vec],mask))
            rr.extend(.32*(abs(k[mask])-1.043))
        if chord>3.805:
            i,j=self.held_top;e=(X[j]-X[i])/chord
            op.append(sp.hstack([5*e[k]*(O[j]-O[i]) for k in range(3)],format='csr'))
            rr.append(5*(chord-3.805))
        return sp.vstack(op,format='csr'),np.asarray(rr)

def run(index,phase,n,m):
    n=int(n);m=int(m);phase=float(phase);index=int(index)
    warm=np.load('warm/independent-twelve-substep-physical-shape.npz')
    p=Patch(n,m,1,index,phase,warm['y'],warm['actual_six'])
    h=Patch(n*2,m,2,index,phase,warm['y'],warm['actual_six'])
    out=Path('out');out.mkdir(exist_ok=True);O,S,V,SS,SV,VV=p.ops
    reg=.0008*(SS.T@SS+2*SV.T@SV+VV.T@VV)+1.e-6*sp.eye(O.shape[1])
    seed=spsolve((O.T@O+reg).tocsc(),O.T@(p.target-p.base[:,0]))
    empty=np.zeros_like(seed)
    trials=[('hard lift',empty),('full BVP projection',seed)]
    baseline=[dict(name=name,working=p.stats(p.geometry(c)),held=h.stats(h.geometry(c))) for name,c in trials]
    coef=trials[np.argmin([c['working']['merit'] for c in baseline])][1];rows=[]
    print('REAL_SPATIAL_SEEDS',json.dumps(baseline),flush=True)
    for it in range(9):
        z=p.geometry(coef);old=p.stats(z)
        M,res=p.linear(z)
        penalty=reg*(.006 if it<4 else .002)
        dr=spsolve((M.T@M+sp.block_diag([penalty]*3)+1e-8*sp.eye(M.shape[1])).tocsc(),-(M.T@res))
        dr=dr.reshape(3,-1).T
        good=False;last=None
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
            cc=coef+alpha*dr
            try:ww=p.stats(p.geometry(cc));hh=h.stats(h.geometry(cc))
            except np.linalg.LinAlgError:continue
            last=dict(alpha=alpha,working=ww,held=hh)
            if ww['merit']<old['merit'] and hh['peak']<max(1.054,h.stats(h.geometry(coef))['peak']+.025):
                coef=cc;good=True;break
        rows.append(dict(iteration=it,accepted=good,trial=last))
        if good:np.savez_compressed(out/f'accepted-{it}.npz',coefficients=coef)
        if not good:break
    report=dict(phase=phase,n=n,m=m,baseline=baseline,steps=rows,
                working=p.stats(p.geometry(coef)),held=h.stats(h.geometry(coef)))
    for name,patch in (('work',p),('held',h)):
        f,N,eq,err,kk,_,_,_,_,area,ch=patch.geometry(coef)
        np.savez_compressed(out/(name+'-complete-return-and-variable-width-side.npz'),
           s=patch.s,y=patch.y.reshape(patch.rows,patch.n),six=f.reshape(patch.rows,patch.n,6,3),
           N=N.reshape(patch.rows,patch.n,3),Gram_error=eq.reshape(3,patch.rows,patch.n),
           principal=kk.reshape(patch.rows,patch.n,2),area=area.reshape(patch.rows,patch.n),
           coefficients=coef)
    (out/'spatial-projection.json').write_text(json.dumps(report,indent=2))
    print('ACTUAL_PROJECTED_VARIABLE_SIDE',json.dumps(report),flush=True)
if __name__=='__main__':run(*sys.argv[1:])
