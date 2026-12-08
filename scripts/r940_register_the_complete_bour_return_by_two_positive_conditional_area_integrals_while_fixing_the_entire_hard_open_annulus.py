"""An explicit hard-collar-preserving area registration on all seven complete physical tori."""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import solve
from numpy.polynomial.legendre import leggauss
import balanced as bal
import scalar_graph as G
from sections import local,signed_witness,log_metric
TAU=2*np.pi
floor=1e-4
gl,gw=leggauss(12);gl=(gl+1)/2;gw=gw/2
def signed(q):return (q+np.pi)%TAU-np.pi
def cut(q,lo,hi):
    x=signed(q);d=np.abs(x);a=np.clip((d-lo)/(hi-lo),0.,1.)
    y=a**3*(10+a*(-15+6*a));dy=30*a*a*(1-a)**2*np.sign(x)/(hi-lo)
    ddy=60*a*(1-a)*(1-2*a)/(hi-lo)**2
    return y,dy,ddy
def grid(n):
    pos=np.r_[np.geomspace(5e-7,.7,53),np.linspace(.00035,.002,11),np.linspace(.002,.006,13),1e-6,4e-6,.0021,.005,.55,.18,.35]
    q=np.unique(np.round(np.r_[np.arange(n)*TAU/n,pos,TAU-pos,0.],13))
    return np.r_[q,TAU]
def field(m,u,q):
    U,Q=np.broadcast_arrays(u,q)
    return G.field(m,U,signed(Q),8e-5,.62,True)[0]
class Density:
    """The positive trigonometric spline has a true primitive in each material coordinate."""
    def __init__(self,m,n,qs,initial=None):
        self.n=n;self.initial=initial;self.q=qs
        u=np.arange(n)*TAU/n;W=field(m,u[None,:],qs[:-1,None])
        b=local(W)[3];assert b.min()>floor
        c=np.fft.fft(np.sqrt(b-floor),axis=1)/n
        self.spline=CubicSpline(qs,np.vstack([c,c[:1]]),axis=0,bc_type='periodic')
        self.k=np.rint(np.fft.fftfreq(n,1/n)).astype(int)
        self.pref=self.prefix(False)
        self.weightpref=self.prefix(True)
    def coeff(self,q,order=2):
        q=np.asarray(q);a=[self.spline(q,nu=i) for i in range(order+1)]
        if self.initial is None:return a
        s=[self.initial.spline(q,nu=i) for i in range(order+1)];z=[v[:,None] for v in cut(q,1e-6,4e-6)]
        d=[v-b for v,b in zip(a,s)]
        out=[s[0]+z[0]*d[0]]
        if order>=1:out.append(s[1]+z[0]*d[1]+z[1]*d[0])
        if order>=2:out.append(s[2]+z[0]*d[2]+2*z[1]*d[1]+z[2]*d[0])
        return out
    def mass(self,q,der=False,weighted=False):
        c=self.coeff(np.asarray(q),int(der));v=TAU*(floor+(abs(c[0])**2).sum(1))
        w,wp,_=cut(q,4e-6,.35) if weighted else (1.,0.,0.)
        if not der:return v*w
        vp=2*TAU*(c[0].conj()*c[1]).sum(1).real
        return v*w,vp*w+v*wp
    def piece(self,a,b,weighted):
        x=a[:,None]+(b-a)[:,None]*gl
        return (b-a)*(self.mass(x.ravel(),weighted=weighted).reshape(x.shape)@gw)
    def prefix(self,weighted):
        return np.r_[0.,np.cumsum(self.piece(self.q[:-1],self.q[1:],weighted))]
    def radial(self,q,weighted=False):
        pref=self.weightpref if weighted else self.pref
        ix=np.clip(np.searchsorted(self.q,q,side='right')-1,0,len(self.q)-2)
        return pref[ix]+self.piece(self.q[ix],q,weighted)
    def invert(self,target):
        ix=np.clip(np.searchsorted(self.pref,target,side='right')-1,0,len(self.q)-2)
        low=self.q[ix].copy();high=self.q[ix+1].copy();org=low.copy()
        q=low+(high-low)*np.clip((target-self.pref[ix])/(self.pref[ix+1]-self.pref[ix]),0.,1.)
        for _ in range(7):
            err=self.pref[ix]+self.piece(org,q,False)-target
            low=np.where(err<0,q,low);high=np.where(err>0,q,high)
            xn=q-err/self.mass(q)
            q=np.where((xn<low)|(xn>high),(low+high)/2,xn)
        return q
    def rings(self,q):return Cond(self,q)

