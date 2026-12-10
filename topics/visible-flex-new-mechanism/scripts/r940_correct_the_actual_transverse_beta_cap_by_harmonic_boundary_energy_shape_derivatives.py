"""Advance the actual thermal Beta cap with boundary-fixed support directions and measure its three metric entries in harmonic disk coordinates."""
import sys,json,hashlib
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.optimize import minimize,LinearConstraint
from r940_construct_and_price_complete_thermal_caps_on_the_actual_exposed_transverse_beta_rim import Rim,Cap,dot,unit,jets,step
def unitpair(a):return np.stack((np.cos(a),np.sin(a)),axis=-1)
class ExactRim(Rim):
    def __init__(self,data):
        super().__init__(data)
        _,n,*_=self.data(self.U);self.phi_nodes=np.unwrap(np.arctan2(n[:,1],n[:,0]));self.cache_key=None
        self.lat=lambda p,j=0:self.at_phi(p)[j]
        self.c=lambda p,j=0:self.at_phi(p)[3+j]
    def at_phi(self,p):
        if self.cache_key is not None and np.array_equal(p,self.cache_key):return self.cache_fields
        s=np.interp(p,np.r_[self.phi_nodes,self.phi_nodes[0]+2*np.pi],np.r_[self.U,2*np.pi])
        for i in range(4):
            X,n,T,V,Y,Yp,Ypp,np_=self.data(s);co=np.hypot(n[:,0],n[:,1]);a=np.arctan2(n[:,1],n[:,0]);ca=(n[:,0]*np_[:,1]-n[:,1]*np_[:,0])/co**2
            if i<3:s-=np.arctan2(np.sin(a-p),np.cos(a-p))/ca
        xp=self.f(s%(2*np.pi),1)[:,:3];xpp=self.f(s%(2*np.pi),2)[:,:3];v=np.linalg.norm(xp,axis=1);vp=dot(T,xpp)
        tp=(xpp-vp[:,None]*T)/v[:,None];npp=(xpp-Ypp)/self.B;Vp=np.cross(np_,T)+np.cross(n,tp)
        k=dot(np_,T)/v;m=dot(np_,V)/v;kp=(dot(npp,T)+dot(np_,tp)-vp*k)/v;mp=(dot(npp,V)+dot(np_,Vp)-vp*m)/v;C=m/k
        assert k.min()>0 and ca.min()>0
        c=2*np.sqrt(2)/3*np.sqrt(k/8192)*(1+C*C)**.75
        cp=c*(kp/(2*k)+1.5*C*(mp-C*kp)/(k*(1+C*C)))/ca
        b=np.arcsin(n[:,2]);bu=np_[:,2]/co;buu=npp[:,2]/co+np.tan(b)*bu**2
        cau=(n[:,0]*npp[:,1]-n[:,1]*npp[:,0])/co**2+2*np.tan(b)*bu*ca
        self.cache_key=p.copy();self.cache_fields=(b,bu/ca,(buu*ca-bu*cau)/ca**3,c,cp)
        return self.cache_fields
def frame(n):
    p=np.arctan2(n[:,1],n[:,0]);E=np.c_[-np.sin(p),np.cos(p),0*p];return E,np.cross(n,E)
def support_dirs(n,cut,poly,rim):
    # The support functions and their first three derivatives vanish outside the cap interior.
    # Angular polynomials in the Cartesian unit normal are regular at its pole.
    x,y,z=n.T; t=np.maximum(z-cut,0)/(1-cut); S=t**4*(35-84*t+70*t*t-20*t**3);Sp=140*t**3*(1-t)**3/(1-cut)
    ez=np.zeros_like(n);ez[:,2]=1;dz=ez-z[:,None]*n;out=[]
    az=np.arctan2(y,x);pp=(az-rim.az)%(2*np.pi)+rim.az;b,bp,bpp,cc,cp=rim.at_phi(pp);sl=np.arcsin(np.clip(z,-1,1));v=bp/np.cos(b);sc=np.hypot(1,v);scp=v*(bpp+bp*bp*np.tan(b))/(np.cos(b)*sc);normal_dist=(sl-b)/sc
    t=np.clip(normal_dist/.19,0,1);S1=t**4*(35-84*t+70*t*t-20*t**3);Sp1=140*t**3*(1-t)**3/.19;E,V=frame(n);cb=np.maximum(np.hypot(x,y),1e-16);dnormal=-(bp+normal_dist*scp)[:,None]*E/(sc*cb)[:,None]+V/sc[:,None]
    assert np.all((cb>1e-8)|(t==1))
    for (i,j,k,family) in poly:
        h=x**i*y**j*z**k;D=np.column_stack([(i*x**max(0,i-1)*y**j*z**k),(j*x**i*y**max(0,j-1)*z**k),(k*x**i*y**j*z**max(0,k-1))])
        g=D-dot(D,n)[:,None]*n
        if family:out.append((S1*h)[:,None]*n+S1[:,None]*g+(Sp1*h)[:,None]*dnormal)
        else:out.append((S*h)[:,None]*n+S[:,None]*g+(Sp*h)[:,None]*dz)
    return np.stack(out,axis=-1)
