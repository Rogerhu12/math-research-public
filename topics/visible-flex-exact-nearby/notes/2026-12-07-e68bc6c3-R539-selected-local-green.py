"""Selected inverse of the bordered finite radial design in several physical norms.

The symmetric embedding has bottom-right inverse -J^{-1} R J^{-T}. Do not
infer a continuum enclosure from these floating-point local Green prices.
"""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

def load_system(here):
    name='2026-12-06-e68bc6c3-R487-low-schur-select-directions.py'
    spec=importlib.util.spec_from_file_location('original_bordered_system',here/name)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.system

def diagonal_strip(A,count,e,offset=0):
    i=np.arange(count-abs(offset))[:,None,None]+max(0,-offset)
    j=i+offset
    ri=i*e+np.arange(e)[None,:,None];cj=j*e+np.arange(e)[None,None,:]
    r,c=np.broadcast_arrays(ri,cj)
    return np.asarray(A[r.ravel(),c.ravel()]).reshape(count-abs(offset),e,e)

def weak_body_gram(grid,w,e):
    h=np.diff(grid);C=(w[:-1]**4+w[1:]**4)*h/2
    weight=np.where(np.arange(e),.5,1.)
    diag=np.zeros((len(grid),e))
    diag[:-1]+=C[:,None]*weight[None,:]/3
    diag[1:]+=C[:,None]*weight[None,:]/3
    off=C[:,None]*weight[None,:]/6
    return sparse.block_diag([sparse.diags([diag.ravel(),off.ravel(),off.ravel()],[0,e,-e],format='csc'),
                              sparse.csc_matrix((2,2))],format='csc')

def selected(J,Gram,n,e):
    dim=2*e;end=n*e;N=2*J.shape[0]
    # Per node use (adjoint field equations, primal unknowns); four globals last.
    X=np.zeros((n-1,dim,dim));Y=np.zeros((n,dim,4));Dinv=np.zeros((n,dim,dim))
    loc=[];near=[]
    for k in [0,1]:
        j=diagonal_strip(J,n,e,k);jt=diagonal_strip(J,n,e,-k).transpose(0,2,1)
        g=diagonal_strip(Gram,n,e,k)
        buf=np.zeros_like(Dinv[:n-k]);buf[:,:e,:e]=g;buf[:,:e,e:]=j;buf[:,e:,:e]=jt
        (near if k else loc).append(buf)
    S=loc[0];cross=near[0]
    U=np.zeros((n,dim,4))
    U[:,:e,:2]=Gram[:end,end:].toarray().reshape(n,e,2)
    U[:,:e,2:]=J[:end,end:].toarray().reshape(n,e,2)
    U[:,e:,:2]=J[end:,:end].T.toarray().reshape(n,e,2)
    border=np.zeros((4,4));border[:2,:2]=Gram[end:,end:].toarray()
    border[:2,2:]=J[end:,end:].toarray();border[2:,:2]=border[:2,2:].T
    for i in range(n):
        Dinv[i]=np.linalg.inv((S[i]+S[i].T)/2)
        Y[i]=Dinv[i]@U[i];border-=U[i].T@Y[i]
        if i+1<n:
            X[i]=Dinv[i]@cross[i]
            S[i+1]-=cross[i].T@X[i];U[i+1]-=cross[i].T@Y[i]
    zb=np.linalg.inv((border+border.T)/2)
    zi=bi=None;local=np.zeros((n,e,e));slope=np.zeros((n-1,e,e));negative=0.
    for i in range(n-1,-1,-1):
        c=Dinv[i]+Y[i]@zb@Y[i].T
        b=-Y[i]@zb
        if i+1<n:
            off=-X[i]@zi-Y[i]@bi.T
            mix=X[i]@bi@Y[i].T
            c+=X[i]@zi@X[i].T+mix+mix.T
            b-=X[i]@bi
            slope[i]=-(c[e:,e:]+zi[e:,e:]-off[e:,e:]-off[e:,e:].T)
        c=(c+c.T)/2;local[i]=-c[e:,e:];zi,bi=c,b
    return local,slope,-zb[2:,2:]

def check(m,path,hd,raw,geom):
    J,L,_,_,_,grid=load_system(Path(__file__).parent)(hd,raw,m)
    e=m+1;n=len(grid);w=geom[:,0];h=np.diff(grid)
    sd=np.sqrt(np.where(np.arange(e),.5,1.)*np.sqrt(1+9*np.arange(e)**2))
    lu=splu(J,permc_spec='COLAMD')
    rows=[]
    for label,R in [('full H1 dual',L@L.T),('w2 L2 body',weak_body_gram(grid,w,e))]:
        v,delta,border=selected(J,R,n,e)
        # Direct transposed solve and independent R quadratic for unit moment tests.
        checks=[]
        for i in (0,n//7,n//2,n-2):
            for typ in (0,1):
                k=m if i==0 else min(3,m)
                z=np.zeros(J.shape[0]);z[i*e+k]=1
                expect=v[i,k,k]
                if typ:
                    z[(i+1)*e+k]=-1;expect=delta[i,k,k]
                test=lu.solve(z,trans='T')
                exact=float(test@(R@test))
                rel=abs(expect-exact)/max(abs(exact),1e-20);checks.append(rel)
        if max(checks)>.10: raise ArithmeticError('unstable selected covariance '+label+': '+str(checks))
        p=np.sqrt(np.maximum(np.diagonal(delta,axis1=1,axis2=2),0))/h[:,None]
        vv=np.sqrt(np.maximum(np.diagonal(v,axis1=1,axis2=2),0))
        wmin=np.minimum(w[:-1],w[1:]);mode=3*np.arange(e)
        values=np.stack([vv[:-1].sum(axis=1),p.sum(axis=1)/wmin,
                         (vv[:-1]@mode)/wmin,(p@mode)/wmin**2,(vv[:-1]@(mode**2))/wmin**2,
                         p.sum(axis=1)/wmin**2],axis=1)
        masks=[np.ones(n-1,bool),wmin<.1,(wmin>=.1)&(wmin<.3),wmin>=.3,
               (grid[:-1]>4.67)&(grid[:-1]<6.231)]
        rows.append(dict(source=label,maxRelativeValidation=max(checks),relativeChecks=checks,
                       costs=[values[ix].max(axis=0).tolist() for ix in masks],
                       border=np.sqrt(np.maximum(np.diag(border),0)).tolist()))
    return dict(m=m,nodeCount=n,rows=rows)

def main(path):
    header=json.loads((path/'directional-head.json').read_text())
    g=np.array(header['grid']);raw=np.memmap(path/'directional-head.bin',dtype='<f8',mode='r',shape=(len(g)-1,3,9,15))
    geom=np.fromfile(path/'geometry.bin',dtype='<f8').reshape(len(g),2)
    out=dict(status='Floating-point selected Green norms of the R512 finite element design',state=header['state'],
      coefficientHash=header['coefficientHash'],componentOrder=['v','p/w','vtheta/w','ptheta/w2','vthetatheta/w2','p/w2'],
      regions=['all','w<.1','.1<=w<.3','w>=.3','negative center'],rows=[])
    for m in (3,7):
        row=check(m,path,header,raw,geom);out['rows'].append(row)
        print('SELECTED_LOCAL_GREEN '+json.dumps(row,separators=(',',':')),flush=True)
    (path/'selected-local-green.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main(Path(sys.argv[1]))
