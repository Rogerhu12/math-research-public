"""Static cap-to-middle degeneracies and the quadratic and projected cubic closure charges of the same finite spatial operator."""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import eig,svd,qr
from scipy.sparse import lil_matrix,csc_matrix,bmat
from scipy.sparse.linalg import splu
from scipy.integrate import cumulative_trapezoid
import tube as F
R=F.RC;delta=F.DC;nu0=0
def kd(x,beta):
    l=F.B*beta+F.DEL;return F.smooth(x/F.DEL)*F.smooth((l-x)/F.DEL)/F.B
def cumulative_angle(x,beta):
    l=F.B*beta+F.DEL;return np.where(x<=l/2,F.DEL/F.B*F.jsmooth(x/F.DEL),beta-F.DEL/F.B*F.jsmooth((l-x)/F.DEL))
def basis_matrices(N):
    n=np.arange(N+1);K=np.zeros((N+1,N));D=np.diag(n[1:]/F.b);K2=np.zeros((N,N+1))
    for m in range(1,N+1):
        K[m-1,m-1]+=(m+1)/2
        if m<N:K[m+1,m-1]+=(m-1)/2
    for m in range(N+1):
        if m+1<=N:K2[m,m]+=(m-1)/2
        if m>1:K2[m-2,m]+=(m+1)/2
        if m==0:K2[0,m]-=.5
    Dfull=np.c_[np.zeros(N),D];return K,K2,Dfull
def ring_operator(s,kind,N,beta):
    d=2*N+1;M=np.zeros((d,d));n=np.arange(1,N+1)
    if kind in ('b','l'):
        K,C,D=basis_matrices(N);k=kd(s,beta) if kind=='b' else 0.
        M[:N+1,N+1:]=-k*K;M[N+1:,:N+1]=D-k*C;return M
    ph=F.capturn(s);fq=F.b-F.CQ(s)[1];p=F.smooth(s/delta)/R;si=np.sin(ph);co=np.cos(ph)
    M[np.arange(N+1),np.arange(N+1)]=-p*si/co;M[n,N+n]=p*n/co
    M[N+n,n]=n/fq;M[N+n,N+n]=-si/fq;return M
def pieces(beta,a,nb,nl,nc):
    lb=F.B*beta+F.DEL;return [('b',np.unique(np.round(np.r_[np.linspace(0,lb,nb+1),F.DEL,lb-F.DEL],13))),('l',np.linspace(0,a,nl+1)),('c',np.linspace(0,delta,nc+1))]
def mode_roots(N,beta,nb,nc):
    n=np.arange(2,N+1);h=len(n);sel=np.r_[n,N+n];I=np.eye(2*h)
    Q=np.vstack([np.zeros((h,h)),np.eye(h)])
    for kind,x in pieces(beta,1.,nb,1,nc):
        if kind!='b':continue
        for a,b in zip(x[:-1],x[1:]):
            d=(b-a)*ring_operator(.5*(a+b),kind,N,beta)[np.ix_(sel,sel)]/2
            Q=np.linalg.solve(I-d,(I+d)@Q);Q=qr(Q,mode='economic')[0]
    # One backward regular vector per spherical Fourier class.
    cap=np.tile(np.array([-1.,1.]),(h,1));cx=np.linspace(0,delta,nc+1)[::-1]
    for hi,lo in zip(cx[:-1],cx[1:]):
        mat=ring_operator(.5*(hi+lo),'c',N,beta);dd=np.array([mat[np.ix_([i,N+i],[i,N+i])] for i in n])*(lo-hi)/2
        cap=np.linalg.solve(np.eye(2)-dd,((np.eye(2)+dd)@cap[...,None]))[...,0]
        cap/=np.linalg.norm(cap,axis=1)[:,None]
    qa,qb=Q[:h],Q[h:];M=qb-cap[:,1,None]/cap[:,0,None]*qa;D=n[:,None]/F.b*qa
    e,v=eig(-M,D);out=[]
    for j,z in enumerate(e):
        if abs(z.imag)>1e-7 or not .12<z.real<3.5:continue
        u,sv,vh=svd(M+z.real*D);out.append((float(z.real),int(np.argmax(abs(u[:,-1]))),float(sv[-1]),float(sv[-2])))
    return sorted(out)
def build(N,beta,a,nb,nl,nc):
    n=2*N+1;blocks=[];S=[0.];cats=[];local=[];I=np.eye(n)
    for kind,x in pieces(beta,a,nb,nl,nc):
        origin=S[-1]
        for lo,hi in zip(x[:-1],x[1:]):
            h=hi-lo;M=ring_operator(.5*(lo+hi),kind,N,beta);blocks.append((-I-h*M/2,I-h*M/2,h));cats.append(kind);local.append((lo,hi));S.append(origin+hi)
    count=len(S);Z=lil_matrix((count*n,count*n));row=0
    for k in range(N+1):Z[row,k]=1;row+=1
    # The middle sine n=1 is the in-plane rigid translation. Other rigid data either follow or are free at the pole.
    Z[row,N+1]=1;row+=1
    for j,(left,right,h) in enumerate(blocks):
        Z[row:row+n,j*n:(j+1)*n]=left;Z[row:row+n,(j+1)*n:(j+2)*n]=right;row+=n
    boundrow=row
    for k in range(2,N+1):
        Z[row,(count-1)*n+k]=1;Z[row,(count-1)*n+N+k]=1;row+=1
    assert row==count*n
    return Z.tocsc(),np.array(S),cats,np.array(local),np.array([x[2] for x in blocks]),boundrow