def stiffness(X,tri):
    a=X[tri[:,1]]-X[tri[:,0]];b=X[tri[:,2]]-X[tri[:,0]];d=np.stack((a,b),axis=2)
    G=d.swapaxes(1,2)@d;iv=np.linalg.inv(G);area=np.sqrt(np.linalg.det(G))/2;C=area[:,None,None]*iv
    B=np.array([[-1,1,0],[-1,0,1.]]);local=B.T@C@B
    M=coo_matrix((local.ravel(),(np.repeat(tri,3,axis=1).ravel(),np.tile(tri,(1,3)).ravel())),shape=(len(X),len(X))).tocsc()
    return M,G,iv,area,d
def spectrum(X,N,tri,na,dirs=None):
    M,G,iv,area,d=stiffness(X,tri);u=2*np.pi*np.arange(na)/na
    F=np.column_stack([g(j*u)/np.sqrt(j*np.pi) for j in range(1,7) for g in (np.cos,np.sin)])
    U=np.empty((len(X),12));U[:na]=F;factor=splu(M[na:,na:]);U[na:]=factor.solve(-M[na:,:na]@F)
    en=U.T@(M@U);en=(en+en.T)/2;eig,V=np.linalg.eigh(en);gl=np.array([U[tri[:,1]]-U[tri[:,0]],U[tri[:,2]]-U[tri[:,0]]]).transpose(1,0,2);gn=iv@gl
    H=np.sqrt(np.pi)*U[:,:2];J=np.stack([H[tri[:,1]]-H[tri[:,0]],H[tri[:,2]]-H[tri[:,0]]],axis=2);detj=np.linalg.det(J);pol=H[tri].mean(axis=1);r=np.linalg.norm(pol,axis=1);er=pol/r[:,None];et=er[:,::-1].copy();et[:,0]*=-1;Q=np.stack([er,et],axis=2);Ji=np.linalg.inv(J);op=Ji@Q;P=op.swapaxes(1,2)@G@op
    # Absolute radial Cartesian basis, three independent entries. Binning is a discrete comparison only.
    bins=np.minimum((r*32).astype(int),31);wq=abs(detj)
    avg=np.zeros((32,2,2));den=np.bincount(bins,weights=wq,minlength=32)
    for i in range(2):
        for j in range(2):avg[:,i,j]=np.bincount(bins,weights=wq*P[:,i,j],minlength=32)/np.maximum(den,1e-50)
    chan=np.linalg.inv(np.linalg.cholesky(avg[bins]));ea=np.linalg.eigvalsh(chan@P@chan.swapaxes(1,2))
    normal=np.cross(d[:,:,0],d[:,:,1])/(2*area[:,None]);sign=dot(normal,N[tri[:,0]])
    # Linear ambient coordinates are admissible Dirichlet trials, including their complete actual boundary traces.
    ne=np.eye(3)*area.sum()-(normal*area[:,None]).T@normal
    bfft=np.fft.rfft(X[:na],axis=0)/na;linear_ref=np.zeros((3,3))
    for m in range(1,len(bfft)):
        coeff=bfft[m];linear_ref+=4*np.pi*m*(np.outer(coeff.real,coeff.real)+np.outer(coeff.imag,coeff.imag))*(.25 if 2*m==na else 1.)
    li=np.linalg.inv(np.linalg.cholesky(linear_ref[:2,:2]));linear_ratio=np.linalg.eigvalsh(li@ne[:2,:2]@li.T)
    rec=dict(ambient_horizontal_linear_trial_ratios=linear_ratio.tolist(),DtN=[float(eig.min()),float(eig.max())],DtN_log=float(np.max(abs(np.log(eig)))),harmonic_fold_fraction=float(np.mean(detj<0)),material_angular_avg_peak=float(abs(ea-1).max()),material_angular_avg_quantiles=np.quantile(np.max(abs(ea-1),axis=1),[.50,.95,.99,.999]).tolist(),area=float(area.sum()),max_radius=float(np.linalg.norm(X,axis=1).max()),cos_normal=float(sign.min()))
    # In harmonic material coordinates a radial metric has no nonzero angular area moments.
    # Triangle-centroid cubature here defines a finite physical objective on each independent mesh.
    w=pol[:,0]+1j*pol[:,1];K=np.abs(w)**2;mom=[];dm=[];total=float(area.sum())
    for k in (2,4,6):
        wk=w**k;dw=k*w**(k-1)
        for power in (0,1,2):
            base=K**power;dq=power*K**max(0,power-1);mom.append((base*wk).real)
            dm.append(np.stack([(base*dw+2*w.real*dq*wk).real,(1j*base*dw+2*w.imag*dq*wk).real],axis=1))
    ww=np.stack(mom,axis=1);mom=np.sum(area[:,None]*ww,axis=0)/total;rec['area_moments']=mom.tolist()
    if dirs is None:return rec,en,H
    rhs=np.zeros((len(X),2,len(mom)));local=area[:,None,None]*np.stack(dm,axis=2)/(3*total)
    for k in range(3):np.add.at(rhs,tri[:,k],local)
    lam=np.zeros_like(rhs);lam[na:]=factor.solve(rhs[na:].reshape(len(X)-na,-1)).reshape(len(X)-na,2,len(mom))
    dl=np.stack([lam[tri[:,1]]-lam[tri[:,0]],lam[tri[:,2]]-lam[tri[:,0]]],axis=1)
    dn=np.einsum('tij,tjak->tiak',iv,dl);hn=gn[:,:,:2]*np.sqrt(np.pi)
    # Exact P1 envelope derivative of the entire twelve-trace matrix with harmonic interior minimized.
    grads=[];ii,jj=np.triu_indices(12)
    for j in range(dirs.shape[2]):
        a=dirs[:,:,j];dd=np.stack([a[tri[:,1]]-a[tri[:,0]],a[tri[:,2]]-a[tri[:,0]]],axis=2);q=d.swapaxes(1,2)@dd;dg=q+q.swapaxes(1,2)
        tr=np.einsum('tij,tji->t',iv,dg);cg=area[:,None,None]*(.5*tr[:,None,None]*G-dg)
        gr=np.einsum('tia,tib->ab',gn,cg@gn);mg=np.sum((.5*area*tr)[:,None]*(ww-mom)/total,axis=0)-np.einsum('tiak,tia->k',dn,cg@hn);grads.append(np.r_[gr[ii,jj],mg])
    return rec,en,H,np.stack(grads,axis=1)
