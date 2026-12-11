"""Balance focal radii of the actual whole movie and change its terminal material correspondence."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import bmat,csr_matrix,coo_matrix,diags
from scipy.sparse.linalg import eigsh
import r940_update_every_time_section_of_the_three_integral_spheres_at_its_actual_signed_contacts as actual
prev=actual.prev;joint=actual.joint

def prior_map(parent,updated,n,t):
    p,J=actual.old_map(parent,n,t);i=min(15,int(16*t));a=16*t-i;C=updated['centers']
    p,J=joint.fixed_layers(p,J,C,updated[f'layer_{i}'],1-a)
    return joint.fixed_layers(p,J,C,updated[f'layer_{i+1}'],a)

def spectrum(sc,level,count,derivatives):
    n,f=joint.sphere(level)[:2];f=np.asarray(f,int)
    if derivatives:
        y=[];loads=[]
        for dirs in np.array_split(n,max(1,len(n)//350)):
            val=sc.metric(dirs,True);y.append(val[1]);loads.append(val[-1])
        X=np.vstack(y);dirs=np.concatenate(loads)
    else:X=sc.metric(n)[1]
    E=(X[f[:,1:]]-X[f[:,:1]]).transpose(0,2,1);g=E.transpose(0,2,1)@E
    area=np.sqrt(np.linalg.det(g))/2;bi=np.linalg.inv(g);basis=np.array([[-1.,1.,0.],[-1.,0.,1.]])
    K=area[:,None,None]*(basis.T@bi@basis);M=area[:,None,None]*(np.eye(3)+1)/12
    def mat(x,faces,N):
        a=np.repeat(faces,3,axis=1).ravel();b=np.tile(faces,(1,3)).ravel()
        return coo_matrix((x.ravel(),(a,b)),shape=(N,N)).tocsr()
    k=mat(K,f,len(X));m=mat(M,f,len(X));ev,U=eigsh(k,k=count+1,M=m,sigma=-.015,which='LM',tol=2e-11,v0=np.cos(np.arange(len(X))*.719))
    order=np.argsort(ev)[1:];ev=ev[order];U=U[:,order]
    edges=np.sort(np.stack((f[:,[1,2]],f[:,[2,0]],f[:,[0,1]]),axis=1),axis=-1)
    unique,inv=np.unique(edges.reshape(-1,2),axis=0,return_inverse=True);ef=inv.reshape(-1,3)
    ck=mat(4*K,ef,len(unique));cm=diags(np.bincount(ef.ravel(),weights=np.repeat(area/3,3)))
    cr=np.sort(eigsh(ck,k=count+1,M=cm,sigma=-.015,which='LM',tol=2e-11,return_eigenvectors=False,v0=np.cos(np.arange(len(unique))*.719)))[1:]
    mh=np.max(np.linalg.norm(X[unique[:,0]]-X[unique[:,1]],axis=1))
    # Numerical eigenvalues of the chord surface; continuous proof also requires rigorous inertia and metric transfer.
    lower=cr/(1+mh**2*(1/np.pi**2+1/48)*cr);JJ=[]
    if derivatives:
        for j,value in enumerate(ev):
            q=U[f,j];v=np.einsum('nij,nj->ni',bi,q[:,1:]-q[:,:1])
            energy=np.sum(v*(q[:,1:]-q[:,:1]),axis=1);mass=(q.sum(1)**2+(q*q).sum(1))/12
            D=2*area[:,None,None]*(E@(.5*(energy-value*mass)[:,None,None]*bi-v[:,:,None]*v[:,None,:]))
            force=np.zeros_like(X);np.add.at(force,f[:,0],-D.sum(2));np.add.at(force,f[:,1],D[:,:,0]);np.add.at(force,f[:,2],D[:,:,1])
            JJ.append(np.einsum('na,nka->k',force,dirs))
    return ev,lower,np.array(JJ)

def main():
    q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    par=np.load(next(root.rglob('changed-complete-registered-three-integral-movie.npz')))
    cur=np.load(next(root.rglob('complete-three-integral-contact-corrected-spherical-motion.npz')))
    data=np.load(next(root.rglob('analytic-reciprocal-sphere-6-0.npz')));m=joint.Model(6)
    m.centers=list(np.split(data['axes'],np.cumsum([2*i+1 for i in range(6)])));donor=cur['donor'];target=float(cur['target'])
    rawdelta=float(cur['delta']);ang,w=joint.quad(q['quadrature']);tab=m.tab(ang);n=joint.sphere(q['geometry_level'])[0]
    def proj(t):
        i=min(15,int(16*t));a=16*t-i
        return prev.fit_mass((1-a)*cur['coeff'][i]+a*cur['coeff'][i+1],donor,tab,w,target)[0]
    c0=proj(0.);base=prev.Section(m,c0,rawdelta,tab,w,donor);reference=base.reference
    coeff=[];radii=[];ts=np.linspace(0,1,q['stations']);sectors=[]
    for t in ts:
        c=proj(t);sc=prev.Section(m,c,rawdelta,tab,w,donor,reference);coeff.append(c);lo=1e6;hi=1e6;sp=1e6
        for directions in np.array_split(n,1+len(n)//1000):
            k,h=joint.physical(m,c,directions)[-2:];lo=min(lo,sc.s/max(1e-8,k.max())+sc.d);hi=min(hi,-sc.s/min(-1e-8,k.min())-sc.d);sp=min(sp,sc.s*h.min()+sc.d)
        radii.append([lo,hi,sp]);sectors.append(sc)
    lo,hi,sp=np.min(radii,axis=0);shift=(hi-min(lo,sp))/2;delta=rawdelta+shift;R=min(lo+shift,hi-shift,sp+shift)
    d0=actual.diameter(m,c0,ang)[0]+2*delta;required=.3*d0+q['mark_margin']
    sc0=prev.Section(m,coeff[0],delta,tab,w,donor,reference);sce=prev.Section(m,coeff[-1],delta,tab,w,donor,reference)
    print('BALANCED COMPLETE SAMPLED WORLD',json.dumps(dict(shift=shift,offset=delta,old=[lo,hi,sp],R=R,D0=d0,time=ts[np.argmin(radii,axis=0)].tolist(),target=required)),flush=True)
    ids=np.where(cur['weights'].max(axis=0)>1e-10)[0];nwork=np.vstack((joint.sphere(q['work_level'])[0],cur['material'][ids]));p,J=prior_map(par,cur,nwork,1.)
    H0,x0,_=sc0.metric(nwork);L=np.linalg.inv(np.linalg.cholesky(H0));C=joint.sphere(q['map_level'])[0];joint.measures=prev.marked
    steps=[];hist=[];k=2*len(C)
    for it in range(q['steps']):
        ww,mag=actual.measures(x0,sce.metric(p)[1],q['witness_iterations']);ww=[(1-q['wreg'])*z+q['wreg']/len(z) for z in ww]
        ct=joint.evaluate(sce,p,J,L,x0,ww,C,True);debt=max(0,required-min(ct['mag']));M=csr_matrix(ct['J'][:,-k:]);mJ=csr_matrix(ct['mJ'][:,-k:]);N=M.shape[0]
        A=bmat([[M,-M,-np.ones((N,1)),np.zeros((N,1))],[-M,M,-np.ones((N,1)),np.zeros((N,1))],[-mJ,mJ,np.zeros((2,1)),-np.ones((2,1))],[np.ones((1,k)),np.ones((1,k)),np.zeros((1,1)),np.zeros((1,1))]],format='csr')
        sol=linprog(np.r_[np.full(2*k,.001),1.,q['mark_penalty']],A_ub=A,b_ub=np.r_[-ct['res'],ct['res'],ct['mag']-required,q['trust']],
            bounds=[(0,q['max_step'])]*(2*k)+[(0,None)]*2,method='highs')
        if not sol.success:break
        dr=sol.x[:k]-sol.x[k:2*k];accepted=False
        for a in 2.**(-np.arange(12)):
            pp,jj=joint.compose(p,J,C,a*dr);rr=joint.evaluate(sce,pp,jj,L,x0,ww,C);md=max(0,required-min(rr['mag']))
            if md>debt+2e-5 or rr['peak']+q['mark_penalty']*md>=ct['peak']+q['mark_penalty']*debt-2e-6:continue
            p,J=pp,jj;steps.append(a*dr);hist.append([rr['peak'],*rr['mag'],a]);accepted=True;break
        if not accepted:break
    np.savez_compressed(out/'actual-offset-and-released-terminal-map.npz',steps=np.array(steps),centers=C,offset=delta,shift=shift,history=np.asarray(hist),work_material=nwork)
    n=joint.sphere(q['validation_level'])[0];G0,x0,_=sc0.metric(n);L=np.linalg.inv(np.linalg.cholesky(G0));rows=[];strt=q['onset']
    for t,sc,rad in zip(ts,sectors,radii):
        sc.d+=shift;p,J=prior_map(par,cur,n,t);a=max(0.,(t-strt)/(1-strt));a=a*a*(3-2*a);p,J=joint.fixed_layers(p,J,C,steps,a)
        H,X,_=sc.metric(p);B=joint.gram(joint.local_frame(p),J)@L.transpose(0,2,1);e=np.linalg.eigvalsh(joint.gram(B,H@B))
        rows.append([t,e.min(),e.max(),rad[0]+shift,rad[1]-shift,rad[2]+shift,sc.s,sc.d,sc.positive-target])
    ww,mag=actual.measures(x0,X,2*q['witness_iterations']);D1=sce.s*actual.diameter(m,coeff[-1],ang)[0]+2*sce.d
    ar=np.array(rows);print('SHARED OFFSET AND NEW MATERIAL CLOCK',json.dumps(dict(D0=d0,Dend=D1,change=D1-d0,R=R,require_radius=.1*d0,
        signed=mag.tolist(),require_marks=.3*d0,steps=len(steps),positive_residual=np.max(abs(ar[:,-1])),eigen=[ar[:,1].min(),ar[:,2].max()],geometry_nodes=len(joint.sphere(q['geometry_level'])[0]),metric_nodes=len(n),times=len(ts))),flush=True)
    np.savez_compressed(out/'actual-balanced-three-integral-sphere-with-new-positive-registration.npz',coeff=np.array(coeff),phase=ts,record=ar,
        weights=ww,material=n,target=target,donor=donor,offset=delta,steps=np.array(steps),centers=C,onset=strt)
    # Intrinsic low spectrum is independent of the clocks; differentiate it on the actual corrected shapes.
    bank={}
    for i in range(0,len(ts),(len(ts)-1)//4):
        sc=sectors[i]
        for lev in (3,4):
            ev,lower,J=spectrum(sc,lev,q['eigen_count'],True);bank[f'ev_{i}_{lev}']=ev;bank[f'lo_{i}_{lev}']=lower;bank[f'J_{i}_{lev}']=J
            print('ACTUAL UNMARKED SPECTRA AND PHYSICAL LOADS',i,lev,ev.tolist(),lower.tolist(),flush=True)
            if lev==3 and i in (0,len(ts)-1):
                direction=np.random.default_rng(49272+i).normal(size=len(donor)-1);direction/=np.linalg.norm(direction);test=[]
                for sg in (-1,1):
                    cc=sc.c.copy();cc[1:]+=sg*2e-6*direction;cc,_=prev.fit_mass(cc,donor,tab,w,target)
                    other=prev.Section(m,cc,delta,tab,w,donor,reference);test.append(spectrum(other,lev,q['eigen_count'],False)[0])
                err=float(np.max(abs((test[1]-test[0])/4e-6-J@direction)));print('TRUE LOW SPECTRUM SHAPE DERIVATIVE',i,err,flush=True)
                if err>3e-4:raise ValueError('eigenvalue shape derivative check failed')
    np.savez_compressed(out/'unmarked-low-eigenvalues-and-physical-three-integral-loads.npz',**bank)
if __name__=='__main__':main()
