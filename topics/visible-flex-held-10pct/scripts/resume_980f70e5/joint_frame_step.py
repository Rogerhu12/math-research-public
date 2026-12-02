"""Fit actual finite Cartesian Fourier fields with tangent-normal axes frozen at each radial B-spline control."""
import argparse,json,math
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cholesky,solve_triangular
from scipy.optimize import minimize
from arc_port_jet import sha
from readback_closed_step import eval_field
from smallcut_c2_representative import SharedJetQuintic
from clamped_cap_fit import scalar_modes
from variable_cap_edge import physical_tangents, NAMES


def basis_vectors(cap,kn,modes,th,fft):
    with np.load(cap) as z:k=z['knots'];odd=z['odd'];even=z['even'];nj=z['jets']
    sr=SharedJetQuintic(k,nj);nr=len(kn)-6;g=np.array([np.mean(kn[i+1:i+6]) for i in range(nr)])[3:-3]
    th0=np.arange(fft)*2*np.pi/fft;comp,f,H,Hd=scalar_modes(th0,np.arange(modes+1));nb=len(g);ms=len(comp);lab=2*len(odd)+1+len(even)
    co=np.zeros((nb,ms,lab));assert fft>2*(max(even)+2*modes) and len(even)==len(odd)
    for j,r in enumerate(g):
        dr=eval_field(sr,np.array([r]),1,th0,odd,even,False,0)[:,0];dt=eval_field(sr,np.array([r]),0,th0,odd,even,False,1)[:,0]
        n=np.cross(dr,dt);n/=np.linalg.norm(n,axis=1)[:,None]
        for c,dir0 in enumerate([dr,dt/r,n]):
            ix=np.flatnonzero(comp==c);v=dir0[:,None,:]*H[:,ix,None]
            cq=np.fft.rfft(v,axis=0)/fft
            co[j,ix]=np.concatenate((2*cq[odd,:,0].real.T,-2*cq[odd,:,1].imag.T,cq[0:1,:,2].real.T,2*cq[even,:,2].real.T),axis=1)
    def angular(order):
        offs=(0,len(odd),2*len(odd),lab);axes=[];phase=order*np.pi/2
        for c,fr in enumerate((odd,odd,np.r_[0,even])):
            fn=np.sin if c==1 else np.cos
            b=fn(th[:,None]*fr+phase)*np.array(fr,dtype=float)**order
            axes.append(co[:,:,offs[c]:offs[c+1]]@b.T)
        return np.stack(axes,axis=-1)
    return comp,f,co,angular(0),angular(1)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cap','grid','out'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--radial',type=int,default=55);p.add_argument('--modes',type=int,default=22)
    p.add_argument('--asub',type=int,default=1);p.add_argument('--rsub',type=int,default=6)
    p.add_argument('--right',type=float);p.add_argument('--inner',type=Path,required=True);p.add_argument('--left',type=float);p.add_argument('--fft',type=int,default=768);p.add_argument('--iterations',type=int,default=110)
    p.add_argument('--powers',default='4,8,16,32,64')
    a=p.parse_args();meta=json.loads(a.grid.with_suffix('.json').read_bytes());assert sha(a.grid)==meta['arrays'] and sha(a.cap)==meta['cap']
    capmeta=json.loads(a.cap.with_suffix('.json').read_bytes());inner=json.loads(a.inner.read_bytes());assert sha(a.inner)==capmeta['inner_port']
    with np.load(a.cap) as z:k=z['knots'];R=k[-1] if a.right is None else a.right;assert R in k;left=k[0] if a.left is None else a.left;old=z['jets'];odd=z['odd'];even=z['even'];assert left==k[0]<R
    with np.load(a.grid) as g:
        gr=g['knots'];th=g['theta'][:len(g['theta'])//4+1:a.asub];tix=np.arange(len(th))*a.asub
        rr=np.unique(np.r_[np.flatnonzero((gr>=left)&(gr<=R))[::a.rsub],np.flatnonzero((gr>R-.012)&(gr<=R)),np.flatnonzero(gr==R)]);r=gr[rr]
        G=g['target_Gram'][tix][:,rr];E=np.sqrt(G[:,:,0]);Azz=np.sqrt(G[:,:,2])
        x=g['source_s'][tix][:,rr]/E[...,None];y=g['source_theta'][tix][:,rr]/Azz[...,None]
    edges=np.array([.04,.03,.022,.016,.011,.008,.005,.003,.002,.001,.0005,.00025])
    priority=np.array([.255,.258,.262,.265,.269,.272,.275,.278,.281,.283,.285,.28629046484752085,.2875,.289,.291,.2925,.2935,.2941]);priority=priority[(priority>left)&(priority<R)]
    rad=np.unique(np.r_[np.linspace(left,R,a.radial+1),R-edges,priority])
    # Put fitted radial breaks on existing collocation points to avoid sub-ulps pairs.
    rb=np.unique([gr[np.argmin(abs(gr-x))] for x in rad]);kn=np.r_[np.repeat(left,5),rb,np.repeat(R,5)]
    S=BSpline(kn,np.eye(len(kn)-6),5);B=S(r)[:,3:-3];D=S(r,1)[:,3:-3]
    comp,f,co,W,T=basis_vectors(a.cap,kn,a.modes,th,a.fft);nb,ms=W.shape[:2];nv=nb*ms
    Fr,Ft=physical_tangents(inner,capmeta,odd,even,r,th);nw=nv+4
    normal=np.zeros((nw,nw))
    dot=lambda x,y:np.einsum('...k,...k->...',x,y)
    for j in range(len(r)):
        act=np.flatnonzero((B[j]!=0)|(D[j]!=0))
        dr=W[act].transpose(2,0,1,3)*D[j,act][None,:,None,None]/E[:,j,None,None,None]
        dt=T[act].transpose(2,0,1,3)*B[j,act][None,:,None,None]/Azz[:,j,None,None,None]
        ix=(act[:,None]*ms+np.arange(ms)).ravel()
        xx=x[:,j,None,None];yy=y[:,j,None,None]
        J=np.stack((2*dot(xx,dr),np.sqrt(2)*(dot(yy,dr)+dot(xx,dt)),2*dot(yy,dt)),axis=1).reshape(len(th)*3,len(ix))
        pr=Fr[:,j]/E[:,j,None,None];pt=Ft[:,j]/Azz[:,j,None,None]
        xxp=x[:,j,None,:];yyp=y[:,j,None,:]
        Jp=np.stack((2*dot(xxp,pr),np.sqrt(2)*(dot(yyp,pr)+dot(xxp,pt)),2*dot(yyp,pt)),axis=1).reshape(len(th)*3,4)
        ix=np.r_[ix,np.arange(nv,nw)];J=np.column_stack((J,Jp))
        normal[np.ix_(ix,ix)]+=J.T@J
    scale=np.sqrt(np.maximum(normal.diagonal(),1e-30));normal/=scale[:,None];normal/=scale[None,:];normal.flat[::nw+1]+=1e-8
    L=cholesky(normal,lower=True,check_finite=False);del normal
    phys=lambda z:solve_triangular(L,z,lower=True,trans='T',check_finite=False)/scale
    eps=1e-8;A=(dot(x,x)-1)/eps;C=(dot(y,y)-1)/eps;M=dot(x,y)/eps
    def fun(z,power,grad):
        qo=phys(z);q=qo[:nv].reshape(nb,ms);parm=qo[nv:];wc=np.einsum('jm,jmta->jta',q,W);tc=np.einsum('jm,jmta->jta',q,T)
        radial=(D@wc.reshape(nb,-1)).reshape(len(r),len(th),3).transpose(1,0,2)/E[...,None]
        angular=(B@tc.reshape(nb,-1)).reshape(len(r),len(th),3).transpose(1,0,2)/Azz[...,None]
        radial+=np.einsum('trpc,p->trc',Fr,parm)/E[...,None];angular+=np.einsum('trpc,p->trc',Ft,parm)/Azz[...,None]
        aa=A+2*dot(x,radial)+eps*dot(radial,radial);cc=C+2*dot(y,angular)+eps*dot(angular,angular)
        bb=M+dot(y,radial)+dot(x,angular)+eps*dot(radial,angular)
        h=(aa+cc)/2;d=(aa-cc)/2;n=np.hypot(d,bb);eig=np.stack((h+n,h-n));pk=np.max(abs(eig))
        if not grad:return pk
        v=eig/pk;s=np.mean(abs(v)**power);obj=pk*s**(1/power)
        w=np.sign(v)*abs(v)**(power-1)*s**(1/power-1)/v.size
        mh=w[0]+w[1];gh=(w[0]-w[1])/np.maximum(n,1e-100)
        xx=x+eps*radial;yy=y+eps*angular
        gx=((mh+gh*d)[...,None]*xx+(gh*bb)[...,None]*yy)/E[...,None]
        gy=((mh-gh*d)[...,None]*yy+(gh*bb)[...,None]*xx)/Azz[...,None]
        a0=(D.T@gx.transpose(1,0,2).reshape(len(r),-1)).reshape(nb,len(th),3)
        b0=(B.T@gy.transpose(1,0,2).reshape(len(r),-1)).reshape(nb,len(th),3)
        g=np.einsum('jta,jmta->jm',a0,W)+np.einsum('jta,jmta->jm',b0,T)
        gp=np.einsum('trpc,trc->p',Fr,gx)+np.einsum('trpc,trc->p',Ft,gy)
        return obj,solve_triangular(L,np.r_[g.ravel(),gp]/scale,lower=True,check_finite=False)
    z=np.zeros(nw);best=fun(z,2,False);hist=[]
    for power in map(int,a.powers.split(',')):
        answer=minimize(lambda z:fun(z,power,True),z,jac=True,method='L-BFGS-B',options={'maxiter':a.iterations,'maxls':25,'gtol':1e-10,'ftol':1e-13})
        z=answer.x;err=fun(z,power,False);hist.append([power,answer.nit,answer.fun*eps,err*eps]);print(hist[-1],flush=True)
        if err<best:
            best=err;qo=phys(z);words=eps*np.einsum('jm,jml->jl',qo[:nv].reshape(nb,ms),co)
            out=a.out.with_suffix('.npz');np.savez_compressed(out,knots=kn,cartesian=words,cap=sha(a.cap),inner=sha(a.inner),port_step=qo[nv:])
            a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),control=sha(out),basis_samples=a.fft,prior=sha(a.cap),grid=sha(a.grid),vars=nw,port_coordinates=NAMES,port_step=list(map(float,qo[nv:])),history=hist),indent=2)+'\n')
if __name__=='__main__':main()