def assemble(cap,nr,na,cfg):
    s,X,N,tri,bd=cap.mesh(na,nr);exact=cap.r.data(s)[0];X[:na]=exact
    D=support_dirs(N,cfg['cut'],cfg['poly'],cap.r);assert abs(D[:na]).max()<1e-14
    # Tangent finite differences of the single support position yield signed radii in an orthonormal Gauss frame.
    # Sample the full positive cap interior where the basis acts, including the donor crossover zone.
    pp=(np.arctan2(N[:,1],N[:,0])-cap.r.az)%(2*np.pi)+cap.r.az;bb,bbp,*_=cap.r.at_phi(pp);dist=(np.arcsin(np.clip(N[:,2],-1,1))-bb)/np.hypot(1,bbp/np.cos(bb));idx=np.where(dist>.00018)[0];n=N[idx];a,b=frame(n);dirs=[];mats=[]
    def at(n):
        p=np.arctan2(n[:,1],n[:,0]);lat=np.arcsin(np.clip(n[:,2],-1,1));return cap.point(p,lat)[0],support_dirs(n,cfg['cut'],cfg['poly'],cap.r)
    for v in (a,b):
        h=cfg['diff'];cp,dp=at(n*np.cos(h)+v*np.sin(h));cm,dm=at(n*np.cos(h)-v*np.sin(h));mats.append((cp-cm)/(2*h));dirs.append((dp-dm)/(2*h))
    axes=np.stack([a,b],axis=1);M=axes@np.stack(mats,axis=2);Dq=np.einsum('nac,ncbk->nabk',axes,np.stack(dirs,axis=2))
    return X,N,tri,D,(M+M.swapaxes(1,2))/2,(Dq+Dq.swapaxes(1,2))/2,bd
