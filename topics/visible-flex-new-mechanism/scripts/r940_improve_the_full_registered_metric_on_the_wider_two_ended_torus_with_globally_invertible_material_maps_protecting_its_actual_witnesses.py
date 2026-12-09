"""Re-register all three components of one fixed torus target using compact, degree-one material maps which preserve the actual endpoint witnesses."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from geometry import Basis
from wide_physical_endpoints import World,mix,time_pair
from coordinate_accepted_torus import fullchart
from verify_genuine_eight_steps import rat
from canonical_joint_normal import at_coeff,report
from actual_common_full_tensor import mat


def verified_marks(w):
    from flint import arb,ctx
    ctx.prec=168;raw=w.f.raw_marks
    ans=fullchart(np.array(raw),w.f.layers)[0];shift=0.
    for j,p in enumerate(raw):
        z=[rat(x) for x in p]
        for K,c in w.f.layers:
            a=[rat(c[0,i]) for i in range(2)]
            for n,(x,y) in enumerate(K):
                q=2*arb.pi()*(int(x)*z[0]+int(y)*z[1]);co,si=q.cos(),q.sin()
                for u in range(2):a[u]+=co*rat(c[n+1,u])+si*rat(c[n+len(K)+1,u])
            z=[x+y for x,y in zip(z,a)]
        if not sum(abs(z[k]-rat(ans[j,k])) for k in range(2))<arb(1)/10**8:
            raise ArithmeticError('actual marked initial coordinate outside its guard')
    fc=w.chart[0].reshape(-1,2)
    for row in fc:
        r=sum(abs(rat(x)) for x in row)
        shift=max(shift,float(r.upper()))
    return ans,np.nextafter(shift+1.e-7,np.inf)


def basis(z,centers,width):
    d=(z[:,None]-centers[None]+.5)%1.-.5
    q=np.maximum(0.,1.-np.sum(d*d,axis=2)/width[None]**2)
    grad=-8*q[:,:,None]**3*d/(width[None,:,None]**2)
    return q**4,grad.transpose(0,2,1)


def gfield(z,c,a,der):
    ks=a['frequencies'];S=a['S'];p=2*np.pi*z@ks.T
    co=np.cos(p);si=np.sin(p);v,w=np.split(a['logdensity'],2)
    f=a['f0']*np.exp(co@v+si@w);U=Basis(z,*a['shape'],int(der)).b
    e=mat((U[0]@c)+[1,0,1])
    H=f[:,None,None]*(S@e@S)
    if not der:return H,None
    du=2*np.pi*((-si*v+co*w)@ks)
    dH=np.stack([f[:,None,None]*(S@mat(U[i+1]@c)@S)+du[:,i,None,None]*H for i in range(2)],axis=1)
    return H,dH


class Chart:
    def __init__(self,p):
        w=World(p);self.world=w
        name='wider-convex-secant-torus-with-individually-protected-true-material-witnesses.npz'
        if not(p/name).exists():raise ArithmeticError('specific wider physical parent missing')
        old=np.load(p/name);self.P=old['coefficients'];self.a=w.target
        self.gparam=dict(frequencies=self.a['frequencies'],S=self.a['S'],logdensity=self.a['logdensity'],
                         f0=w.base.f.A/(.5*sum(w.base.f.Z)),shape=tuple(self.a['control_shape']))
        self.target_c=self.a['deviation'];self.t=w.t;self.tk=np.linspace(0,1,9)
        self.y=[];self.G=[];self.z=w.z
        old_chart=Basis(w.z,*w.base.ctr_shape,1)
        oldrows=np.load(p/'two-free-physical-endpoints-independent-full-metric-and-contact-feet.npz')['all_fields']
        worst=oldrows[np.argsort(oldrows[:,3])[-28:],10:12]
        n,m=7,9;grid=(np.indices((n,m)).reshape(2,-1).T+[.32,.46])/[n,m]
        extra=[]
        for z in worst:
            for d in ((-.042,0.),(.042,0.),(0.,-.042),(0.,.042)):
                x=(z+d)%1.
                if all(np.linalg.norm((x-y+.5)%1.-.5)>.029 for y in extra):extra.append(x)
        self.center=np.vstack((grid,np.array(extra).reshape(-1,2)))
        self.width=np.r_[np.full(len(grid),.137),np.full(len(extra),.093)]
        self.n=len(self.center);self.bank=[]
        marks,pad=verified_marks(w.base);self.pad=pad
        d=(self.center[:,None]-marks[None]+.5)%1.-.5
        self.end_allowed=np.sqrt(np.sum(d*d,axis=2)).min(axis=1)>self.width+pad+1e-6
        for it,(t,O,V) in enumerate(zip(self.t,w.W,w.V)):
            k,h=time_pair(float(t),w.tk);ycoef=(1-h)*self.P[k]+h*self.P[k+1]
            phy=mix(O,V,w.B,ycoef)
            j,h=time_pair(float(t),np.linspace(0,1,len(w.base.chart)+1))
            oldc=(1-h)*w.base.chart[j]+h*w.base.chart[(j+1)%len(w.base.chart)]
            tr=old_chart.jets(oldc);y=w.z+tr[:,0];J=np.eye(2)+tr[:,1:].transpose(0,2,1)
            T=np.linalg.solve(J.transpose(0,2,1),phy[:,1:3])
            self.G.append(T@T.transpose(0,2,1));self.y.append(y);self.bank.append(basis(y,self.center,self.width))
        w.V=None;w.W=None
        self.fd=None

    def one(self,k,c,rows):
        y,G=self.y[k],self.G[k];b,d=self.bank[k]
        Y=y+b@c;R=np.eye(2)+(d@c).transpose(0,2,1)
        H,_=gfield(Y,self.target_c,self.gparam,False)
        h=R.transpose(0,2,1)@H@R;Q=np.linalg.inv(np.linalg.cholesky(h))
        lam,U=np.linalg.eigh(Q@G@Q.transpose(0,2,1));old=float(np.max(abs(lam-1)))
        if not rows:return old
        sets=[];values=[]
        for branch,sign in ((0,-1.),(1,1.)):
            val=sign*(lam[:,branch]-1);ids=np.argsort(val)[-22:]
            _,dH=gfield(Y[ids],self.target_c,self.gparam,True)
            u=np.einsum('pji,pj->pi',Q[ids],U[ids,:,branch]);v=np.einsum('pij,pj->pi',R[ids],u)
            hvec=np.einsum('pij,pj->pi',H[ids],v);sp=np.einsum('pi,pkij,pj->pk',v,dH,v)
            dd=np.einsum('pan,pa->pn',d[ids],u)
            M=(-sign*lam[ids,branch])[:,None,None]*(2*dd[:,:,None]*hvec[:,None]+b[ids,:,None]*sp[:,None])
            sets.append(M.reshape(len(ids),-1));values.extend(val[ids])
        return old,np.vstack(sets),np.asarray(values)

    def evaluate(self,C,rows=False):
        A=[];rhs=[];ans=[]
        for it,t in enumerate(self.t):
            k,a=time_pair(float(t),self.tk);c=(1-a)*C[k]+a*C[k+1]
            if not rows:ans.append(self.one(it,c,False));continue
            e,m,val=self.one(it,c,True);ans.append(e)
            if it==0 and self.fd is None:
                # Direction at a smooth active scalar branch, with the actual target evaluated at the displaced site.
                idx=np.argmax(val);probe=np.cos(np.arange(2*self.n)*.67).reshape(self.n,2)*.00025
                sign=-1. if idx<len(val)//2 else 1.;branch=0 if sign<0 else 1
                yy,G=self.y[it],self.G[it];b,d=self.bank[it]
                def allvals(v):
                    R=np.eye(2)+(d@v).transpose(0,2,1);g,_=gfield(yy+b@v,self.target_c,self.gparam,False)
                    Q=np.linalg.inv(np.linalg.cholesky(R.transpose(0,2,1)@g@R))
                    return sign*(np.linalg.eigvalsh(Q@G@Q.transpose(0,2,1))[:,branch]-1)
                ids=np.argsort(allvals(c))[-22:];site=ids[idx%len(ids)];h=2e-5
                fd=(allvals(c+h*probe)[site]-allvals(c-h*probe)[site])/(2*h)
                self.fd=float(abs(fd-m[idx]@probe.ravel()))
                if self.fd>1e-7:raise ArithmeticError(('material pullback derivative',self.fd))
            r=csr_matrix(m);ns=2*self.n
            A.append(hstack((csr_matrix((len(m),k*ns)),(1-a)*r,a*r,csr_matrix((len(m),(len(self.tk)-k-2)*ns)),csr_matrix(-np.ones((len(m),1)))),format='csr'))
            rhs.extend(-val)
        return max(ans),A,rhs

    def global_lip(self,c):
        # Each compact scalar kernel has gradient norm at most 2/h. Small exact dyadic controls are checked again before acceptance.
        return np.max(np.sum(2*abs(c).sum(axis=-1)/self.width,axis=1))

    def solve(self,out):
        C=np.zeros((len(self.tk),self.n,2));start=None;ev=None;hist=[];trust=.002
        for it in range(8):
            old,A,b=self.evaluate(C,True)
            if start is None:start=old
            lim=np.broadcast_to(np.full((len(self.tk),self.n,1),trust),C.shape).copy()
            lim[0,~self.end_allowed]=0;lim[-1,~self.end_allowed]=0
            op=linprog(np.r_[np.zeros(C.size),1.],A_ub=vstack(A),b_ub=b,bounds=[(-x,x) for x in lim.ravel()]+[(0.,1.)],method='highs',options={'time_limit':160})
            if not op.success:hist.append(dict(lp=op.message));break
            direction=op.x[:-1].reshape(C.shape);accepted=None
            for h in (1.,.5,.25,.125,.0625,.03125,.015625):
                c=np.rint((C+h*direction)*2.**38)/(2.**38)
                if self.global_lip(c)>.864:continue
                now=self.evaluate(c)[0]
                if now<old-1.e-6:accepted=(h,c,now);break
            if accepted is None:trust*=.4;hist.append(dict(it=it,accepted=False,current=old));continue
            h,C,ev=accepted;hist.append(dict(it=it,h=h,full_spectrum=ev,lipschitz=float(self.global_lip(C))))
            print('complete material registration at the same actual protected witnesses',hist[-1],flush=True)
            np.savez_compressed(out/'wider-physical-torus-with-a-protected-global-material-clock.npz',chart=C,centers=self.center,
                widths=self.width,times=self.tk,allowed_at_ends=self.end_allowed,physical_controls=self.P,original_metric=self.target_c)
        from fractions import Fraction
        maxlip=max(sum((2*sum(abs(Fraction.from_float(float(x))) for x in row)/Fraction.from_float(float(width))
                         for row,width in zip(stage,self.width)),Fraction(0)) for stage in C)
        if maxlip>=Fraction(87,100):raise ArithmeticError('exact physical material map Lipschitz bound')
        if np.any(C[[0,-1]][:,~self.end_allowed]):raise ArithmeticError('protected anchor support')
        return dict(initial=start,final=ev,events=hist,global_lipschitz=float(self.global_lip(C)),
            exact_lip_numerator=maxlip.numerator,exact_lip_denominator=maxlip.denominator,selected=len(C[0]),
            allowed_at_endpoints=int(self.end_allowed.sum()),end_witness_guard=self.pad,derivative_error=self.fd)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);r=Chart(p).solve(out)
    report(out,'actual-spectral-window-after-the-protected-standing-material-registration-on-the-wide-world.json',r)
    print('complete protected torus comparison material chart',r,flush=True)


if __name__=='__main__':main()
