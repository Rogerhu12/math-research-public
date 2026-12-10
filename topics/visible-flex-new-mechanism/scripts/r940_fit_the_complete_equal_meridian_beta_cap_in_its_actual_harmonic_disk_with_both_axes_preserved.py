"""Change the physical support of the new equal-meridian beta cap and recoil its true discrete harmonic coordinates at each world step."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import BSpline,make_interp_spline
from scipy.optimize import LinearConstraint,minimize
from scipy.sparse.linalg import splu
from r940_construct_and_price_complete_thermal_caps_on_the_actual_exposed_transverse_beta_rim import Cap,dot
from r940_correct_the_actual_transverse_beta_cap_by_harmonic_boundary_energy_shape_derivatives import ExactRim,stiffness,assemble
from r940_separate_the_actual_rolling_rim_smoothing_from_the_convex_interior_donor_on_the_beta_disk import Kernel

class PhysicalRim(ExactRim):
    def __init__(self,raw):
        phi=raw['phi'];e=np.r_[phi,2*np.pi];u=cumulative_simpson(np.r_[raw['du_dphi'],raw['du_dphi'][0]],x=e,initial=0)
        self.period=float(u[-1]);self.B=.296;self.U=2*np.pi*np.arange(2048)/2048
        s=2*np.pi*u/self.period;field=np.column_stack([raw['X'],raw['N']]);self.f=make_interp_spline(s,np.vstack([field,field[0]]),k=5,axis=0,bc_type='periodic')
        X,N,T,V,self.contacts,*_=self.data(self.U);self.center=np.mean(self.contacts,axis=0)
        self.phi_nodes=np.unwrap(np.arctan2(N[:,1],N[:,0]));self.az=self.phi_nodes[0];self.cache_key=None
        assert np.min(np.diff(self.phi_nodes))>0
        self.lat=lambda p,j=0:self.at_phi(p)[j]
        self.default_c=float(np.mean(self.at_phi(self.phi_nodes)[3]))
    def at_phi(self,p):
        b,bp,bpp,c,cp=super().at_phi(p);scale=np.sqrt(8192/(4718592/25))
        return b,bp,bpp,c*scale,cp*scale

class Cloud(Kernel):
    def __init__(self,r,C,points,tau):
        super().__init__(r,C,[.010,.043,2e-5,.0005],[0,1,1,1,.00035])
        self.points=points;self.tau=tau
    def interior_support(self,n):
        v=np.column_stack([n@self.points.T,np.full(len(n),.001)]);m=v.max(axis=1);a=np.exp((v-m[:,None])/self.tau);total=a.sum(axis=1)
        h=m+self.tau*np.log(total);avg=(a[:,:-1]/total[:,None])@self.points
        return h,avg+(h-dot(n,avg))[:,None]*n

class Mixture(Cap):
    def __init__(self,r,neg,pos,t):
        self.r=r;self.neg=neg;self.pos=pos;self.t=t
    def point(self,phi,lat):
        X,N=self.neg.point(phi,lat);Y,_=self.pos.point(phi,lat)
        return (1-self.t)*X+self.t*Y,N

def lengths(cap,points):
    r=cap.r;out=[]
    for angle in [0,np.pi/2]:
        X,N,*_=r.data(np.array([angle]));az=np.arctan2(N[0,1],N[0,0]);lo=np.arcsin(N[0,2])
        # Midpoint integral of the full support. Axial length is linear in that support, including its rim derivative.
        x=lo+(np.arange(points)+.5)/points*(np.pi/2-lo)
        pos,n=cap.point(np.full(points,az),x);der=X[0]@np.array([-np.sin(lo)*np.cos(az),-np.sin(lo)*np.sin(az),np.cos(lo)])
        out.append(float(np.mean(dot(pos,n))*(np.pi/2-lo)-der))
    return np.array(out)

def radial_basis(t):
    knots=np.r_[np.zeros(4),np.arange(1,15)/15,np.ones(4)];spl=BSpline(knots,np.eye(len(knots)-4),3)
    return spl(t),spl(t,1)

def metric_basis(t, boundary):
    B, Bp = radial_basis(t)
    if boundary is None:
        return B, Bp, np.zeros_like(t), np.zeros_like(t)
    from scipy.linalg import null_space
    C, Cp, Kp, width = boundary
    knots = np.r_[np.zeros(4), np.arange(1, 15) / 15, np.ones(4)]
    spline = BSpline(knots, np.eye(len(knots) - 4), 3)
    A = np.array([spline(1, k) for k in range(3)])
    target = np.array([2*np.log(C), -1-Cp, 1+Cp])
    third = Kp*C**3/4 - 2*target[-1]
    norm = np.linalg.norm(A, axis=1)
    part = np.linalg.lstsq(A/norm[:, None], target/norm, rcond=None)[0]
    Z = null_space(A/norm[:, None])
    v = t-1
    # Compactly support the imposed third derivative in the outermost collar.
    x = np.clip(2+2*v/width, 0, 1)
    h = x**3*(10+x*(-15+6*x))
    hp = (60/width)*x*x*(1-x)**2
    b = v**3*h/6
    bp = v**2*h/2 + v**3*hp/6
    D = spline(1, 3)
    F = B - b[:, None]*D
    Fp = Bp - bp[:, None]*D
    return F@Z, Fp@Z, F@part+b*third, Fp@part+bp*third

def full_disk(X,N,tri,na,dirs=None,reference=None,rim_metric=None,energy_weight=0.):
    M,G,A,area,d=stiffness(X,tri);factor=splu(M[na:,na:])
    theta=2*np.pi*np.arange(na)/na;F=np.column_stack([fun(k*theta)/np.sqrt(np.pi*k) for k in range(1,7) for fun in [np.cos,np.sin]])
    U=np.empty((len(X),12));U[:na]=F;U[na:]=factor.solve(-M[na:,:na]@F)
    en=U.T@(M@U);spec=np.linalg.eigvalsh((en+en.T)/2);H=np.sqrt(np.pi)*U[:,:2]
    J=np.stack([H[tri[:,1]]-H[tri[:,0]],H[tri[:,2]]-H[tri[:,0]]],axis=2);I=np.linalg.inv(J);det=np.linalg.det(J)
    g=I.swapaxes(1,2)@G@I;tr=g[:,0,0]+g[:,1,1];U0=(g[:,0,0]-g[:,1,1])/tr;U1=2*g[:,0,1]/tr
    # Work with det(J) before its square to preserve tiny positive determinants.
    logden=np.log(2*area/np.abs(det));pol=H[tri].mean(axis=1);t=np.einsum('ni,ni->n',pol,pol)
    if min(t)<-1e-6 or max(t)>1.01:raise ValueError('Harmonic centroid lies outside the finite disk')
    S,Sp,base,basep=metric_basis(t,rim_metric);w=np.sqrt(np.maximum(abs(det),1e-14)/sum(abs(det)))
    if reference is None:
        reference=np.linalg.lstsq(S*w[:,None],w*(logden-base),rcond=1e-11)[0]
    zz=base+S@reference;v=np.column_stack([U0,U1,logden-zz]);res=(w[:,None]*v).ravel()
    rho=np.exp(np.clip(zz,-40,40));gval=np.linalg.eigvalsh(g)/rho[:,None]
    signed=dot(np.cross(d[:,:,0],d[:,:,1])/(2*area[:,None]),N[tri[:,0]])
    rec=dict(full_three_channel_rms=float(np.linalg.norm(res)),true_three_entry_discrete_peak=float(np.max(abs(gval-1))),
             true_three_entry_discrete_quantile=np.quantile(np.max(abs(gval-1),axis=1),[.5,.95,.995]).tolist(),
             twelve_energy=[float(spec[0]),float(spec[-1])],harmonic_fold_fraction=float(np.mean(det<=0)),minimum_oriented_face=float(signed.min()),
             max_radius=float(np.linalg.norm(X,axis=1).max()),min_radial_factor=float(rho.min()),max_radial_factor=float(rho.max()))
    mask=np.triu_indices(12)
    ew=energy_weight*np.where(mask[0]==mask[1],1.,np.sqrt(2.))
    energy_res=ew*(en-np.eye(12))[mask]
    rec['metric_energy_objective']=float(np.hypot(np.linalg.norm(res),np.linalg.norm(energy_res)))
    if dirs is None:return rec,reference,H,en
    energy_grad=[]
    if energy_weight:
        edgeU=np.stack([U[tri[:,1]]-U[tri[:,0]],U[tri[:,2]]-U[tri[:,0]]],axis=1)
    grad=[];dHbank=[];B=np.array([[-1.,1.,0.],[-1.,0.,1.]])
    hpar=J.swapaxes(1,2);count=dirs.shape[-1];rhs=np.zeros((len(X),2,count));dgs=[]
    for q in range(count):
        V=dirs[:,:,q];dd=np.stack([V[tri[:,1]]-V[tri[:,0]],V[tri[:,2]]-V[tri[:,0]]],axis=2)
        vG=d.swapaxes(1,2)@dd;vG=vG+vG.swapaxes(1,2);dgs.append(vG)
        tG=np.einsum('nij,nji->n',A,vG);C=area[:,None,None]*(.5*tG[:,None,None]*A-A@vG@A)
        if energy_weight:
            d_en=np.einsum('nai,naj->ij',edgeU,C@edgeU,optimize=True)
            energy_grad.append(ew*d_en[mask])
        local=B.T@C@hpar
        for k in range(3):np.add.at(rhs[:,:,q],tri[:,k],local[:,k])
    V=np.zeros_like(rhs);V[na:]=factor.solve(-rhs[na:].reshape(len(X)-na,-1)).reshape(len(X)-na,2,count)
    rgrad=basep+Sp@reference
    for q in range(count):
        dv=V[:,:,q];vG=dgs[q];vJ=np.stack([dv[tri[:,1]]-dv[tri[:,0]],dv[tri[:,2]]-dv[tri[:,0]]],axis=2);P=vJ@I
        vg=I.swapaxes(1,2)@vG@I-P.swapaxes(1,2)@g-g@P
        vtr=vg[:,0,0]+vg[:,1,1];u0=(vg[:,0,0]-vg[:,1,1]-U0*vtr)/tr;u1=(2*vg[:,0,1]-U1*vtr)/tr
        dr2=2*np.einsum('ni,ni->n',pol,dv[tri].mean(axis=1));den=.5*np.einsum('nij,nji->n',A,vG)-np.trace(P,axis1=1,axis2=2)-rgrad*dr2
        # The mesh-area weights are differentiated through the actual harmonic disk.
        lj=np.trace(P,axis1=1,axis2=2);dw=.5*(lj-np.sum(w*w*lj))
        grad.append((w[:,None]*(np.column_stack([u0,u1,den])+dw[:,None]*v)).ravel())
    radial=np.zeros((len(tri),3,S.shape[1]));radial[:,2,:]=-w[:,None]*S
    complete=np.column_stack(grad+[radial.reshape(3*len(tri),-1)])
    if energy_weight:
        energy_block=np.column_stack(energy_grad+[np.zeros((len(ew),S.shape[1]))])
        complete=np.vstack([complete,energy_block])
        res=np.r_[res,energy_res]
    return rec,reference,H,en,res,complete

def run(cfg,out,inputs):
    find=lambda n:next(inputs.rglob(n));f=find(cfg['ring'])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    rim=PhysicalRim(np.load(f));centres=rim.data(2*np.pi*np.arange(1536)/1536)[4]
    donor=np.load(find('actual-certified-point-donor-carriers-for-the-two-reflection-meridians.npz'))
    low,high=[Cloud(rim,centres,donor[k],cfg['donor_tau']) for k in ['lower','upper']]
    studies=[]
    for NN in (1024,4096):
        Lm=lengths(low,NN);Lp=lengths(high,NN);a,b=Lm[0]-Lm[1],Lp[0]-Lp[1];assert a<0<b,(a,b)
        t=-a/(b-a);studies.append(dict(nodes=NN,fraction=t,negative=Lm.tolist(),positive=Lp.tolist(),common=((1-t)*Lm+t*Lp).tolist()))
    print(json.dumps(dict(two_mirrors=studies)),flush=True)
    cap=Mixture(rim,low,high,t);x=np.zeros(len(cfg['poly']));bank=[];r0=.294
    for nr,na,steps in cfg['stages']:
        X,N,tri,D,M,Dq,bd=assemble(cap,nr,na,cfg)
        def point(y,gradient=False,reference=None):
            p=X+D@y;rad=np.linalg.eigvalsh(M+Dq@y)[:,0]
            vals=full_disk(p,N,tri,na,D if gradient else None,reference);vals[0].update(min_radius_shape=float(rad.min()),rim_error=float(bd))
            return vals,rad
        for it in range(steps):
            (old,ref,H,E,R,J),rr=point(x,True)
            print(json.dumps(dict(stage=[nr,na],iteration=it,initial=old)),flush=True)
            if it==0:
                dv=np.sin(.3+np.arange(len(x)));dr=np.cos(.2+np.arange(len(ref)));err=1e-6
                rp=full_disk(X+D@(x+err*dv),N,tri,na,D,ref+err*dr)[4];rm=full_disk(X+D@(x-err*dv),N,tri,na,D,ref-err*dr)[4]
                print(json.dumps(dict(derivative_max_defect=float(abs((rp-rm)/(2*err)-J@np.r_[dv,dr]).max()))),flush=True)
            nz=J.shape[1];scale=np.maximum(np.linalg.norm(J,axis=0),.03);Q=J/scale;g=Q.T@R;A=Q.T@Q+.002*np.eye(nz)
            bad=np.argsort(rr)[:min(130,len(rr))];_,V=np.linalg.eigh(M[bad]+Dq[bad]@x);v=V[:,:,0]
            jr=np.zeros((len(bad),nz));jr[:,:len(x)]=np.einsum('bi,bijq,bj->bq',v,Dq[bad],v)
            guard=np.minimum(rr[bad],r0+.001)-rr[bad]-1e-6
            sol=minimize(lambda y:g@y+.5*y@A@y,np.zeros(nz),jac=lambda y:g+A@y,bounds=[(-min(.08,scale[q]*.25),min(.08,scale[q]*.25)) for q in range(nz)],
                         method='SLSQP',constraints=[LinearConstraint(jr/scale,guard,np.inf)],options={'ftol':1e-11,'maxiter':160})
            step=sol.x/scale;ok=False
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                y=x+alpha*step[:len(x)];(r,*_),rs=point(y);bank.append(dict(stage=[nr,na],it=it,alpha=alpha,x=y.tolist(),**r))
                if r['full_three_channel_rms']<old['full_three_channel_rms']-1e-9 and rs.min()>=min(r0,rr.min())-3e-6 and r['max_radius']<=max(1.469,old['max_radius']+1e-6) and r['minimum_oriented_face']>=min(.001,old['minimum_oriented_face'])-1e-6 and r['harmonic_fold_fraction']<=old['harmonic_fold_fraction']+.00002:
                    x=y;print(json.dumps(dict(accepted=alpha,**r)),flush=True);ok=True;break
            if not ok:break
        rec,reference,H,E=point(x)[0]
    np.savez_compressed(out/'actual-equal-meridian-stronger-beta-cap-full-metric.npz',coefficients=x,mixture=t,radial_log_spline=reference,physical=X+D@x,harmonic=H,triangles=tri,energy=E)
    (out/'physical-proposals-and-two-actual-support-integrals.json').write_text(json.dumps(dict(studies=studies,bank=bank,final=rec)))
    print(json.dumps(dict(final_mesh=[nr,na],actual_candidates=len(bank),**rec)),flush=True)
if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True);run(cfg,out,Path(sys.argv[3]))
