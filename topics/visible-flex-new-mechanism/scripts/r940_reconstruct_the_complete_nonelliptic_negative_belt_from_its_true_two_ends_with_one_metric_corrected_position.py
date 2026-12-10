"""One explicit C2 position uses the resolved beta terminal and the analytic waist. Interior Cartesian variables preserve both complete endpoint jets and are determined by the three metric equations."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline,make_interp_spline
from scipy.special import betaln,betainc
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix,kron,hstack,vstack,diags
from scipy.sparse.linalg import spsolve
from numpy.polynomial import Polynomial as Poly
from r940_fill_all_angles_of_the_stronger_elliptic_cap_from_both_physical_meridians_and_the_complete_terminal_two_jet import sym

def waist(t,a,b,c):
    s=np.sin(t);v=np.cos(t);ea=np.exp(betaln(a,b+.5)-betaln(a,b));eb=np.exp(betaln(a+.5,b)-betaln(a,b))
    d=.8845/(ea+eb-1);rho=c+d*betainc(a,b,s*s)
    dr=2*d*np.exp(-betaln(a,b))*s**(2*a-1)*v**(2*b-1)
    ddr=2*d*np.exp(-betaln(a,b))*((2*a-1)*s**(2*a-2)*v**(2*b)-(2*b-1)*s**(2*a)*v**(2*b-2))
    z=np.zeros_like(v);T=np.stack((-s,v,z),1);N=np.stack((v,s,z),1)
    X=np.stack((v*rho+d*np.sign(v)*ea*betainc(b+.5,a,v*v),s*rho-d*np.sign(s)*eb*betainc(a+.5,b,s*s),z),1)
    G=np.stack((X,rho[:,None]*T,dr[:,None]*T-rho[:,None]*N))
    R=np.stack((rho[:,None]*N,dr[:,None]*N+rho[:,None]*T,(ddr-rho)[:,None]*N+2*dr[:,None]*T))
    return G,R,rho
class Belt:
    def __init__(self,src):
        self.c=src['waist'];e,mu,L,p,_=src['parameters'];self.h=e*L;self.mu=mu;self.p=int(p);K=mu*(L**p-1);Y=src['world'];n=len(Y);self.t=2*np.pi*np.arange(n+1)/n
        self.co=[make_interp_spline(self.t,np.vstack((z,z[:1])),k=7,bc_type='periodic') for z in (sym(Y[:,2:5]),sym(Y[:,8:11]),sym(-((K+Y[:,1]**2)/Y[:,0])[:,None]*Y[:,11:14]))]
        self.metric=solve_ivp(lambda s,y:[self.h*y[1],-self.h*mu*((L*s)**p-1)*y[0]],(0,1),[1,0],rtol=5e-14,atol=5e-15,dense_output=True,method='DOP853').sol
    def data(self,s,t):
        X,R,rho=waist(t,*self.c);h=self.h;p=self.p
        F,V,A=[np.stack([co(t,j) for j in range(3)]) for co in self.co]
        W=np.zeros_like(X);W[0,:,2]=1;A0=self.mu*R
        P=Poly([0,1]);S=P**3*(10-15*P+6*P**2);q=1-P;D=-(q-6*q**3+8*q**4-3*q**5)
        Z0=X+h*W+.5*h*h*A0+h*h*(A-A0)/((p+1)*(p+2));V0=h*W+h*h*A0+h*h*(A-A0)/(p+1)
        summands=[(Poly([1]),X),(h*P,W),(.5*h*h*P**2,A0),(h*h*P**(p+2)/((p+1)*(p+2)),A-A0),(S,F-Z0),(D,h*V-V0)]
        J=np.stack([sum(poly.deriv(k)(s)[:,None,None]*field[j][None] for poly,field in summands).reshape(-1,3) for k,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]])
        return J,np.repeat(self.metric(s)[0],len(t))*np.tile(rho,len(s))
def mats(s,t,nc,nr):
    B=BSpline.basis_element(np.arange(7),extrapolate=False);x=t*nc/(2*np.pi);v=x-np.floor(x);i=np.floor(x).astype(int);e=np.arange(6);col=(i[:,None]-e[None,:])%nc;ix=np.broadcast_to(np.arange(len(t))[:,None],col.shape);M=[]
    for j in range(3):M.append(csr_matrix((B(v[:,None]+e[None,:],j).ravel()*(nc/(2*np.pi))**j,(ix.ravel(),col.ravel())),shape=(len(t),nc)))
    P=Poly([0,1]);win=(4*P*(1-P))**3
    from math import comb
    ks=[win*comb(nr-1,j)*P**j*(1-P)**(nr-1-j) for j in range(nr)]
    R=[csr_matrix(np.stack([k.deriv(j)(s) for k in ks],1)) for j in range(3)]
    return [kron(R[i],M[j],format='csr') for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
def prices(J,h,js,rad):
    X,Xs,Xt,Xss,Xst,Xtt=J;v=Xs/h;t=Xt/js[:,None];dot=lambda x,y:np.sum(x*y,axis=1)
    a=dot(v,v);b=dot(v,t);c=dot(t,t);dis=np.hypot(a-c,2*b);res=np.array([a-1,b,c-1]);err=.5*(np.abs(a+c-2)+dis)
    N=np.cross(t,v);N/=np.linalg.norm(N,axis=1)[:,None]
    aa=-dot(N,Xss)/h**2;bb=-dot(N,Xst)/(h*js);cc=-dot(N,Xtt)/js**2;det=a*c-b*b;tr=(c*aa-2*b*bb+a*cc)/det;kg=(aa*cc-bb*bb)/det;k=.5*(abs(tr)+np.sqrt(np.maximum(0,tr**2-4*kg)))
    return dict(gram=float(err.max()),rms=float(np.sqrt(np.mean(err**2))),max_k=float(k.max()),focal=float(rad*k.max()),support=float(dot(X,N).min()),D=float(2*np.linalg.norm(X,axis=1).max()),minimum_immersion=float(det.min()),K=[float(kg.min()),float(kg.max())]),(v,t,res)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=next(f for f in Path(sys.argv[2]).rglob('*.npz') if hashlib.sha256(f.read_bytes()).hexdigest()==cfg['member']);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);W=Belt(np.load(src));nc,nr=cfg['controls'];D=None;rows=[]
    for n,ns,iterations,off in cfg['grids']:
        s=np.r_[0,(np.arange(ns-1)+.5)/(ns-1),1];t=(np.arange(n)+off)*2*np.pi/n;J,js=W.data(s,t);B=mats(s,t,nc,nr)
        if D is None:D=np.zeros((B[0].shape[1],3))
        def eval(d):return np.stack([x+m@d for x,m in zip(J,B)])
        def metrics(d):return prices(eval(d),W.h,js,cfg['reach'])
        rep,detail=metrics(D);hist=[rep]
        for it in range(iterations):
            v,tan,res=detail;R=B[1]/W.h;T=B[2].multiply(1/js[:,None]).tocsr()
            mat=vstack([hstack([R.multiply(2*v[:,j,None]) for j in range(3)]),hstack([R.multiply(tan[:,j,None])+T.multiply(v[:,j,None]) for j in range(3)]),hstack([T.multiply(2*tan[:,j,None]) for j in range(3)])],format='csr')
            er=np.max(np.abs(res),axis=0);w=np.tile(np.sqrt(.15+(er/max(er.max(),1e-12))**2),3);m=mat.multiply(w[:,None]).tocsr();a=(m.T@m).tocsc();scale=a.diagonal()
            direction=spsolve(a+diags(np.maximum(1e-9,scale*2e-8)),-m.T@(res.ravel()*w)).reshape(3,-1).T
            loss=lambda q:q['gram']+q['rms']+4*max(0,q['focal']-.985)+3*max(0,q['D']-2.94)+3*max(0,cfg['reach']-.0005-q['support'])
            ok=False;tr=[]
            for alpha in [1,.5,.25,.125,.0625,.03125,.015625]:
                trial=D+alpha*direction;q,aa=metrics(trial);tr.append([alpha,q['gram'],q['focal']])
                if loss(q)<loss(rep)-1e-12:
                    D,rep,detail=trial,q,aa;ok=True;break
            hist.append(dict(**rep,accepted=ok,trials=tr))
            if not ok:break
        row=dict(grid=[n,ns,off],history=hist);rows.append(row);print(json.dumps(row),flush=True);np.savez_compressed(out/'one-position-beta-waist-and-resolved-terminal-belt.npz',coefficients=D,controls=[nc,nr],parent=cfg['member'])
    (out/'registered-physical-belt-surfaces.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
