"""Use genuine conformal changes of the entire ambient space after the quadratic torus while keeping its harmonic classes."""
from pathlib import Path
import json
import numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack,eye
import geometry as E
import quadratic_physical as qp
from quadratic_physical import tr,norm
from affine_prior import radius
from joint_all import signed_witness

def blend(t,ts,cs):
    i=np.clip(np.searchsorted(ts,t,side='right')-1,0,len(ts)-2)
    b=(t-ts[i])/(ts[i+1]-ts[i]);return (1-b)*cs[i]+b*cs[i+1]
def coordinates(b,x):
    radii=np.sum(x*x,axis=1);D=1.-2*x@b+(b@b)*radii
    grad=-2*x+2*radii[:,None]*b
    if D.min()<.5:raise ValueError('ambient pole approaches the physical family')
    return D,grad
def image(x,b):
    d,_=coordinates(b,x);return (x-np.sum(x*x,axis=1)[:,None]*b)/d[:,None]
def extrema(X,N,cur):
    # Compute the signed tangent-ball endpoint at each source over all sampled target sites.
    # For endpoint k, a nearest point of X+N/k with distance <1/k gives a strictly larger k.
    tree=cKDTree(X);n=len(X);idx=np.arange(n);out=[]
    for sign in (1,-1):
        k=np.maximum((sign*cur).max(1),.12)
        work=idx.copy()
        for _ in range(12):
            if not len(work):break
            _,j=tree.query(X[work]+sign*N[work]/k[work,None],k=2)
            j=np.where(j[:,0]!=work,j[:,0],j[:,1]);d=X[j]-X[work];dist=np.sum(d*d,axis=1)
            test=2*sign*np.einsum('ij,ij->i',N[work],d)/dist
            bigger=test>k[work]+2e-11;k[work]=np.maximum(k[work],test);work=work[bigger]
        for i in work:
            d=X-X[i];den=np.sum(d*d,axis=1);den[i]=1.
            k[i]=max(k[i],np.max(2*sign*(d@N[i])/den))
        out.append(k)
    return np.stack(out,axis=1)
class Data:
    def __init__(self,t,st,c,A0,needcheck=False):
        X,T,N,II,_,_,_=qp.warped(c,st.geometry,True)
        xi,Ti=qp.warped(c,st.integ);am=norm(np.cross(Ti[:,0],Ti[:,1]));s=np.sqrt(A0/am.mean())
        self.xi=s*xi;self.mu=am/am.sum();self.t=t
        self.X=s*X;self.N=N;Q=np.linalg.inv(np.linalg.cholesky(T@tr(T)))
        self.curv=np.linalg.eigvalsh(Q@II@tr(Q))/s;self.ext=extrema(self.X,N,self.curv)
        mx,mt=qp.warped(c,st.material);self.mx=s*mx
        self.lam=np.linalg.eigvalsh(s*s*st.R@mt@tr(mt)@tr(st.R))
    def evaluate(self,b,rows=False):
        di,dy=coordinates(b,self.xi);weights=self.mu/di**2;s=1/np.sqrt(weights.sum())
        ds=np.average(dy/di[:,None],axis=0,weights=weights);D,A=coordinates(b,self.X)
        shift=2*np.einsum('ij,ij->i',(b@b)*self.X-b,self.N)
        z=radius*(D[:,None]*self.ext+shift[:,None]*np.array([1.,-1.]))/s
        fc=radius*(D[:,None]*self.curv+shift[:,None])/s
        dm,am=coordinates(b,self.mx);L=self.lam*(s/dm[:,None])**2;err=abs(L-1)
        q=dict(focal=float(abs(fc).max()),ball_focal=float(z.max()),metric=float(err.max()),scale=float(s),marks=s*image(self.mx,b))
        if not rows:return q
        i,j=np.unravel_index(np.argsort(z.ravel())[-42:],z.shape)
        sign=1-2*j;dn=2*(2*(self.X[i]*self.N[i]).sum(axis=1)[:,None]*b-self.N[i])
        g=radius*(self.ext[i,j,None]*A[i]+sign[:,None]*dn)/s-z[i,j,None]*ds
        ii,jj=np.unravel_index(np.argsort(err.ravel())[-28:],err.shape)
        mr=2*np.sign(L[ii,jj]-1)[:,None]*L[ii,jj,None]*(ds-am[ii]/dm[ii,None])
        return q,z[i,j],g,err[ii,jj],mr
    def check(self):
        b=np.array([.007,-.009,.003]);d=np.array([.17,.35,-.24]);q,price,rows,err,mr=self.evaluate(b,True)
        s=q['scale'];Y=s*image(self.X,b);D,_=coordinates(b,self.X)
        wd=2*((b@b)*self.X-b)
        R=np.eye(3)[None]-2*np.einsum('i,pj->pij',b,self.X)-np.einsum('pi,pj->pij',Y/s,wd)
        normal=(R@self.N[...,None])[...,0]
        i=np.arange(0,len(Y),7);j=(i+np.arange(len(i))%541+11)%len(Y)
        ch=Y[j]-Y[i];u=2*np.sum(normal[i]*ch,1)/np.sum(ch*ch,1)
        old=self.X[j]-self.X[i];v=2*np.sum(self.N[i]*old,1)/np.sum(old*old,1)
        pred=(D[i]*v+np.sum(wd[i]*self.N[i],1))/s
        eps=5e-7;a=self.evaluate(b-eps*d);z=self.evaluate(b+eps*d)
        fd=[abs((z['ball_focal']-a['ball_focal'])/(2*eps)-rows[np.argmax(price)]@d),
            abs((z['metric']-a['metric'])/(2*eps)-mr[np.argmax(err)]@d)]
        exact=float(max(abs(u-pred)))
        if exact>1e-8 or max(fd)>2e-5:raise ValueError((exact,fd))
        return [exact,*fd]

