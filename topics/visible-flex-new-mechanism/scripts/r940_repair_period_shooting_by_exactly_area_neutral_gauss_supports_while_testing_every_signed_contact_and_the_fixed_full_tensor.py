"""Apply normal-sphere support displacements to the new two-period shoot.
The exact area derivative is a linear functional for the *finite* move
on T2. Project all controls onto its kernel before changing the surface.
The normal remains the original outward normal throughout.
"""
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator
from shoot_actual_periods_and_project_contact import Bank,Base,E,sync,R
from constant_area_parallel_repair import report
from compact_world_parallel_repair import reps
from harm_world import Periods
from exact_periods import gradient

def physical(st,y):
    C=expm(np.tensordot(y[:5],E,axes=1));inverse=np.linalg.inv(C)
    T=(st.T-y[5]*st.D)@C.T
    dt=np.cross(T[:,0],T[:,1]);density=np.linalg.norm(dt,axis=1)
    s=np.sqrt(st.area/density[:st.n].mean());x=s*(st.X-y[5]*st.N)@C.T
    v=st.N@inverse;norm=np.linalg.norm(v,axis=1);normal=v/norm[:,None]
    dif=st.D@inverse;dif-=np.einsum('nsc,nc->ns',dif,normal)[:,:,None]*normal[:,None,:]
    return x,s*T,-normal,-dif/norm[:,None,None],s

def directions(bank,raw,yp):
    out=[];M=30
    for j in range(M):
        d=(j+.5)*2/M-1;k=j*np.pi*(3-np.sqrt(5))
        out.append([np.sqrt(1-d*d)*np.cos(k),np.sqrt(1-d*d)*np.sin(k),d,.36])
    problem=raw['held_child'][:,3:].max(axis=1)
    for j in np.argsort(-problem)[:30]:
        st=bank.at(raw['held'][j]);x,T,n,dn,sc=physical(st,yp(raw['held'][j]))
        G=T@T.transpose(0,2,1);Q=np.linalg.inv(np.linalg.cholesky(G))
        k=np.linalg.eigvalsh(Q@(-T@dn.transpose(0,2,1))@Q.transpose(0,2,1))
        for i in np.argsort(-abs(k).max(axis=1))[:10]:
            if any(np.dot(n[i],v[:3])>.972 for v in out[M:]):continue
            out.append([*n[i],.74])
            if len(out)>=46:break
        if len(out)>=46:break
    a=np.array(out);a[:,:3]/=np.linalg.norm(a[:,:3],axis=1)[:,None];return a

