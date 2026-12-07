"""Banded finite selection at a new angular cutoff. The continuum error is separate."""
from pathlib import Path
import json
import sys
import hashlib
import numpy as np
from scipy.linalg import get_lapack_funcs
from scipy.sparse.linalg import LinearOperator, svds

def model(folder,m):
    head=json.loads((folder/'directional-head.json').read_text())
    tau=np.asarray(head['grid'])
    assert m==head['m'] and len(tau)==19602
    with (folder/'directional-head.bin').open('rb') as f:
        digest=hashlib.file_digest(f,'sha256').hexdigest()
    if digest!=head['coefficientHash']:raise ValueError('finite coefficient digest')
    h=np.diff(tau)
    e=m+1
    nt=tau.size
    n=nt*e
    bandwidth=2*e-1
    tab=np.memmap(folder/'directional-head.bin',dtype='<f8',mode='r',shape=(nt-1,3,9,2*head['m']+1))
    ab=np.zeros((3*bandwidth+1,n),order='F')
    pre=2*bandwidth
    jj=np.arange(e);ii,j=jj[:,None],jj[None,:]
    ij=9*ii*j;sumij=ii+j;diffij=np.abs(ii-j)
    sources=np.zeros((nt,e,2))
    for k0 in range(0,nt-1,128):
        k1=min(k0+128,nt-1); sl=slice(k0,k1); hr=h[sl,None,None]; v=tab[sl]
        def row(power,ch,sine=False):
            w=v[:,power,ch]
            if sine:return -1.5*j*(w[:,sumij]+np.sign(j-ii)*w[:,diffij])
            return .5*(w[:,sumij]+w[:,diffij])
        kinetic=row(0,0)/hr
        total=row(0,1,True);br=row(1,1,True);bl=total-br
        P=[row(k,3)+.5*ij*(v[:,k,2][:,diffij]-v[:,k,2][:,sumij]) for k in range(3)]
        ll=-kinetic+bl+bl.transpose(0,2,1)-hr*(P[0]-2*P[1]+P[2])
        rr=-kinetic-br-br.transpose(0,2,1)-hr*P[2]
        lr=kinetic+br-bl.transpose(0,2,1)-hr*(P[1]-P[2])
        cols=np.arange(k0,k1)*e
        for i in range(e):
            for j_ in range(e):
                c=cols+j_; off=pre+i-j_
                ab[off,c]+=ll[:,i,j_]
                ab[off,c+e]+=rr[:,i,j_]
                ab[off-e,c+e]+=lr[:,i,j_]
                ab[off+e,c]+=lr[:,j_,i]
        for k,(flux,body) in enumerate([(4,5),(-1,6)]):
            a=v[:,0,flux,:e] if flux>=0 else 0
            sources[k0:k1,:,k]+=hr[:,:,0]*(v[:,0,body,:e]-v[:,1,body,:e])-a
            sources[k0+1:k1+1,:,k]+=hr[:,:,0]*v[:,1,body,:e]+a
    capRates=[]
    for side,port in enumerate(head['ports']):
        p=np.asarray(port['p']);v=np.asarray(port['v']);cp=np.asarray(port['J'])
        q=np.arange(v.size)[None,:]; d=np.abs(ii-q);ss=ii+q;sr=np.asarray(port['radial']); sm=np.asarray(port['mixed'])
        D=.5*(sr[d]+sr[ss]); mixed=-1.5*q*(sm[ss]+np.sign(q-ii)*sm[d])
        sign=1 if side else -1; loc=nt-1 if side else 0
        cap=sign*(D@cp[:,:e]+mixed[:,:e]); rate=np.diag(cap)[1:]/(1.5*jj[1:])
        capRates.append([float(rate.min()),float(rate.max())])
        if np.max(np.abs(rate-(.143429934 if side else .225620999)))>.002:raise ValueError('cap normalization')
        for i in range(e):
            for jj_ in range(e):ab[pre+i-jj_,loc*e+jj_]+=cap[i,jj_]
        sources[loc,:,0]+=sign*D@(2*port['mass']*(p-cp@v))
    forms=np.zeros((n,2))
    forms[0,0]=1;forms[-e,0]=-1
    forms[head['anchor']*e+1:(head['anchor']+1)*e,1]=(1-.43**2)*jj[1:]*.43**(jj[1:]-1)
    columns=sources.reshape(n,2).copy();columns[:,0]/=16
    main=np.zeros((nt,e));w=np.where(jj,.5,1);mass=h[:,None]*(1+9*jj**2)*w[None,:];k=w[None,:]/h[:,None]
    main[:-1]=k+mass/3;main[1:]+=k+mass/3
    off=-k+mass/6;dl=np.empty_like(main);sl=np.empty_like(off)
    dl[0]=np.sqrt(main[0])
    for t in range(nt-1):
        sl[t]=off[t]/dl[t];dl[t+1]=np.sqrt(main[t+1]-sl[t]**2)
    def L(x,transpose=False):
        z=x[:n].reshape(nt,e)
        t=dl*z
        if transpose:t[:-1]+=sl*z[1:]
        else:t[1:]+=sl*z[:-1]
        return np.r_[t.ravel(),x[n:]]
    # The core alone has the exact (or nearly exact) gauge null direction.
    # Stabilize it by two rank-one terms which vanish on the bordered equations.
    # Use the two natural columns; add point covectors at fixed local rows
    # only to the core diagonal, then retain these same two arbitrary scalar
    # variables in the exact four-by-four Woodbury system.
    R=np.zeros((n,2)); ids=[0,head['anchor']*e+1]
    for j_,i in enumerate(ids):
        R[i,j_]=1;ab[pre,i]+=1
    gbtrf,gbtrs=get_lapack_funcs(('gbtrf','gbtrs'),(ab,))
    lu,piv,info=gbtrf(ab,bandwidth,bandwidth,overwrite_ab=True)
    if info:raise ValueError(('band factorization',info))
    def band(x,tr):
        b=np.array(x,dtype=float,order='F',copy=True)
        z,info=gbtrs(lu,bandwidth,bandwidth,b,piv,trans=int(tr),overwrite_b=True)
        if info:raise ValueError(('band triangular',info))
        return z
    def build(tr):
        f=columns if not tr else forms
        g=forms if not tr else columns
        B=np.asfortranarray(np.c_[f,-R])
        E=np.asfortranarray(np.c_[g,R])
        Y=band(B,tr)
        S=E.T@Y;S[2:,2:]+=np.eye(2)
        def solve(y):
            h=L(np.asarray(y).ravel())
            x=band(h[:n],tr).ravel()
            rhs=E.T@x;rhs[:2]-=h[n:]
            u=np.linalg.solve(S,rhs)
            return L(np.r_[x-Y@u,u[:2]],True)
        return solve,S
    right,S=build(False);left,Sstar=build(True)
    return right,left,(n+2),capRates,S,Sstar