class Cond:
    def __init__(self,den,q):
        z=den.coeff(q);n=den.n;n2=2*n-1
        def padded(c):
            b=np.zeros((len(q),n2),complex);b[:,den.k%n2]=c
            return (n2*np.fft.ifft(b,axis=1)).real
        v,g,h=map(padded,z)
        E=[np.fft.rfft(a,axis=1)/n2 for a in [floor+v*v,2*v*g,2*(g*g+v*h)]]
        B=[TAU*x[:,:1].real for x in E]
        e=E[0]/B[0];d=(E[1]-e*B[1])/B[0];dd=(E[2]-e*B[2]-2*d*B[1])/B[0]
        self.e=e[:,1:];self.d=d[:,1:];self.dd=dd[:,1:];self.k=np.arange(1,n)
    def evaluate(self,x,full=False):
        # Rows are radial values, columns physical angle. The zero mode is exact by normalization.
        k=self.k;E=np.exp(1j*x[:,:,None]*k)
        def pair(z,c):return 2*np.einsum('qnk,qk->qn',z,c,optimize=True).real
        I=(E-1)/(1j*k);v=x/TAU+pair(I,self.e);du=1/TAU+pair(E,self.e)
        if not full:return v,du
        return v,du,pair(I,self.d),pair(E,self.e*(1j*k)),pair(E,self.d),pair(I,self.dd)
    def inverse(self,val):
        shift=np.floor(val);v=val-shift
        x=TAU*v;l=np.zeros_like(v);h=x*0+TAU
        for _ in range(10):
            y,d=self.evaluate(x)
            if d.min()<=0:raise ValueError('positive conditional density')
            diff=y-v;l=np.where(diff<0,x,l);h=np.where(diff>0,x,h)
            nxt=x-diff/d
            x=np.where((nxt<l)|(nxt>h),(l+h)/2,nxt)
        x+=TAU*shift
        return x

def twisting(q):
    # All angle corrections vanish identically on a common open hard neighborhood.
    w,wp,wpp=cut(q,4e-6,.35);s=[];d=[];dd=[]
    for k in range(1,5):
        for f,f1 in [(np.sin(k*q),k*np.cos(k*q)),(np.cos(k*q),-k*np.sin(k*q))]:
            s.append(w*f);d.append(w*f1+wp*f);dd.append(wpp*f+2*wp*f1-w*k*k*f)
    return np.column_stack(s),np.column_stack(d),np.column_stack(dd)
def jvp_metric(T,DT):
    b=DT@T.swapaxes(-1,-2)
    return b+b.swapaxes(-1,-2)
class Compare:
    def __init__(self,m0,m,s,t,u,q):
        self.m=m;self.s=s;self.t=t;self.q=q
        self.c=(t.pref[-1]-s.pref[-1])/s.weightpref[-1]
        ct=self.c;q=np.asarray(q);self.u=np.broadcast_to(u[None,:],(len(q),len(u))).copy()
        y=s.radial(q)+ct*s.radial(q,True)
        v=t.invert(y);self.v=v
        A,Ap=s.mass(q,True);aw,awp=s.mass(q,True,True)
        B,Bp=t.mass(v,True);self.vp=(A+ct*aw)/B
        self.vpp=(Ap+ct*awp-Bp*self.vp**2)/B
        self.r0=s.rings(q).evaluate(self.u,True);self.rx=t.rings(v)
        self.bet,self.db,self.ddb=twisting(q)
        self.ref=field(m0,self.u,q[:,None]);T=self.ref[:,:,1:3,:]
        g=T@T.swapaxes(-1,-2);e,a=np.linalg.eigh(g)
        self.white=(a/np.sqrt(e)[...,None,:])@a.swapaxes(-1,-2)
        self.ref_density=local(self.ref)[3]
        self.quad=np.sqrt((np.roll(q,-1)-np.roll(q,1))%TAU/2)[:,None]
    def body(self,coef,derivative=False,save=False):
        a,au,aq,auu,auq,aqq=self.r0
        u=self.rx.inverse(a+(self.bet@coef)[:,None]);v=self.v[:,None];vp=self.vp[:,None];vpp=self.vpp[:,None]
        y,yu,yq,yuu,yuq,yqq=self.rx.evaluate(u,True)
        uu=au/yu;uq=(aq+(self.db@coef)[:,None]-yq*vp)/yu
        uuu=(auu-yuu*uu**2)/yu
        uuq=(auq-uu*(yuu*uq+yuq*vp))/yu
        uqq=(aqq+(self.ddb@coef)[:,None]-yuu*uq**2-2*yuq*uq*vp-yqq*vp**2-yq*vpp)/yu
        X=field(self.m,u,v)
        U,V,UU,UV,VV=(X[:,:,j] for j in (1,2,3,4,5))
        def mul(t,z):return t[...,None]*z
        t1=mul(uu,U);t2=mul(uq,U)+mul(vp,V);T=np.stack([t1,t2],axis=2)
        g=T@T.swapaxes(-1,-2);norm=self.white@g@self.white
        ev=np.linalg.eigvalsh(norm);ln=np.log(ev)
        jac=uu*vp
        scale=1+self.c*cut(self.q,4e-6,.35)[0]
        actual_density=local(X)[3]*jac
        raw_error=abs(actual_density/self.ref_density-scale[:,None])
        HARD=abs(signed(self.q))<1e-6
        stat=dict(log=float(abs(ln).max()),l2=float(np.sqrt(np.mean(ln**2))),determinant_density_error=float(raw_error.max()),minimum_jac=float(jac.min()),area_change=self.c,angular_inverse_error=float(np.max(abs(y-a-(self.bet@coef)[:,None]))),hard_register_error=float(np.max(abs(u[HARD]-self.u[HARD]))) if HARD.any() else None)
        target=norm-scale[:,None,None,None]*np.eye(2)
        WW=self.quad*np.sqrt(1+.3*np.max(abs(ln),axis=-1)**2)
        def pack(mat):
            return (WW[:,:,None]*np.stack([mat[:,:,0,0],np.sqrt(2)*mat[:,:,0,1],mat[:,:,1,1]],axis=-1)).ravel()
        res=pack(target)
        stat['weighted_defect']=float(np.linalg.norm(res))
        if derivative:
            rows=[]
            for b,db in zip(self.bet.T,self.db.T):
                du=b[:,None]/yu
                dup=-yuu*uu*du/yu
                duq=(db[:,None]-(yuu*uq+yuq*vp)*du)/yu
                dt1=mul(uu*du,UU)+mul(dup,U)
                dt2=mul(du*uq,UU)+mul(du*vp,UV)+mul(duq,U)
                dg=jvp_metric(T,np.stack([dt1,dt2],axis=2))
                rows.append(pack(self.white@dg@self.white))
            return stat,res,np.column_stack(rows)
        if save:
            W=np.stack([X[:,:,0],t1,t2,mul(uu**2,UU)+mul(uuu,U),mul(uu*uq,UU)+mul(uu*vp,UV)+mul(uuq,U),mul(uq**2,UU)+mul(2*uq*vp,UV)+mul(vp**2,VV)+mul(uqq,U)+mul(vpp,V)],axis=2)
            return stat,W,np.stack(np.broadcast_arrays(u,v),axis=-1)
        return stat