def run(cfg,out,path):
    find=lambda name:next(path.rglob(name));hsh=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();f=find(cfg['member']);f0=find(cfg['capmember']);assert hsh(f)==cfg['sha256'] and hsh(f0)==cfg['capsha']
    rim=ExactRim(np.load(f));base=Cap(rim,np.load(f0)['parameters']);x=np.zeros(len(cfg['poly']));r0=cfg['required_r'];rows=[];bank=[];ii,jj=np.triu_indices(12);wg=np.where(ii==jj,1,np.sqrt(2));targ=np.r_[np.eye(12)[ii,jj],np.zeros(9)];wg=np.r_[wg,np.full(9,2.)]
    def evaluate(arr,x,na,grad=False):
        X,N,tri,D,M,Dq,bd=arr;world=X+D@x;radii=np.linalg.eigvalsh(M+Dq@x)[:,0]
        obj=spectrum(world,N,tri,na,D if grad else None);rec=obj[0];rec.update(min_radii_active=float(radii.min()),rim_error_before_exact_snap=bd)
        return rec,obj[1],obj[2],obj[3] if grad else None,radii
    for nr,na,steps in cfg['stages']:
        arr=assemble(base,nr,na,cfg);X,N,tri,D,M,Dq,bd=arr
        for it in range(steps):
            rec,en,H,J,rads=evaluate(arr,x,na,True);res=(np.r_[en[ii,jj],rec['area_moments']]-targ)*wg;start=np.linalg.norm(res)
            if it==0:print(json.dumps(dict(start_stage=[nr,na],**rec)),flush=True)
            bad=np.argsort(rads)[:min(90,len(rads))];ev,V=np.linalg.eigh(M[bad]+Dq[bad]@x);v=V[:,:,0]
            jacr=np.einsum('bi,bijq,bj->bq',v,Dq[bad],v);JJ=wg[:,None]*J;mat=JJ.T@JJ+.0012*np.eye(len(x));g=JJ.T@res
            guard=np.minimum(rads[bad],r0+.002)-rads[bad]-.000002
            ans=minimize(lambda y:g@y+.5*y@mat@y,np.zeros_like(x),jac=lambda y:g+mat@y,bounds=[(-.055,.055)]*len(x),constraints=[LinearConstraint(jacr,guard,np.inf)],method='SLSQP',options={'ftol':1e-12,'maxiter':160})
            dx=ans.x
            if it==0:
                e=1e-6;dv=np.cos(.45+np.arange(len(x)));plus,ep,_,_,_=evaluate(arr,x+e*dv,na);minus,em,_,_,_=evaluate(arr,x-e*dv,na)
                fd=(np.r_[ep[ii,jj],plus['area_moments']]-np.r_[em[ii,jj],minus['area_moments']])/(2*e)
                print(json.dumps(dict(derivative_defect=float(np.max(abs(fd-J@dv))),scale=float(np.max(abs(fd))))),flush=True)
            accepted=False
            for alpha in [1,.5,.25,.125,.0625,.03125,.015625]:
                y=x+alpha*dx;trial,ee,_,_,rr=evaluate(arr,y,na);norm=np.linalg.norm((np.r_[ee[ii,jj],trial['area_moments']]-targ)*wg)
                bank.append(dict(stage=[nr,na],it=it,alpha=alpha,coefficients=y.tolist(),norm=float(norm),**trial))
                if norm<start-1e-8 and rr.min()>=min(rads.min(),r0)-.000005 and trial['max_radius']<max(1.459,rec['max_radius']+.000001) and trial['cos_normal']>0 and trial['harmonic_fold_fraction']<=max(rec['harmonic_fold_fraction'],.0001):
                    x=y;accepted=True;rows.append(dict(stage=[nr,na],iteration=it,alpha=alpha,**trial));print(json.dumps(rows[-1]),flush=True);break
            if not accepted:print(json.dumps(dict(no_accepted=True,stage=[nr,na],it=it,**rec)),flush=True);break
    for nr,na in cfg['verify']:
        arr=assemble(base,nr,na,cfg);rec,en,H,_,_=evaluate(arr,x,na);print(json.dumps(dict(independent=[nr,na],**rec)),flush=True)
    X,N,tri,D,_,_,_=arr;dest=out/'actual-shape-corrected-beta-cap-and-harmonic-coordinate-field.npz';np.savez_compressed(dest,positions=X+D@x,coefficients=x,triangles=tri,harmonic=H,energy=en,params=base.z)
    print(json.dumps(dict(member=hsh(dest),accepted=len(rows))),flush=True);(out/'accepted-physical-steps.json').write_text(json.dumps(dict(accepted=rows,proposals=bank)))
if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True);run(cfg,out,Path(sys.argv[3]))