def main():
    folder=Path(sys.argv[1]);m=int(sys.argv[2]);count=int(sys.argv[3]) if len(sys.argv)>3 else 6
    right,left,n,caps,S,St=model(folder,m)
    v=np.random.default_rng(556562).normal(size=(2,n))
    adjoint=float(abs(np.dot(v[1],right(v[0]))-np.dot(left(v[1]),v[0]))/np.linalg.norm(v[0])/np.linalg.norm(v[1]))
    A=LinearOperator((n,n),matvec=right,rmatvec=left,dtype=float)
    u,s,vh=svds(A,k=count,which='LM',ncv=2*count+8,tol=3e-9,v0=np.linspace(-.85,1.,n))
    idx=np.argsort(s)[::-1];u=u[:,idx];s=s[idx];v=vh[idx].T
    residual=[]
    for j in range(len(s)):
        residual.append([float(np.linalg.norm(right(v[:,j])-s[j]*u[:,j])/s[j]),float(np.linalg.norm(left(u[:,j])-s[j]*v[:,j])/s[j])])
    source=json.loads((folder/'directional-head.json').read_text())
    answer=dict(inputState=source['state'],inputClock=source['clock'],coefficientHash=source['coefficientHash'],m=m,finiteDimension=n,nominalSingular=(1/s).tolist(),normalizedInverseResidual=residual,
                polarRates=caps,adjointBilinearDifference=adjoint,
                smallWoodburySingular=np.linalg.svd(S,compute_uv=False).tolist(),smallWoodburyAdjointSingular=np.linalg.svd(St,compute_uv=False).tolist(),
                angularConcentrationRight=[(u[:-2,j].reshape(-1,m+1)**2).sum(0).tolist() for j in range(count)],
                parametersRight=u[-2:,:].T.tolist())
    (folder/f'm{m}-finite.json').write_text(json.dumps(answer,indent=2))
    print(json.dumps(answer),flush=True)
if __name__=='__main__':main()
