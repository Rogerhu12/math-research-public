"""Physical threefold polar disk with the same full meridian cut two-jet as the indicated G branch."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.linalg import solve
from scipy.special import eval_jacobi, roots_legendre
from regular_cap_darboux import Discretization,digest,write
R=.3
W=.04
def profile(r):
    x=r/R;s=x*x
    return W*x*(15-24*s+10*s*s),W/R*(15-72*s+50*s*s),W/R**2*x*(-144+200*s)
def power(x,m):
    if m<0:return np.zeros_like(x)
    return x**m
class ThreefoldGrid(Discretization):
    def __init__(self,s,weights,M,n,angles):
        x=np.sqrt(s);self.r=R*x[:,None];self.modes=M;self.orders=3*np.arange(M+1)
        self.n=n;self.angles=angles;self.w,self.wp,_=profile(self.r);self.E=1+self.w**2
        self.k=self.w*self.wp/(self.r*self.E)
        th=2*np.pi*np.arange(angles)/angles
        self.co=np.cos(self.orders[:,None]*th);self.si=np.sin(self.orders[:,None]*th)
        self.proj=self.co.T*np.r_[1.,np.full(M,2.)]/angles
        self.val=[];self.dr=[];self.drr=[];self.test=[];self.lift=[]
        for m in self.orders:
            s0=power(x,m);s1=m*power(x,m-1)/R;s2=m*(m-1)*power(x,m-2)/R**2
            T=[];Tp=[];Tpp=[]
            for j in range(n):
                fac=np.sqrt(m+2*j+1.);xp=2*s-1
                P=fac*eval_jacobi(j,0,m,xp)
                Ds=fac*(j+m+1)*eval_jacobi(j-1,1,m+1,xp) if j else np.zeros_like(x)
                Dss=fac*(j+m+1)*(j+m+2)*eval_jacobi(j-2,2,m+2,xp) if j>=2 else np.zeros_like(x)
                T.append(s0*P);Tp.append(s1*P+2*x*s0*Ds/R)
                Tpp.append(s2*P+(4*x*s1/R+2*s0/R**2)*Ds+4*s*s0*Dss/R**2)
            T,Tp,Tpp=(np.stack(row,axis=1) for row in (T,Tp,Tpp))
            self.test.append((weights[:,None]*T).T);self.val.append((1-s[:,None])*T)
            self.dr.append((1-s[:,None])*Tp-2*x[:,None]*T/R)
            self.drr.append((1-s[:,None])*Tpp-4*x[:,None]*Tp/R-2*T/R**2)
            self.lift.append([s0,s1,s2])
        self.val=np.asarray(self.val);self.dr=np.asarray(self.dr);self.drr=np.asarray(self.drr);self.lift=np.asarray(self.lift)
def grid(M,n,extra=0):
    q,w=roots_legendre(max(2*n+3*M+16+extra,90));return ThreefoldGrid((1+q)/2,w/2,M,n,12*M+12+extra*2)
def radial(g,b,H):
    return [np.einsum('mij,mj->im',V,b)+g.lift[:,i,:].T*H for i,V in enumerate([g.val,g.dr,g.drr])]
def evaluate(H0,M,n,parent=None):
    H=np.zeros(M+1);H[1:len(H0)+1]=H0
    b=np.zeros((M+1,n))
    if parent is not None:
        m1,n1=parent.shape;assert m1<=M+1 and n1<=n;b[:m1,:n1]=parent
    d=grid(M,n);history=[]
    for it in range(12):
        F,full,fields,h=d.residual(b,H);norm=float(abs(F).max());history.append(norm)
        if norm<3e-13:break
        dx=solve(d.jacobian(fields),-F.ravel()).reshape(b.shape)
        for k in range(18):
            cand=b+2**(-k)*dx;rv,_,f,_=d.residual(cand,H)
            if f[-1].min()>0 and f[2].min()>0 and abs(rv).max()<norm:b=cand;break
        else:raise ValueError('Threefold Newton failed '+str(history))
    else:raise ValueError('Threefold Newton limit')
    A=d.jacobian(fields);B=d.jacobian(fields,boundary=True)[:,1:25];V=solve(A,-B)
    linres=float(abs(A@V+B).max()/abs(B).max());V=V.reshape(M+1,n,24)
    radii=np.r_[R,.15,.075,.03,.015,.0075,.003,.0015,.00075]
    e=ThreefoldGrid((radii/R)**2,np.ones(len(radii)),M,n,12*M+12)
    u,ur,urr=radial(e,b,H);S=np.einsum('mj,mjh->mh',e.dr[:,0,:],V)+e.lift[:,1,0,None]*np.eye(M+1)[:,1:25]
    fine=grid(M,n,32);rf,ff,ef,v=fine.residual(b,H)
    a,bc,c,fr,ft,D=ef;hr=a/fine.E/np.sqrt(D);ht=c/np.sqrt(D);cross=bc/np.sqrt(fine.E*D)
    curvature=float(np.max((abs(hr+ht)+np.hypot(hr-ht,2*cross))/2))
    inner=[]
    for i,r in enumerate(radii):
        w,wp,wpp=profile(r);inner.append(dict(r=float(r),w=float(w),wp=float(wp),wpp=float(wpp),H3=float(u[i,1]),Hr3=float(ur[i,1]),
            H6=float(u[i,2]),H3_over_r_w=float(u[i,1]/(r*w)),max_all_nonzero_over_r_w=float(abs(u[i,1:]).max()/(r*w)),H3_over_r3=float(u[i,1]/r**3)))
    ret=dict(modes=M,radial=n,history=history,refined_projected_residual=float(abs(rf).max()),full_unprojected_sampled=float(abs(ff).max()),
        min_A=float((c*fine.r*fine.E/fine.w).min()),min_D=float(D.min()),formal_curvature=curvature,implicit_DN_residual=linres,
        cut_slope=ur[0].tolist(),cut_second=urr[0].tolist(),slope_J=S.tolist(),radii=inner)
    return b,H,ret
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['config','request','out']:p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True);req=json.loads(a.request.read_text());H=req['request']['height']
    assert len(H)==24 and abs(H[0]+2.98018263556791e-6)<1e-20 and abs(H[1]-3.656702881252629e-10)<1e-23
    assert json.loads(a.config.read_text())['angular_spacing']==3
    parent=None;rows=[]
    for M,n in [(24,14),(24,26),(36,30)]:
        parent,h,ret=evaluate(H,M,n,parent)
        f=a.out/('threefold-'+str(M)+'-'+str(n)+'.npz');np.savez_compressed(f,b=parent,H=h,metric=digest(a.config),source_request=digest(a.request))
        ret.update(field_sha256=digest(f),config_sha256=digest(a.config),request_sha256=digest(a.request))
        rows.append(ret);write(a.out/'return.json',rows)
        print(json.dumps(dict(modes=M,radial=n,history=ret['history'],full_F=ret['full_unprojected_sampled'],min_A=ret['min_A'],min_D=ret['min_D'],
            K=ret['formal_curvature'],D3=ret['slope_J'][1][0],D6=ret['slope_J'][2][1],slope3=ret['cut_slope'][1],
            normalized_H3=[[q['r'],q['H3_over_r_w']] for q in ret['radii']],field=digest(f),config_sha256=digest(a.config))))
if __name__=='__main__':main()
