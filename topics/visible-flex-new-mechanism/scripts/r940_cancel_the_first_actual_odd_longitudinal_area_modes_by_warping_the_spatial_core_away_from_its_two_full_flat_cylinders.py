"""Real odd longitudinal density controls on the core, with both physical cylinders preserved."""
import json,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BarycentricInterpolator
from numpy.polynomial import Legendre,Polynomial
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
import high_order as HO

S=HO.S
F=HO.F
D=S.D
R=S.R
TAU=2*np.pi
window=Polynomial([0,0,0,0,0,126,-420,540,-315,70])
widths=np.array([2.65,4.3])
modes=np.array([[1,1],[1,2],[1,3],[0,2],[2,0],[2,2],[2,1],[0,4]],int)


def profile(y,coef):
    out=np.zeros((4,len(y)))
    for w,c in zip(widths,coef):
        x=(abs(y)-.075)/w
        z=np.clip(x,0,1)
        out[0]+=c*window(z)
        for k in (1,2,3):
            out[k]+=c*np.where((x>0)&(x<1),window.deriv(k)(z)*(np.sign(y)/w)**k,0.)
    return out


def warped_six(spine,angle,coef,uv):
    v=uv[:,0]*spine.V;u=uv[:,1]*TAU;a=0.
    RHO=D.RHO;AMP=D.AMP;f=D.f
    v,u=np.broadcast_arrays(v,u);grid=v.shape;v=v.ravel();u=u.ravel()
    c,T,A,Z,sig,sp,j,jp=spine(v);nx=np.cos(u);ny=np.sin(u);ex,ey=-ny,nx
    x=RHO*nx+AMP*nx**769/769;y=np.sign(ny)*(RHO*abs(ny)+AMP*f.integ(np.arctan2(abs(ny),abs(nx)),769))
    rho=RHO+AMP*nx**768;rtheta=-768*AMP*ny*nx**767
    k=1/rho;kp=-rtheta/rho**3;ct,st=np.cos(angle),np.sin(angle)
    x=x+a-R*nx;y=y-R*ny;B=1-R*k;pu=B*ex;qu=B*ey
    p2=-R*kp*ex-B*k*nx;q2=-R*kp*ey-B*k*ny;sc=lambda z,B:z[:,None]*B
    speed=sig+j*x
    core=np.stack([c+sc(x,A)+sc(y,Z),sc(speed,T),sc(pu,A)+sc(qu,Z),
                   sc(sp+jp*x,T)-sc(j*speed,A),sc(j*pu,T),sc(p2,A)+sc(q2,Z)],axis=1)
    norm=np.stack([sc(nx,A)+sc(ny,Z),sc(nx*j,T),sc(k*ex,A)+sc(k*ey,Z),
                   sc(nx*jp,T)-sc(nx*j*j,A),sc(k*ex*j,T),sc(kp*ex-k*k*nx,A)+sc(kp*ey-k*k*ny,Z)],axis=1)
    xx=core[:,:,0].copy();yy=core[:,:,1].copy();zn=norm[:,:,2].copy()
    h,h1,h2,h3=profile(yy[:,0],coef)
    fjet=np.zeros_like(xx);gj=np.zeros((len(v),6,2))
    fjet[:,0]=xx[:,0]*h;gj[:,0,0]=h;gj[:,0,1]=xx[:,0]*h1
    for p in (1,2):
        fjet[:,p]=xx[:,p]*h+xx[:,0]*h1*yy[:,p]
        gj[:,p,0]=h1*yy[:,p]
        gj[:,p,1]=xx[:,p]*h1+xx[:,0]*h2*yy[:,p]
    for z,p,q in [(3,1,1),(4,1,2),(5,2,2)]:
        mixed=xx[:,p]*yy[:,q]+xx[:,q]*yy[:,p]
        yy2=yy[:,p]*yy[:,q]
        fjet[:,z]=xx[:,z]*h+h1*mixed+xx[:,0]*(h2*yy2+h1*yy[:,z])
        gj[:,z,0]=h2*yy2+h1*yy[:,z]
        gj[:,z,1]=xx[:,z]*h1+h2*mixed+xx[:,0]*(h3*yy2+h2*yy[:,z])
    core[:,:,2]+=fjet
    norm[:,0,:2]-=zn[:,0,None]*gj[:,0]
    for p in (1,2):norm[:,p,:2]-=zn[:,p,None]*gj[:,0]+zn[:,0,None]*gj[:,p]
    for z,p,q in [(3,1,1),(4,1,2),(5,2,2)]:
        norm[:,z,:2]-=zn[:,z,None]*gj[:,0]+zn[:,p,None]*gj[:,q]+zn[:,q,None]*gj[:,p]+zn[:,0,None]*gj[:,z]
    core[...,0]+=st*core[...,2];core[...,2]*=ct
    norm[...,2]=(norm[...,2]-st*norm[...,0])/ct
    d=np.linalg.norm(norm[:,0],axis=-1);N=norm[:,0]/d[:,None];W=np.empty_like(norm);W[:,0]=N
    dot=lambda a,b:np.sum(a*b,axis=-1)
    d1,d2=dot(N,norm[:,1]),dot(N,norm[:,2])
    W[:,1]=(norm[:,1]-sc(d1,N))/d[:,None];W[:,2]=(norm[:,2]-sc(d2,N))/d[:,None]
    for z,i,jj,di,dj in [(3,1,1,d1,d1),(4,1,2,d1,d2),(5,2,2,d2,d2)]:
        dij=dot(W[:,i],norm[:,jj])+dot(N,norm[:,z])
        W[:,z]=(norm[:,z]-sc(di,W[:,jj])-sc(dj,W[:,i])-sc(dij,N))/d[:,None]
    Y=core+R*W
    Y[:,5]=Y[:,5]*rho[:,None]**2+Y[:,2]*rtheta[:,None];Y[:,2]*=rho[:,None];Y[:,4]*=rho[:,None]
    Y*=np.array([1,spine.V,TAU,spine.V**2,spine.V*TAU,TAU**2])[None,:,None]
    return Y,N