def weights(t,k):
    a=np.zeros(len(k));i=np.clip(np.searchsorted(k,t,side='right')-1,0,len(k)-2);f=(t-k[i])/(k[i+1]-k[i]);a[i]=1-f;a[i+1]=f;return a
def build(t,gr,w,C,K,g,base,cs,knots,A0):
    b=blend(t,base['times'],base['coeff']);c=blend(t,knots,cs)
    st=qp.Station(w,C,t,b,K,g,*gr)
    if A0 is None:A0=st.periods(c,False)[1]
    d=Data(t,st,c,A0);w.raw.clear();return d,A0
def summary(data,ts,k,bs):
    q=[p.evaluate(weights(t,k)@bs) for t,p in zip(ts,data)]
    return dict(focal=max(p['focal'] for p in q),ball_focal=max(p['ball_focal'] for p in q),metric=max(p['metric'] for p in q),
          worst_time=float(ts[np.argmax([p['ball_focal'] for p in q])]),
          signed=[signed_witness(q[0]['marks'],q[-1]['marks'],sg)['lower']/2.66478 for sg in (1,-1)])

def improve(data,ts,k,bs,trust):
    A=[];rhs=[];nv=bs.size
    for st,t in zip(data,ts):
        if t==0 or t==1:continue
        h=weights(t,k);q,val,r,err,mr=st.evaluate(h@bs,True)
        z=(r[:,None,:]*h[None,:,None]).reshape(-1,nv)
        A.append(csr_matrix(np.c_[z,-np.ones(len(z))]));rhs.extend(-val)
        z=(mr[:,None,:]*h[None,:,None]).reshape(-1,nv)
        A.append(csr_matrix(np.c_[z,np.zeros(len(z))]));rhs.extend(.278-err)
    M=vstack(A);I=eye(nv,format='csr');zz=csr_matrix((nv,1))
    MM=vstack((hstack((M,csr_matrix((M.shape[0],nv)))),hstack([I,zz,-I]),hstack([-I,zz,-I])),format='csr')
    bounds=[(max(-trust,-.035-x),min(trust,.035-x)) for x in bs.ravel()];bounds[:3]=bounds[-3:]=[(0,0)]*3
    r=linprog(np.r_[np.zeros(nv),1.,np.full(nv,.0008)],A_ub=MM,b_ub=np.r_[rhs,np.zeros(2*nv)],
            bounds=bounds+[(.90,1.20)]+[(0,None)]*nv,method='highs')
    return (r.x[:nv].reshape(bs.shape),r.x[nv]) if r.success else (None,r.message)


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);w=E.World(p)
    C=np.load(p/'actual-diameter-torus-shape-registration-and-target.npz')['controls']
    K=np.fromfile(p/'complete-forward-area-shear-material-charts.bin','<f8').reshape(69,81,73,3)
    g=np.fromfile(p/'static-positive-tensor-in-the-forward-area-shear-chart.bin','<f8').reshape(81,73,3)
    base=np.load(p/'complete-shape-first-offset-affinities.npz');prior=np.load(p/'ambient-quadratic-physical-torus-and-periods.npz')
    c=prior['coeff'];k=prior['times'];record=json.loads((p/'complete-quadratic-torus-held-audit.json').read_text())
    audit=np.array(record['all_samples']);bad=np.argsort(audit[:,3:5].max(axis=1))[-20:]
    bk=np.unique(np.r_[np.arange(17)/16,k,audit[bad,0]])
    ts=np.unique(np.r_[np.arange(65)/64,bk,(bk[:-1]+bk[1:])/2])
    gr=(E.grid(83,93,.217),E.grid(101,111,.281),E.grid(49,57,.283))
    A0=None;data=[]
    for t in ts:
        st,A0=build(t,gr,w,C,K,g,base,c,k,A0);data.append(st)
    bs=np.zeros((len(bk),3));now=summary(data,ts,bk,bs);initial=now.copy()
    test=data[np.argmax([q.evaluate(np.zeros(3))['ball_focal'] for q in data])].check()
    hist=[];trust=.008
    for it in range(9):
        d,pr=improve(data,ts,bk,bs,trust)
        if d is None:trust*=.64;continue
        moved=False
        for alpha in (1.,.5,.25,.125,.0625):
            b=bs+alpha*d;v=summary(data,ts,bk,b)
            if v['ball_focal']<now['ball_focal']-2e-7 and v['metric']<.279:
                hist.append([it,alpha,float(pr),v]);now=v;bs=b;moved=True;print('accepted true conformal curvature correction',hist[-1],flush=True);break
        if not moved:trust*=.64
        np.savez_compressed(o/'global-conformal-correction-of-the-full-torus.npz',times=bk,coeff=bs)
    del data
    gr=(E.grid(119,131,.245),E.grid(147,157,.303),E.grid(49,57,.283))
    hts=np.unique(np.r_[audit[:,0],bk,(bk[:-1]+bk[1:])/2]);A0=None;rows=[]
    for t in hts:
        d,A0=build(t,gr,w,C,K,g,base,c,k,A0);q=d.evaluate(weights(t,bk)@bs);rows.append([t,q['focal'],q['ball_focal'],q['metric'],q['scale']])
        if t==0:first=q['marks']
        if t==1:motion=[signed_witness(first,q['marks'],sg)['lower']/2.66478 for sg in (1,-1)]
    a=np.array(rows);report=dict(initial=initial,work=now,accepted=hist,point_pair_and_derivative_errors=test,
            independent_times=len(hts),independent_max=a[:,1:4].max(0).tolist(),worst_times=a[a[:,1:4].argmax(0),0].tolist(),
            signed=motion,max_control_norm=float(max(norm(bs))),all_rows=rows)
    print('independent physical Mobius correction at unchanged true periods', {k:v for k,v in report.items() if k not in ('all_rows','accepted')},'steps',len(hist),flush=True)
    (o/'true-conformal-curvature-correction-on-the-entire-physical-time-interpolation.json').write_text(json.dumps(report,default=lambda v:v.item()))
if __name__=='__main__':main()
