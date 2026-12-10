"""Fit a local cubic disk chart to actual harmonic coordinates, then enclose its Jacobian on the whole disk."""
import hashlib,json,sys,math
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,vstack,kron,eye,diags
from scipy.sparse.linalg import lsqr
from flint import arb,ctx
from r940_optimize_the_eight_free_physical_ridge_centers_and_positive_disk_clock_on_the_attained_flux_closed_cap import mapped_gram
from r940_locate_two_complete_marked_spatial_meshes_on_the_corrected_positive_chiral_cap_by_primal_and_dual_ray_witnesses import fem
def cub(t):
    return np.stack(((1-t)**3,4-6*t*t+3*t**3,1+3*t+3*t*t-3*t**3,t**3),axis=1)/6
def mat(Q,m):
    xx=(Q+1)*m/2;k=np.clip(np.floor(xx).astype(int),0,m-1);u,v=map(cub,(xx-k).T);n=len(Q);ind=((k[:,0,None]+np.arange(4))[:,:,None]*(m+3)+(k[:,1,None]+np.arange(4))[:,None,:]).reshape(n,16)
    val=((1-np.sum(Q*Q,axis=1))[:,None,None]*u[:,:,None]*v[:,None,:]).reshape(-1)
    return coo_matrix((val,(np.repeat(np.arange(n),16),ind.ravel())),shape=(n,(m+3)**2)).tocsr()
def half(B,axis):
    a=np.swapaxes(B,0,axis);s=(a[:-1]+a[1:])*.5;b=(s[:-1]+s[1:])*.5;c=(b[0]+b[1])*.5
    return tuple(np.swapaxes(q,0,axis) for q in (np.stack([a[0],s[0],b[0],c]),np.stack([c,b[1],s[2],a[3]])))
def ai(x):
    a,b=float(x).as_integer_ratio();return arb(a)/b
def interval(a,b):
    a,b=ai(a),ai(b);return arb((a+b)/2,((b-a)/2).upper())
def prove(C,m):
    T=np.array([[1.,4,1,0],[0,4,2,0],[0,2,4,0],[0,1,4,1]])/6
    err=float(1e-11*(1+abs(C).max()));lower=1e4;cnt=0;depth=0;vis=0;bad=[]
    for ix in range(m):
        for iy in range(m):
            B=np.einsum('ai,bj,ijc->abc',T,T,C[ix:ix+4,iy:iy+4]);todo=[(ix,iy,m,B,0)]
            while todo:
                i,j,k,b,d=todo.pop();vis+=1;h=2/k;x0=-1+i*h;y0=-1+j*h;x1=x0+h;y1=y0+h
                dist=lambda a,b:0. if a<=0<=b else min(abs(a),abs(b))
                if dist(x0,x1)**2+dist(y0,y1)**2>1+1e-13:continue
                x=interval(x0,x1);y=interval(y0,y1);w=1-x*x-y*y;M=[]
                for comp in range(2):
                    B0=b[:,:,comp];v=interval(float(B0.min())-err,float(B0.max())+err);r=[]
                    for z,axe in [(x,0),(y,1)]:
                        dv=3/h*np.diff(B0,axis=axe);fudge=8*err/h+1e-11
                        dd=interval(float(dv.min())-fudge,float(dv.max())+fudge);r.append(int(comp==axe)-2*z*v+w*dd)
                    M.append(r)
                det=M[0][0]*M[1][1]-M[0][1]*M[1][0]
                if det>0:
                    lower=min(lower,np.nextafter(float(det.lower()),-np.inf));cnt+=1;depth=max(d,depth);continue
                if d>=11 or det<0:
                    bad.append([i,j,k,float(det.lower()),float(det.upper())]);return dict(passed=False,visits=vis,bad=bad)
                for dx,aa in enumerate(half(b,0)):
                    for dy,bb in enumerate(half(aa,1)):todo.append((2*i+dx,2*j+dy,2*k,bb,d+1))
    return dict(passed=True,certified=cnt,visits=vis,depth=depth,minimum=lower)
def main():
    ctx.prec=128;cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    base=next(root.rglob('actual-optimized-eight-center-ridge-and-composed-positive-clock.npz'));assert hashlib.sha256(base.read_bytes()).hexdigest()==cfg['source']
    charts=[]
    for n in [128,64]:
        z=np.load(next(root.rglob(f'actual-free-ridge-and-material-{n}.npz')));X,Q,F=z['X'],z['Q'],z['F'];U=z['harmonic'];charts.append((X,Q,F,U))
    X,Q,F,U=charts[0];count=len(Q);rhs=U-Q;bank=[];fits={}
    for m in cfg['counts']:
        A=mat(Q,m);n=m+3;d=diags([1,-2,1],[0,1,2],shape=(n-2,n)).tocsr();L=vstack((kron(d,eye(n)),kron(eye(n),d))).tocsr()
        for penalty in cfg['regularization']:
            T=vstack((A,penalty*L,.0001*eye(n*n))).tocsr();b=np.vstack((rhs,np.zeros((T.shape[0]-count,2))))
            C=np.column_stack([lsqr(T,v,atol=2e-9,btol=2e-9,iter_lim=1500)[0] for v in b.T]).reshape(n,n,2)
            for alpha in [1,.95,.8,.6]:
                cc=alpha*C;fit=[]
                for x,q,f,u in charts:
                    qi=q+mat(q,m)@cc.reshape(-1,2);fit.append(mapped_gram(x,f,qi))
                fits[m,penalty,alpha]=cc
                if all(a['valid'] for a in fit):bank.append((max(v['score'] for v in fit),m,penalty,alpha,fit))
    best=None;attempts=[]
    for score,m,p,alpha,fit in sorted(bank,key=lambda a:a[0]):
        C=fits[m,p,alpha];proof=prove(C,m);attempts.append(dict(m=m,penalty=p,alpha=alpha,score=score,proof=proof))
        if proof['passed']:
            best=(C,m,p,alpha,fit,proof);break
    if best is None:
        C=np.zeros((11,11,2));m=8;p=0;alpha=0;fit=[mapped_gram(x,f,q) for x,q,f,u in charts];proof=prove(C,m)
    else:C,m,p,alpha,fit,proof=best
    f=out/'actual-positive-local-cubic-correction-of-the-ridge-disk-harmonic-chart.npz';np.savez_compressed(f,controls=C,cell_count=m,parent=cfg['source'])
    report=dict(member=hashlib.sha256(f.read_bytes()).hexdigest(),used=m,penalty=p,alpha=alpha,proof=proof,fit=fit,attempts=len(attempts),trials=len(fits))
    print(json.dumps(report),flush=True);(out/'all-cubic-clock-prices.json').write_text(json.dumps(attempts));(out/'directed-positive-cubic-clock.json').write_text(json.dumps(report))
if __name__=='__main__':main()