class Warped:
    def __init__(self,sp,beta,coef):
        self.sp=sp;self.beta=beta;self.coef=np.asarray(coef)

    def world(self,uv):
        v,u=self.sp.V*uv[:,0],TAU*uv[:,1]
        c,T,A,Z,sig,spn,j,jp=self.sp(v)
        angles,idx=np.unique(u,return_inverse=True)
        x=np.cos(angles);y=np.sin(angles)
        sh=D.RHO-R
        px=(sh*x+D.AMP*x**769/769)[idx]
        pz=(sh*y+D.AMP*np.sign(y)*D.f.integ(np.arctan2(abs(y),abs(x)),769))[idx]
        rho=(sh+D.AMP*x**768)[idx];x=x[idx];y=y[idx]
        C=c+px[:,None]*A+pz[:,None]*Z
        circ=-y[:,None]*A+x[:,None]*Z
        tangent=np.stack([(sig+j*px)[:,None]*T,rho[:,None]*circ],axis=1)
        normal=x[:,None]*A+y[:,None]*Z
        dn=np.stack([(j*x)[:,None]*T,circ],axis=1)
        h,hp,hpp,_=profile(C[:,1],self.coef)
        g=np.stack([h,C[:,0]*hp],axis=1)
        hess=np.stack([0*h,hp,hp,C[:,0]*hpp],axis=1).reshape(-1,2,2)
        newC=C.copy();newC[:,2]+=C[:,0]*h
        dt=tangent.copy();dt[:,:,2]+=np.einsum('ni,nki->nk',g,tangent[:,:,:2])
        un=normal.copy();un[:,:2]-=normal[:,2,None]*g
        dun=dn.copy();dun[:,:,:2]-=dn[:,:,2,None]*g[:,None,:]+normal[:,None,2,None]*(tangent[:,:,:2]@hess)
        q=np.sin(self.beta);b=np.cos(self.beta)
        newC[:,0]+=q*newC[:,2];newC[:,2]*=b
        dt[:,:,0]+=q*dt[:,:,2];dt[:,:,2]*=b
        un[:,2]=(un[:,2]-q*un[:,0])/b
        dun[:,:,2]=(dun[:,:,2]-q*dun[:,:,0])/b
        length=np.linalg.norm(un,axis=1);N=un/length[:,None]
        dn=(dun-np.einsum('nki,ni->nk',dun,N)[:,:,None]*N[:,None,:])/length[:,None,None]
        return newC+R*N,N,(dt+R*dn)*np.array([self.sp.V,TAU])[None,:,None]

    def raw_at(self,uv,derivative=False):
        if not derivative:raise ValueError('use world for true physical values')
        return self.world(uv)[2],None