class Section:
    def __init__(self,st,y,axes):
        self.st=st;self.x,self.T,self.N,self.D,self.s=physical(st,y)
        self.n=st.n;self.q=st.q;self.axes=axes
        ax=axes[:,:3];cut=axes[:,3]
        k=self.N@ax.T;v=ax[None,:,:]-k[:,:,None]*self.N[:,None,:]
        p=np.maximum(0.,(k-cut)/(1-cut));f=(1-cut)*p**4/8
        df=p**3/2;dd=1.5*p*p/(1-cut)
        self.Z=f[:,:,None]*self.N[:,None,:]+df[:,:,None]*v
        dproj=np.einsum('nsc,kc->nks',self.D,ax)
        self.B=(f-k*df)[:,:,None,None]*self.D[:,None,:,:]+(dd[:,:,None]*dproj)[:,:,:,None]*v[:,:,None,:]
        n=self.n;G=self.T[:n]@self.T[:n].transpose(0,2,1);rho=np.sqrt(np.linalg.det(G))
        dual=np.linalg.solve(G,self.T[:n])
        ell=np.einsum('n,nsc,nksc->k',rho,dual,self.B[:n],optimize=True)/n
        e=ell@ell
        # This formula is continuous even when all area responses vanish.
        self.proj=(e*np.eye(len(ell))-ell[:,None]*ell[None,:])/(e+1e-16)
        self.ell=ell;self.area=rho.mean()
    def evaluate(self,w,rows=False):
        c=self.proj@w
        X=self.x+np.einsum('nkc,k->nc',self.Z,c)
        T=self.T+np.einsum('nksc,k->nsc',self.B,c)
        G=T@T.transpose(0,2,1);inv=np.linalg.inv(G);rho=np.sqrt(np.linalg.det(G))
        Q=np.linalg.inv(np.linalg.cholesky(G));II=-T@self.D.transpose(0,2,1)
        kval,U=np.linalg.eigh(Q@II@Q.transpose(0,2,1));U=Q.transpose(0,2,1)@U
        W=self.st.Q;ev,V=np.linalg.eigh(W@G@W.transpose(0,2,1));V=W.transpose(0,2,1)@V
        n=self.n;hm=Periods(T[:n].reshape(*self.st.sh,2,3));H=hm.H;det=np.sqrt(np.linalg.det(H))
        per=np.array([np.log(H[0,0]/det),H[0,1]/det]);freq=2*np.pi*np.array([[1,0],[1,-1],[2,0]])
        zz=np.exp(1j*(hm.U@freq.T)).reshape(n,-1);coef=rho[:n]@zz/rho[:n].sum();amp=abs(coef)
        tag=[];val=[];jac=[];feet=[]
        def put(j,i,ph,grad):
            tag.append(j);val.append(ph);feet.append(i)
            if rows:jac.append(grad@self.proj)
        if rows:
            half=self.B@T.transpose(0,2,1)[:,None,:,:];dG=half+half.transpose(0,1,3,2)
            dII=-self.B@self.D.transpose(0,2,1)[:,None,:,:]
            dtr=np.einsum('nij,nkji->nk',inv,dG)*.5
            dn0=rho[:n,None,None]*inv[:n]
            dC=dtr[:n,:,None,None]*dn0[:,None,:,:]-dn0[:,None,:,:]@dG[:n]@inv[:n,None,:,:]
            D=hm.D.reshape(n,2,2);dH=np.einsum('nai,nkab,nbj->kij',D,dC,D,optimize=True)/n
            ht=.5*np.einsum('ij,kji->k',np.linalg.inv(H),dH)
            P=np.stack((dH[:,0,0]/H[0,0]-ht,(dH[:,0,1]-H[0,1]*ht)/det))@self.proj
        else:P=None
        tree=cKDTree(X)
        for j,sg in [(0,-1),(1,1)]:
            v=sg*(ev[:,j]-1);f=sg*R*kval[:,j]
            for i in reps(v,self.q,4 if rows else 1):
                grad=None
                if rows:
                    u=V[i,:,j];grad=sg*np.einsum('i,kij,j->k',u,dG[i],u)
                put(0,i,v[i],grad)
            for i in reps(f,self.q,4 if rows else 1):
                grad=None
                if rows:
                    u=U[i,:,j];grad=sg*R*np.einsum('i,kij,j->k',u,dII[i]-kval[i,j]*dG[i],u)
                put(1,i,f[i],grad)
            _,ids=tree.query(X+sg*R*self.N,k=24);delx=X[ids]-X[:,None]
            dl=np.einsum('nki,nki->nk',delx,delx);s=2*sg*R*np.einsum('nki,ni->nk',delx,self.N)/np.maximum(dl,1e-25)
            s[dl<1e-13]=-np.inf;row=s.argmax(axis=1);s=s[np.arange(len(X)),row]
            for i in reps(s,self.q,4 if rows else 1):
                h=ids[i,row[i]];ddx=self.Z[h]-self.Z[i];dd=X[h]-X[i];grad=None
                if rows:grad=(2*sg*R*(ddx@self.N[i])-2*s[i]*(ddx@dd))/(dd@dd)
                put(2,i,s[i],grad);feet.append(h)
        AJ=[]
        if rows:
            for j in range(3):
                ph=(zz[:,j]*np.conj(coef[j])/max(1e-13,amp[j])).reshape(self.st.sh)
                ad=gradient(hm.solve(-ph.imag*hm.density/hm.density.mean()),hm.k,hm.l).reshape(n,2)
                qk=D@freq[j]
                AJ.append(((rho[:n]*(ph.real.ravel()-amp[j]))@dtr[:n]/rho[:n].sum()
                  -np.einsum('ni,nkij,nj->k',ad,dC,qk,optimize=True)/n)@self.proj)
        val=np.array(val);tag=np.array(tag)
        sums=np.array([val[tag==j].max() for j in range(3)])
        return per,P,sums,val,np.asarray(jac),tag,self.q[feet],amp,np.array(AJ),rho[:n].mean()/self.area-1
def objective(pr,z,am):
    return 3*max(0.,z[1:].max()-.9985)+.1*z[0]+4*np.linalg.norm(pr)+1.1*max(abs(am))
