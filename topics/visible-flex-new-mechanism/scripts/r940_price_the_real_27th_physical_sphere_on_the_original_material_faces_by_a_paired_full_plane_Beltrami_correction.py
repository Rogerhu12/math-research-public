"""Reuse the true 26th chart and degree-18 state, then solve only the actual 27th Beltrami increment."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import Delaunay

from moving_whole_parent import triangles
from refined_whole_parent import harmonics
from physical_mu_nodes import true_transform
from disk_plane_operators import modes, matrices, grid, apply_block


def emit(key,**data):
    print(key,json.dumps(data,allow_nan=False),flush=True)


def dot(a,b):return np.sum(a*b,axis=-1)


def physical_metric(X,w):
    jac=np.stack([w[:,1:3].real,w[:,1:3].imag],axis=1)
    g=np.einsum('niz,nia->naz',X[:,1:3],np.linalg.inv(jac))
    E=dot(g[:,0],g[:,0]);G=dot(g[:,1],g[:,1]);F=dot(g[:,0],g[:,1])
    a=np.linalg.norm(np.cross(g[:,0],g[:,1]),axis=1)
    return (E-G+2j*F)/(E+G+2*a),a


def on_plane(v,delta,r,c,queries):
    result=[np.empty_like(q) for q in queries]
    for j,cc in enumerate((1j*c,-1j*c)):
        take=abs(v-cc)<abs(v+cc)
        edge=cc+r*np.exp(2j*np.pi*np.arange(2048)/2048)
        x=np.r_[v[take],edge];values=np.r_[delta[take],np.zeros(len(edge),complex)]
        M=Delaunay(np.c_[x.real,x.imag])
        for w,o in zip(queries,result):
            t=np.c_[w[j].real,w[j].imag];k=M.find_simplex(t,tol=3e-10)
            if np.any(k<0):raise ArithmeticError('outside increment disk')
            tr=M.transform[k];lam=np.einsum('nij,nj->ni',tr[:,:2],t-tr[:,2])
            out=np.sum(values[M.simplices[k]]*np.c_[lam,1-lam.sum(axis=1)],axis=1)
            o[j]=out
    return result


def increment(mu,delta,p0,r,c,mod):
    w,wt=grid(64,256,r,c);m=len(mod);T=np.empty((2*m,2*m),complex);hh=np.empty((2,m),complex)
    for k,cc in enumerate((1j*c,-1j*c)):
        z=matrices((w[k]-cc)/r,mod,True,'source')
        adj=z.conj().T*wt[None,:];bp=np.zeros(len(wt),complex)
        for j,cc0 in enumerate((1j*c,-1j*c)):
            b=matrices((w[k]-cc0)/r,mod,k==j,'B');bp+=b@p0[j]
            T[k*m:(k+1)*m,j*m:(j+1)*m]=(adj*(mu[k]+delta[k])[None,:])@b
        hh[k]=adj@(delta[k]*(1+bp))
    pp=np.linalg.solve(np.eye(2*m)-T,hh.ravel())
    return pp.reshape(2,m),float(np.linalg.norm(pp-T@pp-hh.ravel())),float(np.linalg.norm(T,2))


def paired_residual(mu,du,p,dp,r,c,mod):
    w,wt=grid(96,384,r,c);val=np.zeros(3)
    for j,cc in enumerate((1j*c,-1j*c)):
        for st in range(0,len(wt),2048):
            sl=slice(st,st+2048);z=w[j,sl];base=mu[j,sl];d=du[j,sl]
            Z=matrices((z-cc)/r,mod,True,'source')
            a=Z@p[j];da=Z@dp[j]
            bp=np.zeros(len(z),complex);bd=np.zeros_like(bp)
            for k,cc0 in enumerate((1j*c,-1j*c)):
                B=matrices((z-cc0)/r,mod,k==j,'B');bp+=B@p[k];bd+=B@dp[k]
            rb=a-base*(1+bp);rd=da-(base+d)*bd-d*(1+bp)
            for i,ee in enumerate((rb,rd,rb+rd)):val[i]+=np.dot(wt[sl],abs(ee)**2)
    return np.sqrt(np.pi*r*r*val)


class CauchyPolynomial:
    def __init__(self,c,r,mod,coef):
        self.c=c;self.r=r;self.inside=[];self.outside=[]
        N=mod[-1][0];NN=N+2
        for weights in coef:
            a=np.zeros((NN,NN),complex);b=np.zeros(NN,complex)
            for v,(_,_,terms) in zip(weights,mod):
                for m,n,x in terms:
                    cv=v*x*r/(n+1);a[m,n+1]+=cv
                    if m>n:a[m-n-1,0]-=cv
                    else:b[n+1-m]+=cv
            self.inside.append(a);self.outside.append(b)
    def __call__(self,w):
        ans=np.zeros(len(w),complex)
        for i,cc in enumerate((1j*self.c,-1j*self.c)):
            u=(w-cc)/self.r;ok=(abs(u)<=1)
            if np.any(ok):
                z=u[ok];t=np.zeros(len(z),complex)
                for row in self.inside[i][::-1]:
                    ind=np.flatnonzero(row)
                    t*=z
                    if len(ind):t+=np.polynomial.polynomial.polyval(z.conj(),row[:ind[-1]+1])
                ans[ok]+=t
            if np.any(~ok):ans[~ok]+=np.polynomial.polynomial.polyval(1/u[~ok],self.outside[i])
        return ans


def to_sphere(f,a,b):
    n=f-a;x=n-1j*b;y=b-1j*n;d=abs(x)**2+abs(y)**2;o=x*np.conj(y)
    return np.stack([2*o.real,2*o.imag,abs(x)**2-abs(y)**2],axis=1)/d[:,None]


def seed_value(q,t):
    good=q[:,1]>=0
    a=np.where(good,q[:,0]+1j*q[:,2],1-q[:,1])
    b=np.where(good,1+q[:,1],q[:,0]-1j*q[:,2])
    den=a+1j*b
    if np.min(abs(den))<1e-15:raise ArithmeticError('quadrature touches the source vertex')
    return 1j*t*(a-1j*b)/den


def moments_world(X,Y,Q,qlambda,faces,r,c,P,mod,p0,dp):
    t=np.pi/P;ca=CauchyPolynomial(c,r,mod,p0);da=CauchyPolynomial(c,r,mod,dp)
    m=np.array([0,t,-t],complex)
    anchors=m+ca(m);anchors1=anchors+da(m)
    # Check fast inside/outside polynomial formulas against the uncontracted original complex modal implementation.
    probe=np.r_[1j*c+r*(.2+.3j),-1j*c+r*(.6-.1j),m,3+.05j]
    exact=apply_block(probe,c,r,mod,p0,'C')
    if np.max(abs(ca(probe)-exact))>3e-9:raise ArithmeticError('aggregated Cauchy polynomial')
    a0,a1=anchors[0],anchors1[0];b0=anchors[1]-a0;b1=anchors1[1]-a1
    quad=[(np.ones(3)/3,.225)]
    for a,b,wt in [(.059715871789770,.470142064105115,.132394152788506),(.797426985353087,.101286507323456,.125939180544827)]:
        for j in range(3):
            bq=np.full(3,b);bq[j]=a;quad.append((bq,wt))
    mom=np.zeros((2,2,49));areas=np.zeros((2,2));max_density_ratio=0
    # Each numerical quadrature point uses the same material barycentric coordinates before and after the actual physical step.
    for start in range(0,len(faces),4096):
        f=faces[start:start+4096];xx=X[f];yy=Y[f];qq=Q[f]
        at0=.5*np.linalg.norm(np.cross(xx[:,1]-xx[:,0],xx[:,2]-xx[:,0]),axis=1)
        at1=.5*np.linalg.norm(np.cross(yy[:,1]-yy[:,0],yy[:,2]-yy[:,0]),axis=1)
        detq=.5*abs(dot(qq[:,0],np.cross(qq[:,1],qq[:,2])))
        for bc,wt in quad:
            q=np.einsum('j,fjk->fk',bc,qq);length=np.linalg.norm(q,axis=1);q/=length[:,None]
            w=seed_value(q,t);f0=w+ca(w);f1=f0+da(w)
            for j,(fy,A,B,T) in enumerate(((f0,a0,b0,at0),(f1,a1,b1,at1))):
                U=to_sphere(fy,A,B)
                aa=np.stack([T,detq/length**3*(qlambda[j][f]@bc)])*wt
                areas[j]+=aa.sum(axis=1)
                for i,v,_ in harmonics(U,6,False):mom[j,:,i]+=aa@v
    ww=np.array([np.exp(-.09*l*l)/(1+l)**2*(m!=0) for l in range(7) for m in range(-l,l+1)])
    J=.5*np.sum(mom**2*ww,axis=2)
    return mom,dict(J_by_state_and_area_rule=J.tolist(),change_by_area_rule=(J[1]-J[0]).tolist(),area_by_state_and_rule=areas.tolist(),
                    b_abs=[float(abs(b0)),float(abs(b1))],fourth_anchor_error=[float(abs((anchors[2]-a0)/b0+1)),float(abs((anchors1[2]-a1)/b1+1))])
def record_original_rows(root, nr):
    for file in sorted(root.rglob('*.npz')):
        with np.load(file) as z:
            needed=('upper_wall_y','upper_core_height','top_inward_radius_coordinate')
            if not all(k in z.files for k in needed):continue
            arrays=[np.asarray(z[k]).ravel() for k in needed]
            if sum(map(len,arrays))!=(nr+1)//2:continue
            out=[]
            for physical_row in [157,158,159,160]:
                k=(nr-1)//2-physical_row;at=k
                for j,v in enumerate(arrays):
                    if at<len(v):
                        out.append(dict(row=physical_row,upper_index=k,component=needed[j],component_index=at,value=float(v[at])));break
                    at-=len(v)
            emit('ACTUAL_ORIGINAL_ROW_PARTITION',file=file.name,part_lengths=list(map(len,arrays)),rows=out)
            return
    emit('ORIGINAL_ROW_PARTITION_FIELDS_NOT_CARRIED',required=['upper_wall_y','upper_core_height','top_inward_radius_coordinate'],rows=[157,158,159,160])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:
        Xr=z['world_six_global_rows'];Xp=z['pole_six'];qr=z['Q_six_global_rows'];qp=z['Q_pole_six']
        P=float(z['period'])
    with np.load(next(root.rglob(cfg['new_member']))) as z:
        Yr=z['world_six_global_rows'];Yp=z['pole_six']
        diff=np.max(abs(z['Q_six_global_rows']-qr),axis=(0,1,3));pdiff=np.max(abs(z['Q_pole_six']-qp),axis=(0,2))
    nq=qr.shape[0]*qr.shape[1];nr,na=qr.shape[:2]
    record_original_rows(root,nr)
    X=np.concatenate([Xr.reshape(-1,6,3),Xp]);Y=np.concatenate([Yr.reshape(-1,6,3),Yp]);Q=np.concatenate([qr.reshape(-1,6,3),qp])
    first=int(np.argmin(np.linalg.norm(Xp[:,0]-Xr[0,:,0].mean(axis=0),axis=1)))
    faces=triangles(nr,na);faces[faces==nq]=-1-first;faces[faces==nq+1]=-2+first
    # Temporary negative ids encode the two original, unsorted regular pole rows.
    nf=faces<0;faces[nf]=nq-1-faces[nf]
    del Xr,Yr,qr,Xp,Yp,qp
    with np.load(next(root.rglob('true-material-stations-two-disk-world-Beltrami-and-six-jet-plane-derivatives.npz'))) as z:
        ids=z['raw_flat_ids'];base=z['mu'];v=z['w'];r=float(z['exact_disk_radius']);c=float(z['exact_center_abs'])
    wc=true_transform(Q[ids],ids,-1j,2*np.pi/P)
    if np.max(abs(wc[:,0]-v))>1e-12:raise ArithmeticError('changed common meromorphic seed')
    ms0,dens0=physical_metric(X[ids],wc);ms1,dens1=physical_metric(Y[ids],wc)
    if np.max(abs(base-ms0))>1e-11:raise ArithmeticError('26 base Beltrami coefficient')
    du=ms1-ms0
    k0=float(np.max(abs(base)));k1=float(np.max(abs(ms1)));duinf=float(np.max(abs(du)))
    ah=np.ones(len(Q),bool);ah[ids]=False
    if np.max(abs(X[ah,0]-Y[ah,0]))>1e-12:raise ArithmeticError('hard cylinder changed')
    emit('TWO_ACTUAL_PHYSICAL_STATES_SAME_MATERIAL_SPHERE_CHART',Q_row_slot_diff=diff.tolist(),Q_pole_slot_diff=pdiff.tolist(),
         world_displacement=float(np.linalg.norm(Y[:,0]-X[:,0],axis=1).max()),raw_base_mu_diff=float(np.max(abs(base-ms0))),
         max_mu0=k0,max_mu1=k1,max_mu_increment=duinf,max_density_relative_increment=float(np.max(abs(dens1/dens0-1))))
    del wc,ms0,ms1,base
    maps=[grid(nr,na,r,c)[0] for nr,na in ((64,256),(96,384))]
    d64,d96=on_plane(v,du,r,c,maps)
    with np.load(next(root.rglob('three-exact-disk-quadratures-of-the-two-physical-Beltrami-coefficient-reconstructions.npz'))) as z:
        mu64=np.stack([z[f'mu_aff_{k}-64-256'].ravel() for k in (0,1)]);mu96=np.stack([z[f'mu_aff_{k}-96-384'].ravel() for k in (0,1)])
    with np.load(next(root.rglob('two-true-disk-polynomial-and-registered-moments-degree-18.npz'))) as z:p0=z['coef']
    mod=modes(18);dp,lin_res,operator=increment(mu64,d64,p0,r,c,mod)
    R=paired_residual(mu96,d96,p0,dp,r,c,mod)
    E0=R[0]/(1-k0);Echange=(R[1]+duinf*E0)/(1-k1)
    rr=dict(linear_residual=lin_res,operator=operator,base_integrated_R=float(R[0]),increment_integrated_R=float(R[1]),
        new_integrated_R=float(R[2]),two_separate_if_certified=float(E0+R[2]/(1-k1)),correlated_if_certified=float(Echange))
    emit('ACTUAL_CORRELATED_CONTRACTION_INCREMENT',**rr)
    qjac=np.linalg.norm(np.cross(Q[:,1],Q[:,2]),axis=1)
    lam=[np.linalg.norm(np.cross(U[:,1],U[:,2]),axis=1)/qjac for U in (X,Y)]
    np.savez_compressed(out/'degree-18-correctors-for-the-27th-step-before-whole-material-area.npz',base=p0,increment=dp,raw_hard_order=ids)
    mom,geometry=moments_world(X[:,0],Y[:,0],Q[:,0],lam,faces,r,c,P,mod,p0,dp)
    emit('WHOLE_ORIGINAL_MATERIAL_AREA_PAIRED_PRICE',**geometry)
    np.savez_compressed(out/'two-real-material-sphere-state-moments-from-the-world-and-spherical-physical-area.npz',moments=mom,base=p0,increment=dp)
    (out/'paired-free-space-correction-and-real-material-area.json').write_text(json.dumps(dict(residual=rr,area=geometry),indent=2)+'\n')


if __name__=='__main__':main()