def harmonic_at(obj,U,uv):
    loc=np.asarray(uv)
    i=np.searchsorted(obj.x,loc[0],side='right')-1
    j=np.searchsorted(obj.y,loc[1],side='right')-1
    ex=i*(len(obj.y)-1)+j
    z=(loc-obj.left[ex])/obj.scale[ex]
    nodes=np.r_[-1.,Legendre.basis(obj.p).deriv().roots(),1.]/2+.5
    poly=BarycentricInterpolator(nodes,np.eye(obj.p+1))
    return loc+np.outer(poly(z[0]),poly(z[1])).ravel()@U[obj.ids[ex]]


def evaluate(beta,xx,p,geom=False):
    radius,side,a,b=xx
    obj=HO.HighOrderEnergy(radius,side,beta,p,1)
    obj.field=Warped(obj.sp,beta,[a,b])
    order=max(8,p+4)
    U,res=obj.solve(order)
    E,area,M=obj.audit(U,order+2,modes)
    hx=harmonic_at(obj,U,[obj.sp.fixed,0])[0]
    hy=harmonic_at(obj,U,[.5,0])[1]/2
    M*=np.exp(-2j*np.pi*(modes@np.asarray([hx,hy])))
    row=dict(beta=beta,parameters=list(xx),area=area,hodge=E.tolist(),period=1/E[0,0],
             signed_moments=[M.real.tolist(),M.imag.tolist()],modes=modes.tolist(),residual=res)
    if geom:
        u=np.unique(np.r_[np.arange(128)/128,np.mod(np.r_[np.linspace(-.16,.16,45),np.pi+np.linspace(-.16,.16,45)]/TAU,1)])
        # Price every true transition in addition to the explicit periodic control grid.
        asx=np.unique(np.r_[np.arange(125)/125,obj.x,(obj.x[:-1]+obj.x[1:])/2])
        asx=asx[asx<1]
        uv=np.stack(np.meshgrid(asx,u,indexing='ij'),axis=-1).reshape(-1,2)
        X,N,T=obj.field.world(uv);scale=S.L/F.BaseArea(beta).P
        W,Ncheck=warped_six(obj.sp,beta,[a,b],uv)
        first_error=max(np.max(abs(W[:,0]-X)),np.max(abs(W[:,1:3]-T)),np.max(abs(Ncheck-N)))
        if first_error>3e-10:raise ArithmeticError(('independent six-jet identity',first_error))
        G=T@T.swapaxes(-1,-2)
        second=-np.einsum('nj,nkj->nk',N,W[:,3:6])
        II=second[:,[0,1,1,2]].reshape(-1,2,2)
        inv=np.linalg.inv(np.linalg.cholesky(G))
        kk=np.linalg.eigvalsh(inv@II@inv.swapaxes(-1,-2))/scale
        X*=scale
        tree=cKDTree(X)
        rw=.993348;ball=1e10
        for k in (-1,1):
            ds,nn=tree.query(X+k*rw*N,k=8)
            ds=np.where(nn==np.arange(len(X))[:,None],np.inf,ds)
            ball=min(ball,float(ds.min())-rw)
        opp,nn=cKDTree(X-rw*N).query(X+rw*N,k=8)
        opp=np.where(nn==np.arange(len(X))[:,None],np.inf,opp)
        dia=0.
        for j in range(0,len(X),320):dia=max(dia,float(np.max(cdist(X[j:j+320],X))))
        row.update(held_kappa_range=[float(kk.min()),float(kk.max())],finite_ball_margin=ball,
                   finite_opposite_margin=float(opp.min()-2*rw),finite_diameter=dia,
                   stations=len(X),independent_first_jet_error=first_error,second_order_geometry='complete analytic position, tangent and curvature jets')
        np.savez_compressed(Path('result')/f'complete-physical-warped-field-{p}-{beta:.6f}.npz',native_six=W*scale,N=N,uv=uv,
                            canonical_potential=U,hodge=E,principal=kk,raw_II=II*scale)
    return row,obj,U