def fit(sec,start,h0,a0):
    w=start.copy();history=[];m=len(w)
    for step in range(7):
        h,P,z,y,J,tag,feet,a,A,area=sec.evaluate(w,True)
        y=np.r_[y,a-a0,a0-a];J=np.vstack((J,A,-A));tag=np.r_[tag,np.full(6,3)]
        Aaug=np.column_stack((J,-(tag==0).astype(float),-np.isin(tag,[1,2]).astype(float),-(tag==3).astype(float)))
        Eq=np.column_stack((P,np.zeros((2,3))))
        bounds=[(max(-.0018,-.0037-v),min(.0018,.0037-v)) for v in w]+[(0,None),(.9978,None),(0,None)]
        sol=linprog([0.]*m+[.1,3.,1.1],A_ub=Aaug,b_ub=-y,A_eq=Eq,b_eq=h0-h,bounds=bounds,method='highs')
        if not sol.success:break
        prev=objective(h-h0,z,a-a0);accepted=False
        for alpha in (1.,.5,.25,.125,.0625):
            c=w+alpha*sol.x[:m];v=sec.evaluate(c)
            if objective(v[0]-h0,v[2],v[7]-a0)<prev-2e-7:
                w=c;accepted=True;break
        history.append(accepted)
        if not accepted:break
    return w,sum(history)
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);base=Base(p)
    a=np.load(p/'first_world_and_common_tensor_on_the_released_equal_area_torus.npz')
    raw=np.load(p/'period_shooting_and_geometry_on_the_released_torus.npz')
    ts=raw['times'];ys=PchipInterpolator(ts,raw['controls'],axis=0)
    hot=raw['held_child'][:,3:].max(axis=1);hi=np.where(hot>.996)[0]
    extra=np.unique(raw['feet'][np.unique(np.r_[hi,np.argsort(-hot)[:15]])].reshape(-1,2),axis=0)
    bank=Bank(base,(23,29),.581,extra,float(a['common_scalar']),a['tensor'])
    axes=directions(bank,raw,ys)
    times=np.unique(np.r_[ts,raw['held'][np.unique(np.r_[hi,np.argsort(-hot)[:15]])]])
    zero=np.zeros(len(axes));p0=Section(bank.at(0),ys(0),axes).evaluate(zero);h0,a0=p0[0],p0[7]
    cs=[];work=[];act=[];ww=[]
    for t in times:
        sec=Section(bank.at(t),ys(t),axes)
        if t<=1/16 or t==1:c=zero.copy();k=0
        else:
            c,k=fit(sec,cs[-1].copy() if cs else zero,h0,a0)
            z=sec.evaluate(c);q=sec.evaluate(zero)
            if objective(z[0]-h0,z[2],z[7]-a0)>objective(q[0]-h0,q[2],q[7]-a0):c,k=zero.copy(),0
        c=np.rint(c*2**36)/2**36;cs.append(c);act.append(k)
        r=sec.evaluate(c);work.append([*r[0]-h0,*r[2]]);ww.extend(r[6])
    C=np.array(cs);clock=PchipInterpolator(times,C,axis=0)
    b=Bank(base,(37,43),.2913,np.unique(np.vstack((extra,ww)),axis=0),float(a['common_scalar']),a['tensor'])
    ini=Section(b.at(0),ys(0),axes).evaluate(zero);h0,a0=ini[0],ini[7]
    held=np.unique(np.r_[times,raw['held'],(np.arange(149)+.397)/149]);both=[];hf=[]
    for t in held:
        sec=Section(b.at(t),ys(t),axes)
        row=[]
        for c in (zero,clock(t)):
            y=sec.evaluate(c);row.append([*y[0]-h0,*y[2],*y[7]-a0,y[9]]);hf.append(y[6])
        both.append(row)
    both=np.array(both)
    from fractions import Fraction
    # Exact input control box plus shape-preserving interpolation and
    # the contractive area projector bound C_h without an area-integral
    # error estimate. The old directed conservative reach is 0.2038827.
    maxcoef=max(Fraction(float(np.abs(C).max())),Fraction(0))
    cost=len(axes)*maxcoef
    if cost>=Fraction(20388,100000):raise ArithmeticError('global support regularity')
    z=dict(axes=len(axes),knots=len(times),held=len(held),materials=len(b.q),actual_accepted=sum(act),
       independent=np.max(abs(both),axis=0).tolist(),whole_C_norm_upper=float(cost),endpoint_controls_zero=bool(not np.any(C[[0,-1]])),
       conservative_whole_reach_lower=float(Fraction(20388,100000)-cost))
    np.savez_compressed(o/'exactly_area_neutral_gauss_supports_after_the_two_period_return.npz',
       time=times,control=C,axes=axes,work=work,counts=act,held=held,held_metrics=both,feet=np.asarray(hf).reshape(len(held),2,-1,2))
    report(o,'gauss-support-contact-and-metric-return-on-the-released-equal-area-torus.json',z)
    print('area-neutral-normal-support-result',z,flush=True)
if __name__=='__main__':main()
