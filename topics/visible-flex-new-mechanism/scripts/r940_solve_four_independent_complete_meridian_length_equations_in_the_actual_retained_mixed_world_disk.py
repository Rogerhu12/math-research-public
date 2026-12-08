"""Change the four independent complete physical meridian lengths at the true mixed target."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.integrate import simpson
from scipy.optimize import brentq
from joined_material import member
from green_mixed_parent import add,setgrid,adjust_jets,raddesign,price

def axiscurve(C,co,scale,parts,mm,phis,rho):
    nn=C.shape[1];deg=np.arange(nn)
    # These four phases are exactly the Gaussian integers for each Fourier mode.
    roots=np.array([1,1j,-1,-1j])
    em=roots[(phis*deg)%4];c=(C*em[None,:,None]).real
    c[:,1:-1]*=2
    n=np.arange(mm+1)[:,None];ctrl=(co*scale[...,None]*roots[(phis*n)%4][...,None]).real
    ctrl[1:]*=2
    knots=np.r_[np.zeros(3),np.linspace(0,1,parts+1),np.ones(3)]
    sp=BSpline(knots,np.eye(len(knots)-4),3)
    vel=[];acc=[];positions=[]
    for batch in np.array_split(rho,64):
        x=batch[:,None]**2;v=1-x
        rn=batch[:,None]**deg;y=rn
        p=sum(c[j][None,:,:]*v[:,:,None]**j for j in range(5))
        bp=sum(j*c[j][None,:,:]*v[:,:,None]**(j-1) for j in range(1,5))
        cp=sum(j*(j-1)*c[j][None,:,:]*v[:,:,None]**(j-2) for j in range(2,5))
        pos=np.einsum('ij,ijk->ik',rn,p)
        V=np.einsum('ij,ijk->ik',rn,deg[None,:,None]*p-2*x[:,:,None]*bp)
        VV=np.einsum('ij,ijk->ik',rn,(deg*(deg-1))[None,:,None]*p-(4*deg+2)[None,:,None]*x[:,:,None]*bp+4*x[:,:,None]**2*cp)
        bb,dd,ee=[sp(x[:,0],k)[:,:-3] for k in range(3)]
        rn=batch[:,None,None]**n;xxx=x[:,:,None]
        Ds=(rn*bb[:,None,:],rn*(n*bb[:,None,:]+2*xxx*dd[:,None,:]),
            rn*(n*(n-1)*bb[:,None,:]+(4*n+2)*xxx*dd[:,None,:]+4*xxx**2*ee[:,None,:]))
        for b in Ds:
            b[:,0,:2]=0.;b[:,1,:1]=0.;b[:,2,:1]=0.
        pos+=np.einsum('rmj,mjd->rd',Ds[0],ctrl)
        V+=np.einsum('rmj,mjd->rd',Ds[1],ctrl)
        VV+=np.einsum('rmj,mjd->rd',Ds[2],ctrl)
        positions.append(pos);vel.append(V/batch[:,None]);acc.append(VV/batch[:,None]**2)
    P,V,A=map(np.concatenate,(positions,vel,acc));j=0 if phis%2==0 else 2
    sign=np.sign(P[-1,j]-P[0,j]);bx=V[:,j]*sign;ax=A[:,j]*sign
    return P,V,A


def interior(r):
    kn=np.r_[np.zeros(3),np.linspace(0,1,15),np.ones(3)]
    sp=BSpline(kn,np.eye(len(kn)-4),3)
    return [sp(r,j)[:,3:-3] for j in range(3)]


def four(C,co,scale,mm,parts,vals,h,j):
    r=np.unique(np.r_[np.linspace(.000002,1,1701),np.linspace(0,1,15)[1:],np.sqrt(np.arange(1,parts+1)/parts)])
    X,V,A=axiscurve(C,co,scale,parts,mm,j,r)
    B,B1,B2=interior(r);speed=np.linalg.norm(V,axis=1)
    bx=[0,2][j%2];axes=np.zeros((2,3));axes[0,bx]=np.sign(X[-1,bx]-X[0,bx]);axes[1,1]=1
    ds=np.gradient(r);dt=ds/speed
    grad=(B1.T@(ds[:,None]*((V/speed[:,None])@axes.T))).reshape(-1)
    def length(V):
        v=np.linalg.norm(V,axis=1)
        return float(simpson(v,x=r)+r[0]*v[0])
    base=length(V);t,w=np.polynomial.legendre.leggauss(160);t=(1+t)/2
    b,_,_,_,_=raddesign(t,vals,h)
    goal=float(vals[3]*np.dot(w,np.exp(b/2))/2);nr=B.shape[1];choices=[]
    for sw in (.25,1.,4.):
        M=B2.T@((dt/speed**2)[:,None]*B2)+sw*B1.T@(dt[:,None]*B1)+.12*B.T@(ds[:,None]*B)
        for yw in (.35,1.,3.):
            mat=np.kron(M,np.diag([1.,yw]))
            dd=np.linalg.solve(mat+1e-12*np.eye(2*nr),grad).reshape(nr,2)
            dd/=max(np.linalg.norm(B@dd,axis=1).max(),1e-12)
            if goal<base:dd=-dd
            applied=(B1@dd)@axes
            def residual(amp):return length(V+amp*applied)-goal
            last=0.
            for amp in np.linspace(.025,1.50,60):
                if residual(last)*residual(amp)<=0:
                    rt=brentq(residual,last,amp,xtol=1e-13);coef=(rt*dd)@axes
                    v=V+B1@coef;acc=A+B2@coef
                    k=(np.linalg.norm(np.cross(v,acc),axis=1)/np.linalg.norm(v,axis=1)**3).max()
                    ext=np.linalg.norm(X+B@coef,axis=1).max()
                    q=dict(axis=j,length=length(v),root=float(rt),radius_sample=float(ext),kappa_sample=float(k),
                           bracket=[float(last),float(amp)],residuals=[residual(last),residual(amp)],weights=[sw,yw])
                    choices.append((float(k+20*max(ext-4.775,0)+.03*rt),coef,q));break
                last=amp
    if not choices:return np.zeros((nr,3)),dict(axis=j,baseline=base,target=goal,available=False)
    _,coef,rep=min(choices,key=lambda g:g[0]);rep.update(baseline=base,target=goal,available=True,count=len(choices))
    return coef,rep


def extra(r,t,vals,num,cc):
    c,R,J,L,lam=vals;theta=2*np.pi*np.arange(num)/num
    b,d,dd=interior(r);a=L*t*(1-2*c*t*t/3+c*t**4/5);fp=1-2*c*t*t+c*t**4
    F=np.zeros((len(r),6,num,3))
    for j,ctrl in enumerate(cc):
        co=np.cos(theta-j*np.pi/2);sn=np.sin(theta-j*np.pi/2);p=np.maximum(co,0)
        w=p**4;wu=-4*p**3*sn;wuu=12*p*p*sn**2-4*p**4
        X=b@ctrl;v=r[:,None]*(d@ctrl);vv=r[:,None]**2*(dd@ctrl)
        rr=a[:,None,None];v0=X[:,None,:];v1=v[:,None,:];v2=vv[:,None,:]
        a0=w[None,:,None];a1=wu[None,:,None];a2=wuu[None,:,None];fp=fp.reshape(-1)
        F[:,0]+=v0*a0;F[:,1]+=v0*a1/rr;F[:,2]+=v1*a0/rr
        F[:,3]+=(v0*a2+fp[:,None,None]*v1*a0)/rr**2
        F[:,4]+=(v1-fp[:,None,None]*v0)*a1/rr**2
        F[:,5]+=(v2+(1-fp)[:,None,None]*v1)*a0/rr**2
    return F


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as z:dat={k:z[k] for k in z}
    C,co,scale,vals,t,h=[dat[k] for k in ('parent_fourier','added_bspline','scale','arc_constants','radial_nodes','mixed_log_density_coefficients')]
    parts=int(dat['parts']);mm=int(dat['mmax']);ori=float(dat['orientation']);n=4096;coeff=[];axes=[]
    for j in range(4):
        q,rep=four(C,co,scale,mm,parts,vals,h,j);coeff.append(q);axes.append(rep)
    print('FOUR_DECOUPLED_COMPLETE_MERIDIAN_LENGTH_ROOTS',json.dumps(axes),flush=True)
    b,kg,rhos,ff,_=raddesign(t,vals,h);ds=np.gradient(t)*ff*np.exp(b);ds/=n*ds.sum();best=[]
    storefile=out/'mixed-cap-with-four-independent-complete-meridian-controls.npz'
    dat['axis_control_coefficients']=np.asarray(coeff);np.savez_compressed(storefile,**dat)
    for amount in (0.,.5,1.):
        stats=None;loss=0.
        for j in range(0,len(t),12):
            s=slice(j,j+12);Bb,G,_,_=setgrid(C,vals,t[s],n,n,mm,parts,scale)
            F=G+add(Bb,co,n)+amount*extra(rhos[s],t[s],vals,n,coeff)
            F=adjust_jets(F,b[s])
            jj,_,rep=price(F,kg[s],ori,ds[s,None],.955,(.12,.18,3.),False,True)
            stats=rep if stats is None else [min(x,y) if i in (1,3,9) else max(x,y) for i,(x,y) in enumerate(zip(stats,rep))]
            loss+=jj
        best.append(dict(amplitude=amount,energy=float(loss),log=stats[0],gram_range=stats[1:3],minimum_area=stats[3],
              poisson=stats[4],detdefect=stats[5],twice_radius=stats[6],pencil_loss=stats[7],max_curvature=stats[8],minK=stats[9]))
    print('FULL_WORLD_CAP_AT_THE_THREE_FOUR_ARC_CONTROL_LEVELS',json.dumps(best),flush=True)
    (out/'four-mixed-meridians-and-full-world-price.json').write_text(json.dumps(dict(axes=axes,full=best)))


if __name__=='__main__':main()