def main():
    start=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    a0=F.BaseArea(0.);A0=2*(a0.side(F.SIDE0)+a0.bend(F.BASE_B));At=A0+2*S.L*F.ELL
    xbase=np.array([F.BASE_B,F.SIDE0,0.,0.])
    base,_,_=evaluate(0.,xbase,4)
    zeroamp=np.asarray(base['signed_moments'])[1,:2]
    rows=[];store={};last=xbase
    for frac in (.25,.5,.75,1.):
        beta=S.BETA*frac;scale=S.L/F.BaseArea(beta).P
        cache={}
        def real(x,p=4):
            key=tuple(x)
            if key not in cache:cache[key]=evaluate(beta,x,p)[0]
            return cache[key]
        def loss(x):
            z=real(x)
            return np.r_[((z['area']*scale**2)-(base['area']))/100,
                         70*(z['period']-base['period']),np.asarray(z['signed_moments'])[1,:2]-zeroamp]
        if frac==.25:orig=xbase.copy()
        else:orig=last.copy()
        start_loss=loss(orig)
        hstep=np.array([.000018,.000055,.000012,.000012])
        def jac(x):
            # Fixed physical scales, including at coefficients exactly zero.
            f0=loss(x)
            return np.column_stack([(loss(x+np.eye(4)[j]*h)-f0)/h for j,h in enumerate(hstep)])
        fit=least_squares(loss,orig,jac=jac,bounds=([2.104,.33,-.16,-.16],[2.161,.52,.16,.16]),max_nfev=18,
                          diff_step=2e-4,x_scale=[.03,.11,.05,.07],ftol=5e-10,xtol=2e-9,gtol=3e-10)
        last=fit.x;new=real(last);new['fraction']=frac;new['initial_loss']=start_loss.tolist();new['final_loss']=fit.fun.tolist()
        new['calls']=len(cache);rows.append(new)
        print('REAL_ODD_DENSITY_CONTROL',json.dumps(new),flush=True)
        np.savez_compressed(out/'retained-real-odd-control-parameters.npz',t=[z['fraction'] for z in rows],values=[z['parameters'] for z in rows])
        (out/'true-odd-mode-physical-torus-controls.json').write_text(json.dumps(dict(base=base,train=rows),indent=2)+'\n')
    fine0,_,_=evaluate(0.,xbase,6,True);fine,obj,U=evaluate(S.BETA,last,6,True)
    print('HELD_TRUE_ODD_MODES',json.dumps(dict(initial=fine0,terminal=fine)),flush=True)
    (out/'independent-real-odd-mode-controls.json').write_text(json.dumps(dict(initial=fine0,terminal=fine),indent=2)+'\n')
    np.savez_compressed(out/'last-true-odd-controlled-harmonic-candidate.npz',coeff=last,potential=U,x=obj.x,y=obj.y)
    print('ODD_WORLD_END',time.monotonic()-start,flush=True)


if __name__=='__main__':main()