def frame(x,beta,a,U):
    lb=F.B*beta+F.DEL;q=np.maximum(0,x-lb-a);cap=x>lb+a+1e-10
    theta=cumulative_angle(np.clip(x,0,lb),beta);c=np.cos(theta);z=np.sin(theta)
    T=np.stack([c,0*c,z],-1)[:,None,:];N=np.stack([-z,0*c,c],-1)[:,None,:]
    nu=N*np.cos(U)[None,:,None]+np.sin(U)[None,:,None]*np.array([0.,1.,0.]);eu=-N*np.sin(U)[None,:,None]+np.cos(U)[None,:,None]*np.array([0.,1.,0.])
    ph=np.where(cap,F.capturn(q),0.);co=np.cos(ph);si=np.sin(ph);kap=np.where(x<lb,kd(x,beta),0.)
    m=1-F.b*kap[:,None]*np.cos(U);f=np.where(cap,F.b-F.CQ(q)[...,1],F.b)
    ax=co[:,None,None]*T-si[:,None,None]*nu;out=si[:,None,None]*T+co[:,None,None]*nu
    return ax,eu,out,m,f,co,si,kap,q,cap
def trig(N,U):
    n=np.arange(N+1);return np.cos(n[:,None]*U),np.sin(n[1:,None]*U)
def modal(A,B,COS,SIN):
    c=2*(A@COS.T)/COS.shape[1];c[:,0]/=2;return np.c_[c,2*(B@SIN.T)/COS.shape[1]]
def forced(x,H,beta,a,U,N):
    T,Eu,Nu,m,f,co,si,kap,q,cap=frame(x,beta,a,U)
    # The homogeneous terms are in the matrix. These are only the strain loads.
    h0,h1,h2=H.transpose(2,0,1)
    A=h0/(2*m)+kap[:,None]*np.cos(U)[None]*h2/(2*F.b)
    if np.any(cap):
        phip=F.smooth(q[cap]/delta)/R;A[cap]=h0[cap]/2-phip[:,None]*h2[cap]/(2*f[cap,None]*co[cap,None])
    B=h1/f[:,None]
    return modal(A,B,*trig(N,U))
def field(x,coef,H,beta,a,U,N):
    T,Eu,Nu,m,f,co,si,kap,q,cap=frame(x,beta,a,U);cos,sin=trig(N,U)
    A=coef[:,:N+1]@cos;B=coef[:,N+1:]@sin;Bu=(coef[:,N+1:]*np.arange(1,N+1))@cos[1:]
    C=(H[...,2]/(2*f[:,None])+si[:,None]*A-Bu)/co[:,None]
    V=A[...,None]*T+B[...,None]*Eu+C[...,None]*Nu
    vs=np.gradient(V,x,axis=0,edge_order=2);freq=np.fft.fftfreq(len(U),1/len(U))
    vu=np.fft.ifft(np.fft.fft(V,axis=1)*(1j*freq[None,:,None]),axis=1).real
    return V,vs,vu
def charges(v,w,power):
    _,d,k=v;_,e,l=w
    return -power*np.stack([2*(d*e).sum(-1),(d*l+k*e).sum(-1),2*(k*l).sum(-1)],-1)
def sing(n,r):return np.tan(r/(2*R))**n/np.sin(r/R)
def comp(n,r):return np.tan(r/(2*R))**n*np.sin(r/R)
def polar_tail(N,r,forcing,end,order):
    # r descends from the matching circle into the actual spherical patch.
    out=np.zeros((len(r),2*N+1))
    A=end[:N+1];B=end[N+1:];terminal=[]
    for n in range(N+1):
        if n==0:
            w=np.sin(r/R);g=forcing[:,n];out[:,0]=w*(A[0]/w[0]-cumulative_trapezoid(g/w,r,initial=0));continue
        x=forcing[:,n];y=forcing[:,N+n];I=sing(n,r);J=comp(n,r)
        if n==1:
            P=(I[0]*(A[n]+B[n-1])-cumulative_trapezoid(I*(x+y),r,initial=0))/I
        else:
            # Integrate regularity from the pole. Last unresolved length is separately reported and refined.
            val=cumulative_trapezoid((I*(x+y))[::-1],r[::-1],initial=0)[::-1]
            P=-val/I;terminal.append(P[0])
        D=J*((A[n]-B[n-1])/J[0]-cumulative_trapezoid((x-y)/J,r,initial=0))
        out[:,n]=(P+D)/2;out[:,N+n]=(P-D)/2
    return np.array(terminal),out
