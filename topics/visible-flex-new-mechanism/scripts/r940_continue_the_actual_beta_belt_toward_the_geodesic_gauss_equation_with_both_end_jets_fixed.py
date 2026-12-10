"""Reprice the saved two-ended belt. Couple the full metric to its single-position geodesic acceleration and signed Gauss equation. Elevate both tensor bases without changing their incoming surface."""
import hashlib,json,sys
from math import comb
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack,diags
from scipy.sparse.linalg import spsolve
from r940_reconstruct_the_complete_nonelliptic_negative_belt_from_its_true_two_ends_with_one_metric_corrected_position import Belt,mats,prices

def elevate(co,old,new):
    nc,nr=old;nn,ns=new;assert nn in [nc,2*nc] and ns>=nr
    a=co.reshape(nr,nc,3);c=np.zeros((ns,nc,3))
    for i in range(ns):
        for j in range(max(0,i-ns+nr),min(i,nr-1)+1):
            c[i]+=comb(nr-1,j)*comb(ns-nr,i-j)/comb(ns-1,i)*a[j]
    if nn==nc:return c.reshape(-1,3)
    b=np.zeros((ns,nn,3));idx=2*np.arange(nc)
    for k in range(7):b[:,(idx+k)%nn]+=comb(6,k)/32*c
    return b.reshape(-1,3)
def gauss(J,h,js,K):
    U=J[1]/h;T=J[2]/js[:,None];V=np.cross(T,U);N=V/np.linalg.norm(V,axis=1)[:,None];dot=lambda a,b:np.sum(a*b,axis=1)
    g00=dot(U,U);g01=dot(U,T);g11=dot(T,T);det=g00*g11-g01*g01
    vu=(g11[:,None]*U-g01[:,None]*T)/det[:,None];vt=(g00[:,None]*T-g01[:,None]*U)/det[:,None]
    A=J[3]/h**2;B=J[4]/(h*js[:,None]);C=J[5]/js[:,None]**2;b=dot(B,N);c=dot(C,N)
    if np.max(c)>=-.01:raise ValueError('zero principal angular section')
    q=(K+b*b)/c;res=A-q[:,None]*N;power=(2*b[:,None]*B-q[:,None]*C)/c[:,None]
    return res,(N,vu,vt,b,c,q,power)
def jac(B,h,js,vt,resG,bundle):
    v,t,_=vt;R=B[1].multiply(1/h);T=B[2].multiply(1/js[:,None]);A=B[3].multiply(1/h**2);D=B[4].multiply(1/(h*js[:,None]));C=B[5].multiply(1/js[:,None]**2)
    gm=[hstack([R.multiply(2*v[:,j,None]) for j in range(3)]),hstack([R.multiply(t[:,j,None])+T.multiply(v[:,j,None]) for j in range(3)]),hstack([T.multiply(2*t[:,j,None]) for j in range(3)])]
    N,vu,ve,b,c,q,power=bundle;L=[]
    pu=np.sum(power*vu,axis=1);pt=np.sum(power*ve,axis=1)
    for a in range(3):
        cols=[]
        for j in range(3):
            # R_a=A_a-qN_a, delta N=-vu(N.delta U)-ve(N.delta T).
            x=(q*vu[:,a]+N[:,a]*pu)*N[:,j];y=(q*ve[:,a]+N[:,a]*pt)*N[:,j]
            h0=N[:,a]*N[:,j]/c
            cols.append(R.multiply(x[:,None])+T.multiply(y[:,None])+D.multiply((-2*b*h0)[:,None])+C.multiply((q*h0)[:,None])+(A if a==j else csr_matrix(A.shape)))
        L.append(hstack(cols))
    return vstack(gm,format='csr'),vstack(L,format='csr')
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    files={hashlib.sha256(f.read_bytes()).hexdigest():f for f in inp.rglob('*.npz')};src=np.load(files[cfg['parent']]);parent=np.load(next(f for f in files.values() if f.name==cfg.get('previous','one-position-beta-waist-and-resolved-terminal-belt.npz')));W=Belt(src);old=parent['controls'];nc,nr=cfg['controls'];co=elevate(parent['coefficients'],old,[nc,nr]);rows=[];extent=src['parameters'][2]
    for n,ns,nsteps,off in cfg['grids']:
        s=np.r_[0,(np.arange(ns-1)+.5)/(ns-1),1];t=(np.arange(n)+off)*2*np.pi/n;base,js=W.data(s,t);B=mats(s,t,nc,nr);K=np.repeat(W.mu*((s*extent)**W.p-1),n)
        def evaluate(z):
            J=np.stack([x+m@z for x,m in zip(base,B)]);rep,detail=prices(J,W.h,js,cfg['r']);r,aux=gauss(J,W.h,js,K);rep.update(position_Gauss=float(abs(r).max()),Gauss_rms=float(np.sqrt((r*r).mean())))
            return rep,detail,r,aux
        rep,detail,res,aux=evaluate(co);hist=[rep];cost=lambda v:v['gram']+v['rms']+.018*(v['position_Gauss']+v['Gauss_rms'])+4*max(0,v['focal']-.986)
        for it in range(nsteps):
            G,L=jac(B,W.h,js,detail,res,aux);v=detail[2];imp=.5+np.max(abs(v),axis=0)/max(abs(v).max(),1e-13);mg=G.multiply(np.tile(imp,3)[:,None]);wr=.025
            A=vstack([mg,wr*L],format='csr');b=np.r_[(v*imp[None,:]).ravel(),wr*res.T.ravel()];M=(A.T@A).tocsc()
            dx=spsolve(M+diags(np.maximum(1e-12,M.diagonal()*3e-10)),-A.T@b).reshape(3,-1).T;accepted=False;tr=[]
            for step in [1,.5,.25,.125,.0625,.03125,.015625]:
                z=co+step*dx
                try:zrep,zdetail,zr,za=evaluate(z)
                except ValueError:continue
                tr.append([step,zrep['gram'],zrep['focal'],zrep['position_Gauss']])
                if cost(zrep)<cost(rep)-1e-11:
                    co,rep,detail,res,aux=z,zrep,zdetail,zr,za;accepted=True;break
            hist.append(dict(**rep,accepted=accepted,trials=tr))
            if not accepted:break
        row=dict(grid=[n,ns,off],history=hist);rows.append(row);print(json.dumps(row),flush=True);np.savez_compressed(out/'gauss-corrected-beta-belt-with-fixed-two-ended-jets.npz',coefficients=co,controls=[nc,nr],parent=cfg['parent'])
        (out/'reconstructed-position-and-Gauss-belt-prices.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
