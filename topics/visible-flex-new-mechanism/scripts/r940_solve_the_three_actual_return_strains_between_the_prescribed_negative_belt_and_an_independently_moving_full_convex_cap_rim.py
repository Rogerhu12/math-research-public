"""Fit three physical first strains on the actual strongcut return.

The upper datum is coupled to the entire original 244-vertex cap by its measured
Dirichlet response. A smooth inextensible cylindrical trace matches all 64
position-velocity samples. Its two radial derivatives follow the continuum
cylinder equations. This does not assert a smooth cap extension for the PL data.
"""
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly, BSpline
from scipy import sparse as sp
from scipy.sparse.linalg import splu
from scipy.optimize import lsq_linear
import cap

Y0,Y1=.30,1.34
L=cap.PERIOD
norm=lambda a:np.linalg.norm(a,axis=-1)
def peak(x):return float(np.max(abs(x),initial=0.))

def fd(a,k=1):
    n=len(a);om=2j*np.pi*np.fft.fftfreq(n,d=L/n)
    if k%2:om[n//2]=0.
    return np.fft.ifft(np.fft.fft(a,axis=0)*(om**k).reshape((-1,)+(1,)*(a.ndim-1)),axis=0).real

def periodic_hermite(s,derivatives):
    sample=np.arange(len(derivatives[0])+1)*L/len(derivatives[0])
    rows=np.stack([np.concatenate((a,a[:1]),axis=0) for a in derivatives],axis=1)
    poly=BPoly.from_derivatives(sample,rows)
    return [poly(s,nu=k) for k in range(4)]

def bottom(s,raw):
    # Store value, first and second s derivatives of each of V,V_y,V_yy.
    value=periodic_hermite(s,[raw[:,0],raw[:,2],raw[:,5]])[:3]
    first=periodic_hermite(s,[raw[:,1],raw[:,4],fd(raw[:,4])])[:3]
    second=periodic_hermite(s,[raw[:,3],fd(raw[:,3]),fd(raw[:,3],2)])[:3]
    return np.array([value,first,second])

def modes(s,order,d=0):
    a=2*np.pi*s[:,None]/L;f=np.arange(1,order+1)
    arg=a*f+d*np.pi/2;scale=(2*np.pi*f/L)**d
    cols=np.stack((np.cos(arg)*scale,np.sin(arg)*scale),axis=2).reshape(len(s),-1)
    return np.c_[np.ones(len(s)) if d==0 else np.zeros(len(s)),cols]

def top(s,src,order):
    base=src['arc'];ns=len(base);Bsmall=modes(base,order);m=Bsmall.shape[1]
    xyz=src['xyz'];rim=src['rim'];T0=src['transfer_horizontal']
    h=(T0@Bsmall).reshape(ns,2,m)
    set0=np.zeros((ns,3,m+3));set0[:,0,:m]=h[:,0];set0[:,2,:m]=h[:,1]
    set0[:,:,m]=[1,0,0];set0[:,:,m+1]=[0,0,1]
    set0[:,:,m+2]=np.cross(np.broadcast_to([0,1,0],(ns,3)),xyz[rim])
    def data(s):
        x,z,co,si,k,ks=cap.circle(s,0.)
        tan=np.stack((co,np.zeros(len(s)),si),axis=1)
        inward=np.stack((-si,np.zeros(len(s)),co),axis=1)
        # k=1/rho(theta), theta_s=k. Compute the smooth second curvature
        # derivative analytically so that the final boundary is C2.
        rho=1/k;rp=-22*64*si*co**63
        rpp=-22*64*(co**64-63*si**2*co**62)
        kss=3*rp**2/rho**5-rpp/rho**4
        return tan,inward,k,ks,kss
    tan,inn,k,_,_=data(base)
    a=np.einsum('nc,ncm->nm',tan,set0)
    ap=k[:,None]*np.einsum('nc,ncm->nm',inn,set0)
    A,A1,A2,A3=periodic_hermite(s,[a,ap,fd(ap),fd(ap,2)])
    T,N,k,kp,kpp=data(s)
    B,B1,B2,B3,B4=[np.pad(modes(s,order,d),((0,0),(0,3))) for d in range(5)]
    si=len(s);vec=lambda v,c:v[:,:,None]*c[:,None,:]
    def expand(t,t1,t2,c,c1,c2,b,b1,b2):
        C0=vec(T,t)+vec(N,c);C0[:,1]+=b
        x=t1-k[:,None]*c;z=c1+k[:,None]*t
        C1=vec(T,x)+vec(N,z);C1[:,1]+=b1
        C2=vec(T,t2-kp[:,None]*c-2*k[:,None]*c1-k[:,None]**2*t)+vec(N,c2+kp[:,None]*t+2*k[:,None]*t1-k[:,None]**2*c)
        C2[:,1]+=b2
        return [C0,C1,C2]
    def quotient(a,b,c):
        K=k[:,None];P=kp[:,None];PP=kpp[:,None]
        return a/K,b/K-a*P/K**2,c/K-2*b*P/K**2-a*PP/K**2+2*a*P**2/K**3
    C,C1,C2=quotient(A1,A2,A3);D,D1,D2=quotient(-B2,-B3,-B4)
    z=np.zeros_like(B)
    return np.array([expand(A,A1,A2,C,C1,C2,B,B1,B2),
                     expand(-B1,-B2,-B3,D,D1,D2,z,z,z),
                     np.zeros((3,si,3,m+3))])

def radial_hermite(y):
    eye=np.eye(6)
    f=BPoly.from_derivatives([Y0,Y1],[eye[:3],eye[3:]])
    return [f(y,d) for d in range(3)]

def boundary_fields(y,low,up):
    H=radial_hermite(y);m0=low.shape[-1];m1=up.shape[-1]
    fields=[]
    for dy,ds in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
        bot=np.einsum('ij,jscm->iscm',H[dy][:,:3],low[:,ds],optimize=True)
        top0=np.einsum('ij,jscm->iscm',H[dy][:,3:],up[:,ds],optimize=True)
        fields.append(np.concatenate((bot,top0),axis=-1))
    return fields

def frame(j):
    t=j[:,:,1:3];q1=t[:,:,0]/norm(t[:,:,0])[:,:,None]
    nn=np.cross(t[:,:,0],t[:,:,1]);nn/=norm(nn)[:,:,None]
    q=np.stack((q1,np.cross(nn,q1)),axis=2)
    A=np.linalg.inv(t@q.swapaxes(-1,-2));return q,A,nn

def prices(q,A):
    z=np.zeros(q.shape[:2]+(3,2,3))
    for a,b,k,c in ((0,0,0,1.),(0,1,1,np.sqrt(2)),(1,1,2,1.)):
        z[:,:,k]=c*(q[:,:,a,None,:]*A[:,:,b,:,None]+q[:,:,b,None,:]*A[:,:,a,:,None])
    return z

def radial(y,cells):
    base=np.unique(np.r_[np.linspace(Y0,Y1,cells+1),.34,.94,.98,1.22])
    knots=np.r_[[Y0]*5,base,[Y1]*5];M=len(knots)-6
    f=BSpline(knots,np.eye(M)[:,3:-3],5)
    return [sp.csr_matrix(f(y,d)) for d in range(3)],knots

def angular(s,na):
    p=5;n=len(s);u=s*na/L;f=BSpline.basis_element(np.arange(7),extrapolate=False)
    i=np.floor(u).astype(int)[:,None]-np.arange(6)[None];v=u[:,None]-i
    return [sp.csr_matrix((np.ravel(f(v,d)*(na/L)**d),(np.repeat(np.arange(n),6),(i%na).ravel())),
                          shape=(n,na)) for d in range(3)]

def influence(y,s,cells,na,ders):
    R,kn=radial(y,cells);S=angular(s,na)
    return [sp.kron(R[a],S[b],format='csr') for a,b in ders],kn

def solve(y,s,j,lower,upper,cells,na,step,weights,reg):
    jy=np.unique(np.r_[np.arange(0,len(y),step),len(y)-1]);js=np.arange(0,len(s),max(1,384//(2*na)))
    yy=y[jy];ss=s[js];jt=j[jy][:,js]
    Q,A,_=frame(jt);P=prices(Q,A).reshape(-1,3,2,3)
    edge=boundary_fields(yy,lower[:,:,js],upper[:,:,js])
    g=np.einsum('nkac,nacm->nkm',P,np.stack((edge[1],edge[2]),axis=2).reshape(-1,2,3,edge[0].shape[-1]),optimize=True)
    basis,kn=influence(yy,ss,cells,na,[(1,0),(0,1)])
    weight=np.broadcast_to(np.sqrt(np.gradient(yy)[:,None]/np.mean(np.gradient(yy))),jt.shape[:2]).ravel().copy()
    if weights is not None:weight*=weights[jy][:,js].ravel()
    cols=[]
    for c in range(3):
        cols.append(sp.vstack([basis[0].multiply((P[:,k,0,c]*weight)[:,None])+basis[1].multiply((P[:,k,1,c]*weight)[:,None]) for k in range(3)]))
    D=sp.hstack(cols,format='csc');F=(g*weight[:,None,None]).transpose(1,0,2).reshape(3*len(weight),-1)
    scale=np.maximum(np.sqrt(np.asarray(D.power(2).sum(axis=0)).ravel()),1.e-12)
    Du=D@sp.diags(1/scale)
    fac=splu((Du.T@Du+reg*sp.eye(Du.shape[1])).tocsc())
    inn=-fac.solve(Du.T@F)
    resid=np.vstack((F+Du@inn,np.sqrt(reg)*inn))
    m=resid.shape[1]-1
    # Tiny absolute regularization selects a bounded smooth rim in directions
    # which only move the cap by a near-rigid vertical displacement.
    end=lsq_linear(np.vstack((resid[:,1:],.002*np.eye(m))),np.r_[-resid[:,0],np.zeros(m)],
                   bounds=(np.r_[np.full(9,-45.),np.full(m-9,-5.)],np.r_[np.full(9,45.),np.full(m-9,5.)]),tol=5.e-11)
    coef=np.r_[1.,end.x];interior=(inn@coef/scale).reshape(3,-1).T
    return interior,coef,kn

def actual(y,s,j,low,upper,coef,interior,cells,na):
    bc=boundary_fields(y,np.einsum('abcim,m->abci',low,coef[:low.shape[-1]])[...,None],
                       np.einsum('abcim,m->abci',upper,coef[low.shape[-1]:])[...,None])
    basis,_=influence(y,s,cells,na,[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)])
    U=np.stack([e.sum(axis=-1)+(P@interior).reshape(len(y),len(s),3) for e,P in zip(bc,basis)],axis=2)
    Q,A,n=frame(j);dU=A@U[:,:,1:3]
    dG=Q@dU.swapaxes(-1,-2)+dU@Q.swapaxes(-1,-2)
    ev=np.max(abs(np.linalg.eigvalsh(dG)),axis=-1)
    dN=-np.einsum('ysic,ysi->ysc',Q,np.einsum('ysic,ysc->ysi',dU,n))
    b0=np.einsum('ysic,ysc->ysi',j[:,:,[3,4,4,5]],n).reshape(len(y),len(s),2,2)
    db=(np.einsum('ysic,ysc->ysi',U[:,:,[3,4,4,5]],n)+np.einsum('ysic,ysc->ysi',j[:,:,[3,4,4,5]],dN)).reshape(*b0.shape)
    b=A@b0@A.swapaxes(-1,-2);db=A@db@A.swapaxes(-1,-2)-(dG@b+b@dG)/2
    return U,ev,dG,db,dN

def main():
    out=Path('out');out.mkdir(exist_ok=True)
    st=np.load('initial.npz');hard=np.load('hard.npz');src=np.load('rim.npz')
    y0=st['y'];j0=st['jets'];idx=np.flatnonzero(np.r_[True,np.diff(y0)>1.e-7]&(y0>=Y0-1.e-9)&(y0<=Y1+1.e-9));y=y0[idx].copy();y[0]=Y0;y[-1]=Y1
    sk=np.arange(384)*(len(st['s'])//384);s=st['s'][sk];j=j0[idx][:,sk];del j0
    old=hard['hard_rim'];low=bottom(s,old)
    allsteps={}
    for k,(cells,na,order,step,reg) in enumerate(((9,24,5,4,1.e-7),(15,48,8,3,2.e-8),(20,72,10,2,1.e-8))):
        up=top(s,src,order);m=low.shape[-1]
        active=1+2*order;Bs=modes(src['arc'],order)
        ringidx=np.arange(64)*(len(s)//64)
        Xm=src['xyz'];ri=src['rim'];HB=src['transfer_horizontal']@Bs
        actualH=up[0,0,ringidx][:,[0,2],:active].reshape(128,active)
        rim_match=peak(actualH-HB)
        weights=None
        for it in range(2):
            interior,c,kn=solve(y,s,j,low,up,cells,na,step,weights,reg)
            U,e,dg,db,dn=actual(y,s,j,low,up,c,interior,cells,na)
            W=c[m:m+active];capv=(src['transfer_all']@(Bs@W)).reshape(-1,3)
            capv+=np.array([c[-3],0,c[-2]])+c[-1]*np.cross(np.broadcast_to([0.,1.,0.],Xm.shape),Xm)
            V=U[-1,ringidx,0]
            row=dict(angular_modes=order,angular_basis=na,radial_base=cells,fit_stride=step,
                regular_sites=int(e.size),rms=float(np.sqrt(np.mean(e**2))),peak=peak(e),
                worst_material=[float(y[np.unravel_index(np.argmax(e),e.shape)[0]]),float(s[np.unravel_index(np.argmax(e),e.shape)[1]])],
                outer_strain=peak(e[-1]),hard_strain=peak(e[0]),hard_six_from_retained=peak(U[0]-np.einsum('nkcm,m->nkc',old,c[:m])),
                rim_value_vs_PL=peak(V-capv[ri]),all_basis_at_rim_vs_PL=rim_match,vertical_rim=peak(Bs@W),
                max_velocity=peak(U[:,:,0]),max_normal_velocity=peak(dn),
                absolute_dB_tangent_frame=peak(np.linalg.eigvalsh(db)),half_weak_diameter=float((V[0,2]-V[32,2])*np.sign(Xm[ri[0],2]-Xm[ri[32],2])/2),
                cap_edge_metric=peak(src['all_edge_matrix']@capv.ravel()),waist_coefficients=c[:m].tolist(),rim_B_coefficients=W.tolist())
            allsteps[f'{k}-{it}']=row
            np.savez_compressed(out/f'full-moving-return-{k}-{it}.npz',s=s,y=y,six=U,deltaG=dg,deltaShape=db,
                       deltaN=dn,cap_xyz=Xm,cap_faces=src['faces'],cap_velocity=capv,weights=c,
                       interior=interior,knots=kn,curved_smooth_rim=U[-1],hard_seam=U[0],initial_return=j)
            (out/'physical-return-dirichlet-comparison.json').write_text(json.dumps(allsteps,indent=2))
            print('FITTED_PHYSICAL_RETURN_WITH_CAP_TRACE',k,it,json.dumps(row),flush=True)
            weights=np.clip((e/max(float(np.mean(e)),1.e-7))**.40,.35,4.5)
if __name__=='__main__':main()
