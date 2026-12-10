"""Complete initial polar-dual Jacobi spectrum on the actual R1600 sphere."""
import os,json
from pathlib import Path
import numpy as np
from scipy.special import lpmv,gammaln
import d4 as phys

def radial(n):
    z,w=np.polynomial.legendre.leggauss(n)
    cells=np.sort(np.r_[0.,np.exp(-phys.B*np.array([.35,.72,1.1,1.4,1.7,2.,2.4,2.8,3.4,4.2,5.5,7.5])),1.])
    y=np.concatenate([(a+b+(b-a)*z)/2 for a,b in zip(cells[:-1],cells[1:])])
    weight=np.concatenate([(b-a)*w/2 for a,b in zip(cells[:-1],cells[1:])])
    return y,weight
def harmonic_values(mu,st,theta,maxl):
    fields=[];degrees=[]
    for l in range(0,maxl+1,2):
        ll=l*(l+1)
        for m in range(0,l+1,2):
            norm=np.sqrt((2*l+1)*(1+int(m>0))/(4*np.pi))*np.exp((gammaln(l-m+1)-gammaln(l+m+1))/2)
            p=norm*lpmv(m,l,mu)
            lower=norm*lpmv(m,l-1,mu) if m<l else np.zeros_like(mu)
            dp=(l*mu*p-(l+m)*lower)/st
            cs=np.cos(m*theta);sn=np.sin(m*theta)
            y=p*cs
            dy=dp*cs
            azaz=-m*m*y/st**2+mu*dy/st
            cross=-m*sn*(dp-mu*p/st)/st
            fields.append([y,(-ll+1)*y-azaz,cross,azaz+y])
            degrees.append((l,m))
    return np.array(fields).transpose(1,2,0),np.array(degrees)
def endpoints(maxl):
    values,deg=harmonic_values(np.zeros(2),np.ones(2),np.array([0.,np.pi/2]),maxl)
    return values[0,0]-values[0,1]
def data(maxl,nrad,nq,shift):
    y,dy=radial(nrad);q=(np.arange(nq)+shift)*np.pi/(2*nq)
    x=-np.log(y)/phys.B
    F,U,V,XX,XQ,QQ=phys.world(x,q,phys.e)
    minus=phys.world(x,q,-phys.e)[0]
    rho=np.linalg.norm(F,axis=-1);normal=np.cross(V,U)
    da=np.linalg.norm(normal,axis=-1);normal/=da[...,None]
    p=phys.dot(F,normal);H=np.hypot(F[...,0],F[...,1]);h0=F[...,0]/H;h1=F[...,1]/H
    cs=F[...,2]/rho;sn=H/rho;theta=q[None,:]+np.arctan2(F[...,1],F[...,0])
    et=np.stack([cs*h0,cs*h1,-sn],axis=-1)
    ea=np.stack([-h1,h0,np.zeros_like(h0)],axis=-1)
    J=np.stack([np.stack([phys.dot(T,et)/rho,phys.dot(T,ea)/rho],axis=-1) for T in (U,V)],axis=-2)
    b0,b1,b2=(-phys.dot(T,normal)/(rho*p) for T in (XX,XQ,QQ))
    M=np.stack([np.stack([b0,b1],axis=-1),np.stack([b1,b2],axis=-1)],axis=-2)
    inv=np.linalg.inv(J);ab=inv@M@inv.transpose(0,1,3,2)
    dw=(8*dy*np.pi/(2*nq)/(phys.B*y))[:,None]*p*da/rho**3
    radius_difference=(np.linalg.norm(minus,axis=-1)-rho).ravel()
    h,deg=harmonic_values(cs.ravel(),sn.ravel(),theta.ravel(),maxl)
    Y,A,Q,C=h
    strong=ab[...,1,1].ravel()[:,None]*A-2*ab[...,0,1].ravel()[:,None]*Q+ab[...,0,0].ravel()[:,None]*C
    w=dw.ravel();bw=w/rho.ravel()
    weak=(A.T@(bw[:,None]*C)+C.T@(bw[:,None]*A)-2*Q.T@(bw[:,None]*Q))
    true=Y.T@(w[:,None]*strong)
    mass=Y.T@(w[:,None]*Y)
    normal=strong.T@(w[:,None]*strong)
    dif=Y.T@(w*radius_difference)
    out=dict(degrees=deg,weak=(weak+weak.T)/2,true=true,mass=mass,normal=normal,
             area=float(w.sum()),span=dif,rho=[float(rho.min()),float(rho.max())],
             pmin=float(p.min()),shape=[float(np.linalg.eigvalsh(ab).min()),float(np.linalg.eigvalsh(ab).max())])
    return out,h,strong,w
def quant(c,h,S,w,dif,axis):
    f=h[0]@c;v=S@c
    a,b,cc=(h[k]@c for k in (1,2,3))
    shape=.5*abs(a+cc)+np.hypot(.5*(a-cc),b)
    return dict(weak_radius_l2=float(np.sqrt(np.dot(w,f*f))),strong_l2=float(np.sqrt(np.dot(w,v*v))),
                strong_sup=float(np.max(abs(v))),spherical_shape_sup=float(shape.max()),
                radius_sup=float(np.max(abs(f))),waist_derivative=float(axis@c),stroke_overlap=float(dif@c))
def main():
    word=os.environ['DUAL_WORD']
    cap,ng,nq,ga,qa={'primary':(28,9,100,13,133),'higher':(44,12,155,16,185)}[word]
    orig,H,S,w=data(cap,ng,nq,.5)
    del H,S,w
    audit,H,S,w=data(cap,ga,qa,.5)
    phi=endpoints(cap);deg=orig['degrees'];doc=[];saved={}
    for l in [4,8,12,20,28,36,44]:
        if l>cap:continue
        n=int(np.count_nonzero(deg[:,0]<=l));ax=phi[:n]
        W=orig['weak'][:n,:n];M=orig['mass'][:n,:n]
        eig,V=np.linalg.eigh(W);ix=np.argsort(abs(eig))[:4]
        G=orig['normal'][:n,:n];sv,B=np.linalg.eigh((G+G.T)/2);mask=sv>1e-14*sv.max()
        basis=B[:,mask];u=basis@((basis.T@ax)/sv[mask])
        norm=float(ax@u);assert norm>0
        c=u/norm;saved['minimum_'+str(l)]=c;saved['eigen_'+str(l)]=V[:,ix]
        hh=H[:,:,:n];ss=S[:,:n];diff=audit['span'][:n]
        d=dict(l=l,modes=n,solid_angle=[orig['area'],audit['area']],initial_support=audit['pmin'],
            polar_shape=audit['shape'],mass_defect=float(np.max(abs(M-np.eye(n)))),
            dual_matrix_identity=float(np.max(abs(orig['true'][:n,:n]-W))),
            refined_identity=float(np.max(abs(audit['true'][:n,:n]-audit['weak'][:n,:n]))),
            matrix_change=float(np.max(abs(audit['weak'][:n,:n]-W))),
            min_clock=quant(c,hh,ss,w,diff,ax),least_eigen=[])
        for j in ix:
            d['least_eigen'].append(dict(value=float(eig[j]),field=quant(V[:,j],hh,ss,w,diff,ax)))
        print('TRUE_INITIAL_POLAR_DUAL',json.dumps(d,allow_nan=False),flush=True)
        doc.append(d);Path('polar_dual.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
        np.savez_compressed('polar_dual.npz',**saved)
if __name__=='__main__':main()
