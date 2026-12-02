"""Fit clamped radial/circular fields to the eigenvalues of the actual physical Gram tensor."""
import argparse, json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import cholesky, solve_triangular
from scipy.interpolate import BSpline
from arc_port_jet import sha
from clamped_cap_fit import dot,frames,scalar_modes

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for s in ('grid','cap','out'):p.add_argument('--'+s,type=Path,required=True)
    p.add_argument('--radial',type=int,default=36)
    p.add_argument('--harmonics',type=int,default=10)
    p.add_argument('--rstride',type=int,default=4)
    p.add_argument('--tstride',type=int,default=2)
    p.add_argument('--powers',default='4,8,16,32,64')
    p.add_argument('--iterations',type=int,default=100)
    p.add_argument('--edge',default='.015,.01,.007,.004,.002,.001')
    p.add_argument('--ridge',type=float,default=3e-9)
    a=p.parse_args()
    rec=json.loads(a.grid.with_suffix('.json').read_bytes())
    assert rec['arrays']==sha(a.grid) and rec['cap']==sha(a.cap)
    with np.load(a.cap) as data:inner=data['knots'][13]
    with np.load(a.grid) as z:
        radii=z['knots'];start=np.flatnonzero(radii==inner).item()
        sel=np.unique(np.r_[start:len(radii):a.rstride, np.flatnonzero(radii>radii[-1]-.008),len(radii)-1])
        idx=np.arange(0,len(z['theta'])//4+1,a.tstride)
        th=z['theta'][idx];r=radii[sel]
        def sub(k):return z[k][idx][:,sel]
        v,t,vv,vt,tt=(sub(k) for k in ('source_s','source_theta','source_ss','source_st','source_tt'))
        G=sub('target_Gram')
    B0,Fs,Ft=frames(v,t,vv,vt,tt)
    E=np.sqrt(G[:,:,0]);R=np.sqrt(G[:,:,2]);assert np.all(G[:,:,1]==0)
    x,y=v/E[:,:,None],t/R[:,:,None]
    A,B,C=dot(x,x)-1,dot(x,y),dot(y,y)-1
    eps=1e-8
    A,B,C=A/eps,B/eps,C/eps
    basis=np.unique(np.r_[np.linspace(inner,r[-1],a.radial+1),[r[-1]-float(q) for q in a.edge.split(',')]])
    knots=np.r_[np.repeat(inner,5),basis,np.repeat(r[-1],5)]
    spl=BSpline(knots,np.eye(len(knots)-6),5)
    P=spl(r)[:,3:-3];D=spl(r,1)[:,3:-3];nb=P.shape[1]
    comp,freq,H,Hd=scalar_modes(th,np.arange(a.harmonics+1));ms=len(comp);nv=ms*nb
    groups=[np.flatnonzero(comp==c) for c in range(3)]
    # The initial discrete Gauss--Newton metric whitens tangent derivatives and curved normal values.
    normal=np.zeros((nv,nv))
    for j in range(len(r)):
        jr=np.flatnonzero((P[j]!=0)|(D[j]!=0));J=np.zeros((len(th),3,len(jr),ms))
        for c,gg in enumerate(groups):
            dr=(Fs[c][:,j,None,None,:]*P[j,jr][None,:,None,None]+B0[c][:,j,None,None,:]*D[j,jr][None,:,None,None])*H[:,None,gg,None]/E[:,j,None,None,None]
            dt=(Ft[c][:,j,None,None,:]*H[:,None,gg,None]+B0[c][:,j,None,None,:]*Hd[:,None,gg,None])*P[j,jr][None,:,None,None]/R[:,j,None,None,None]
            vals=np.stack((2*dot(x[:,j,None,None,:],dr),np.sqrt(2)*(dot(x[:,j,None,None,:],dt)+dot(y[:,j,None,None,:],dr)),2*dot(y[:,j,None,None,:],dt)),axis=1)
            J[:,:,:,gg]=vals
        cols=(jr[:,None]*ms+np.arange(ms)).ravel()
        if len(cols):
            mat=J.reshape(-1,len(cols))
            normal[np.ix_(cols,cols)]+=mat.T@mat
    scale=np.sqrt(np.maximum(normal.diagonal(),1e-30))
    normal/=scale[:,None];normal/=scale[None,:]
    normal.flat[::nv+1]+=a.ridge
    L=cholesky(normal,lower=True,check_finite=False);del normal
    def physical(z):
        return (solve_triangular(L,z,lower=True,trans='T',check_finite=False)/scale).reshape(nb,ms)
    def objective(z,power,grad=True):
        Q=physical(z)
        dx=np.zeros_like(x);dy=np.zeros_like(y)
        for c,gs in enumerate(groups):
            tmp=H[:,gs]@Q[:,gs].T
            u=tmp@P.T;du=tmp@D.T;ut=(Hd[:,gs]@Q[:,gs].T)@P.T
            dx+=(Fs[c]*u[:,:,None]+B0[c]*du[:,:,None])/E[:,:,None]
            dy+=(Ft[c]*u[:,:,None]+B0[c]*ut[:,:,None])/R[:,:,None]
        aa=A+2*dot(x,dx)+eps*dot(dx,dx);bb=B+dot(x,dy)+dot(y,dx)+eps*dot(dx,dy);cc=C+2*dot(y,dy)+eps*dot(dy,dy)
        mean=(aa+cc)/2;delta=(aa-cc)/2;rad=np.hypot(delta,bb)
        eig=np.array([mean+rad,mean-rad]);peak=np.abs(eig).max()
        if not grad:return peak
        u=eig/peak;s=np.sum(np.abs(u)**power)/u.size
        val=peak*s**(1/power)
        der=np.sign(u)*np.abs(u)**(power-1)*s**(1/power-1)/u.size
        dm=der[0]+der[1];dd=(der[0]-der[1])/np.maximum(rad,1e-90)
        da=(dm+dd*delta)/2;db=dd*bb;dc=(dm-dd*delta)/2
        xx=x+eps*dx;yy=y+eps*dy
        gx=(2*da[:,:,None]*xx+db[:,:,None]*yy)/E[:,:,None];gy=(2*dc[:,:,None]*yy+db[:,:,None]*xx)/R[:,:,None]
        g=np.zeros_like(Q)
        for c,gs in enumerate(groups):
            g[:,gs]=P.T@(dot(gx,Fs[c])+dot(gy,Ft[c])).T@H[:,gs]+D.T@dot(gx,B0[c]).T@H[:,gs]+P.T@dot(gy,B0[c]).T@Hd[:,gs]
        return val,solve_triangular(L,g.ravel()/scale,lower=True,check_finite=False)
    z=np.zeros(nv);best=objective(z,2,False);hist=[]
    for pwr in map(int,a.powers.split(',')):
        ans=minimize(lambda z:objective(z,pwr),z,jac=True,method='L-BFGS-B',options={'maxiter':a.iterations,'ftol':1e-13,'gtol':1e-10,'maxls':25,'maxcor':10})
        z=ans.x;peak=objective(z,pwr,False)
        hist.append([pwr,ans.nit,ans.fun*eps,peak*eps])
        print(hist[-1],flush=True)
        if peak<=best:
            best=peak;out=a.out.with_suffix('.npz')
            np.savez_compressed(out,coeff=eps*physical(z),knots=knots,components=comp,frequencies=freq,grid=rec['arrays'],cap=rec['cap'],best=best*eps,inner=inner)
            a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),grid=rec['arrays'],cap=rec['cap'],fixed_target=rec['fixed_target'],raw=sha(out),fitted_nodes=[len(th),len(sel)],variables=nv,hist=hist),indent=2)+'\n')
if __name__=='__main__':main()
