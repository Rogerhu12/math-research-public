"""Continuous-phase comparison U spheres and conservative potentials for the registration-independent two-focus test."""
import json
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.optimize import linprog
import tube as f
def envelope(t):
    # At each axial label, optimize the signed angular cosine analytically. Its squared chord is affine.
    marks=f.marks(t)[:,[0,2]];s=np.linspace(0,f.L,9001);A,k,kp,J=f.trn(s,t);D=f.center(s,t)[:,[0,2]]
    ang=A-np.pi/2;N=np.stack([-np.sin(ang),np.cos(ang)],1);w=np.full(len(s),f.b)
    q=np.linspace(0,f.LC,1001);d=f.CQ(q)
    for side in [-1,1]:
        C=f.rim(t,side)[[0,2]][None,:]+np.stack([0*q,d[:,0]],1)
        D=np.vstack([D,C]);N=np.vstack([N,np.tile([-side,0.],(len(q),1))]);w=np.r_[w,f.b-d[:,1]]
    r=D[None]-marks[:,None];a=(r*r).sum(-1)+w*w;b=2*w*np.einsum('kvd,vd->kv',r,N)
    den=b[0]*b[1]*(b[0]-b[1]);ok=(b[0]*b[1]<0)&(abs(den)>1e-16)
    z=np.zeros(len(D));z[ok]=np.clip((b[1,ok]**2*a[0,ok]-b[0,ok]**2*a[1,ok])/den[ok],-1,1)
    def ev(v):return np.sqrt(np.maximum(0.,a+b*v)).sum(0)
    peak=float(np.max(np.maximum(np.maximum(ev(-1),ev(1)),ev(z))))
    return peak,peak+2*max(1.52*f.L/18000,f.LC/2000)+.00002
def solve(t0,t1,nb=16,ns=12,nu=21,nd=12):
    la=f.LEG+f.LMAX*(1-t1)/2;lm=f.LMAX*t0;xs=[0.];kmn=[];kmx=[]
    for len0,number,elbow in [(la,ns,False),(f.LB,nb,True),(lm,ns,False),(f.LB,nb,True),(la,ns,False)]:
        if len0==0:continue
        z=np.linspace(0,len0,number+1)
        if elbow:z=np.unique(np.round(np.r_[z,[f.DEL/2,f.DEL,len0-f.DEL,len0-f.DEL/2]],13))
        start=xs[-1];xs+=list(start+z[1:])
        if elbow:
            for a,b in zip(z[:-1],z[1:]):
                x=np.array([a,b,(a+b)/2]);kw=f.smooth(x/f.DEL)*f.smooth((f.LB-x)/f.DEL)/f.B
                kmn.append(max(0,kw.min()-1e-8));kmx.append(min(1/f.B+1e-8,kw.max()+1e-8))
        else:kmn.extend(np.zeros(number));kmx.extend(np.zeros(number))
    xs=np.array(xs);u=np.linspace(0,np.pi,nu);N=len(xs);n=N*nu
    I=np.arange(n).reshape(N,nu);I[0,:]=I[0,0];I[-1,:]=I[-1,0]
    ii=[];coeff=[];blocks=[]
    for j in range(N-1):
        ds=xs[j+1]-xs[j]
        for k in range(nu-1):
            # Use only the analytic .55<=b<=.57 and endpoint monotonicity of cos and the curvature ramps.
            cc=np.cos(u[k]);bc=max(.55*kmn[j]*cc,.57*kmx[j]*cc)
            M=1-bc-1e-8;dx=1/(ds*M);dy=1/((u[k+1]-u[k])*.55)
            for ids,X,Y in [(I[[j,j+1,j+1],[k,k,k+1]],[-dx,dx,0],[0,-dy,dy]),(I[[j,j,j+1],[k,k+1,k+1]],[0,-dx,dx],[-dy,dy,0])]:
                ii.append(ids);coeff.append(np.stack([X,Y]));blocks.append((j,k))
    I2=np.array(ii);C=np.asarray(coeff);theta=np.arange(nd)*2*np.pi/nd
    H=np.einsum('jbc,db->jdc',C,np.stack([np.cos(theta),np.sin(theta)],1));nh=H.shape[0]*nd
    mat=coo_matrix((H.ravel(),(np.repeat(np.arange(nh),3),np.tile(I2[:,None,:],(1,nd,1)).ravel())),shape=(nh,n)).tocsr()
    cost=np.zeros(n);sel=np.flatnonzero((xs>=la)&(xs<=la+f.LB))
    for i in sel:
        cost[I[i,-1]]-=1;cost[I[N-1-i,-1]]-=1
    # A small positive mass also keeps all angular stations on useful lower distance branches.
    np.add.at(cost,I.ravel(),-.02/N)
    bnd=[(0,None)]*n;bnd[0]=(0,0)
    sol=linprog(cost,A_ub=mat,b_ub=np.full(nh,np.cos(np.pi/nd)),bounds=bnd,method='highs')
    if not sol.success:raise RuntimeError(sol.message)
    v=np.rint(sol.x*1e8)/1e8;sl=np.einsum('jbc,jc->jb',C,v[I2]);M=float(np.linalg.norm(sl,axis=1).max())+1e-7
    V=v[I];each=2*f.LC+(V[:,-1]+V[::-1,-1]-2*V[0,0])/M;imax=int(np.argmax(each))
    return dict(interval=[t0,t1],lower=float(each[imax]),index=imax,station=float(xs[imax]),max_gradient=M,triangles=len(I2),angles=nu),dict(phi=np.rint(V*1e8).astype(np.int32),axis=xs,u=u,lower=each,curv_lo=kmn,curv_hi=kmx)
def main():
    out=Path('path_result');out.mkdir(exist_ok=True);upper=max(envelope(i)[1] for i in (0,1));rows=[]
    for j in range(12):
        ans,data=solve(j/12,(j+1)/12)
        if ans['lower']<=upper+.04:ans,data=solve(j/12,(j+1)/12,24,18,31,18)
        print('whole-phase-two-focus',j,upper,ans,flush=True);rows.append(ans)
        np.savez_compressed(out/f'material-calibration-{j:02d}.npz',**data)
    (out/'whole-interval-two-focus.json').write_text(json.dumps(dict(upper=upper,endpoint_samples=[envelope(i) for i in (0,1)],intervals=rows),indent=1))
if __name__=='__main__':main()