def sizes(qbase):
    return np.unique(np.round(np.r_[np.arange(qbase)*TAU/qbase,0,5e-7,TAU-5e-7,np.geomspace(1e-5,.55,15),TAU-np.geomspace(1e-5,.55,15)],13))
def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    z=json.loads((root/'all-balanced-physical-graphs.json').read_text())['z']
    vv=[]
    for f in sorted(root.glob('scalar-normal-complete-order-256-phase-*.npz')):
        with np.load(f) as v:vv.append(float(v['v']))
    assert len(vv)==7
    models=[bal.build(z,v,6144) for v in vv]
    table=[];coef=np.zeros((7,8))
    for n,nq,nu,qwork,steps in [(65,129,49,75,2),(97,193,83,111,1)]:
        knots=grid(nq);q=sizes(qwork);u=np.arange(nu)*TAU/nu
        init=Density(models[0],n,knots)
        stats=[];table.append(stats);XX=[];grams=[]
        for t,m in enumerate(models):
            den=init if t==0 else Density(m,n,knots,init)
            fit=Compare(models[0],m,init,den,u,q)
            before=fit.body(coef[t]);history=[]
            if t:
                for it in range(steps):
                    old,r,J=fit.body(coef[t],True)
                    dx=solve(J.T@J+.01*np.eye(8),-J.T@r,assume_a='pos')
                    dx*=min(1,.004/max(abs(dx).max(),1e-14))
                    for w in (1.,.5,.25,.125):
                        a=fit.body(coef[t]+w*dx)
                        if a['weighted_defect']<old['weighted_defect'] and a['log']<old['log']+.001:
                            coef[t]+=w*dx;history.append([w,old['log'],a['log']]);break
                    else:break
            final,W,mapping=fit.body(coef[t],save=True)
            stats.append(dict(t=t,before=before,steps=history,after=final))
            print('complete positive hard-ring area registration',n,t,before,history,final,flush=True)
            if n==97:
                np.savez_compressed(out/f'whole-registered-phase-{t}.npz',u=u,q=q,six=W.astype(np.float32),material_map=mapping.astype(np.float32),beta=coef[t])
            XX.append(W[:,:,0,:].copy());grams.append(local(W)[0])
            (out/'whole-area-registered-work.json').write_text(json.dumps(dict(levels=table,controls=coef.tolist()),indent=1))
        qa=np.unique([np.argmin(abs(signed(q-TAU*k/32))) for k in range(32)]);ia=np.arange(0,len(u),max(1,len(u)//44))
        whole_log=max(float(log_metric(a,b).max()) for i,a in enumerate(grams) for b in grams[:i])
        endpoints=[x[np.ix_(qa,ia)].reshape(-1,3) for x in (XX[0],XX[-1])]
        pro=[signed_witness(*endpoints,ss) for ss in (1,-1)]
        ring=[x[0,ia] for x in (XX[0],XX[-1])];pr=[signed_witness(*ring,ss) for ss in (1,-1)]
        stats.append(dict(pairwise_log=whole_log,marked=min(a['lower'] for a in pro)/2.6701439,hard_only=min(a['lower'] for a in pr)/2.6701439,witness=pro))
        print('genuine newly registered movement',n,stats[-1]['marked'],stats[-1]['hard_only'],'pairwise metric',whole_log,flush=True)
        (out/'whole-area-registered-work.json').write_text(json.dumps(dict(levels=table,controls=coef.tolist()),indent=1))
if __name__=='__main__':main()