def one(N,beta,leg,idx,nb,nl,nc,rmin):
    Z,x,cats,local,hs,br=build(N,beta,leg,nb,nl,nc);n=2*N+1;U=np.arange(8*N+16)*2*np.pi/(8*N+16)
    jcol=lil_matrix((Z.shape[0],1))
    # Project any incompatibility onto a smooth cap-interior load. No jump is permitted at the spherical seam.
    for j,(kind,(lo,hi),h) in enumerate(zip(cats,local,hs)):
        if kind=='c':
            q0=(lo+hi)/2;z0=(q0-.40)/.075
            if abs(z0)<1:jcol[N+2+j*n+idx+2,0]=h*(1-z0*z0)**3/.075
    best=None;rhs=np.zeros(Z.shape[0]+1);rhs[-1]=1.
    for k in range(2,N+1):
        r=lil_matrix((1,Z.shape[1]));r[0,N+k]=1
        try:
            lu=splu(bmat([[Z,jcol],[r,csc_matrix((1,1))]],format='csc'));y=lu.solve(rhs)
            val=np.max(abs(y[:-1]))
            if best is None or val<best[0]:best=(val,k,lu,y)
        except RuntimeError:pass
    if best is None:raise RuntimeError('no admissible bordered pivot')
    _,pivot,lu,y=best;tailR=F.LC-delta;rv=np.geomspace(tailR,rmin,140)
    fullx=np.r_[x,x[-1]+tailR-rv[1:]];n0=len(x);H=np.zeros((len(fullx),len(U),3));charge0=float(y[-1])
    def recover(y,H,force):
        short=y[:-1].reshape(-1,n);tf=force[n0-1:];be,tt=polar_tail(N,rv,tf,short[-1],0)
        coeff=np.vstack([short,tt[1:]]);return field(fullx,coeff,H,beta,leg,U,N)
    F0=np.zeros((len(fullx),n));V=recover(y,H,F0);scale=np.linalg.norm(V[0],axis=-1).max();V=tuple(v/scale for v in V)
    def solveH(load):
        force=forced(fullx,load,beta,leg,U,N);be,_=polar_tail(N,rv,force[n0-1:],np.zeros(n),1)
        RHS=np.zeros_like(rhs);base=N+2;RHS[base:br]=((force[:n0-1]+force[1:n0])*.5*hs[:,None]).ravel()
        RHS[br:br+N-1]=be;sol=lu.solve(RHS);return float(sol[-1]),recover(sol,load,force)
    H2=charges(V,V,1.);S2,W=solveH(H2);H3=charges(V,W,3.);S3,Z3=solveH(H3)
    # Against the entire angular evaluation, the first-order residual includes the omitted Fourier modes.
    ax,eu,nu,m,f,co,si,kap,q,is_cap=frame(fullx,beta,leg,U);T0=ax;L0=eu;m0=m;f0=f[:,None]
    _,Ds,Du=V;err=np.maximum.reduce([abs(2*(Ds*T0).sum(-1)/m0),abs(2*(Du*L0).sum(-1)/f0),abs((Ds*L0).sum(-1)/m0+(Du*T0).sum(-1)/f0)])
    return dict(N=N,beta=beta,leg=leg,leg_root_terminal_charge=charge0,normalization_station=pivot,first_true_sup=float(err.max()),second_projected=float(S2),cubic_after_complement=float(S3),polar_trunc=rmin,max_velocity=1.,second_field=float(np.linalg.norm(W[0],axis=-1).max()))
def main():
    out=Path('taylor_result');out.mkdir(exist_ok=True);table=[];cand=[]
    for beta in [.35,.55,.75,.95,1.15,1.35,np.pi/2]:
        prev=[]
        for N in [5,8,11,14,18,24]:
            roots=mode_roots(N,beta,105,50);table.append(dict(beta=beta,N=N,roots=roots))
            if N in [8,11,14]:
                for leg,idx,ss,sep in roots:
                    near=min((abs(v[0]-leg)/max(leg,.2) for v in prev),default=3.)
                    cand.append((near,beta,N,leg,idx))
            prev=roots
    print('all-static-whole-cap-leg-pencils',json.dumps(table),flush=True)
    cand.sort();chosen=[];bused=set()
    for c in cand:
        if c[1] not in bused:chosen.append(c);bused.add(c[1])
        if len(chosen)>=3:break
    rows=[]
    for difference,beta,N,old,idx in chosen:
        for nb,nl,nc,r in [(105,34,50,.012),(210,68,100,.006)]:
            rr=mode_roots(N,beta,nb,nc);leg,i,sv,sp=min(rr,key=lambda z:abs(z[0]-old))
            row=one(N,beta,leg,i,nb,nl,nc,r);row.update(neighbor_truncation_relative_difference=difference,small_sv=sv,next_sv=sp)
            print('true-first-and-forced-second-third',json.dumps(row),flush=True);rows.append(row)
    (out/'complete-static-pencils-and-forced-orders.json').write_text(json.dumps(dict(table=table,rows=rows),indent=1))
if __name__=='__main__':main()
