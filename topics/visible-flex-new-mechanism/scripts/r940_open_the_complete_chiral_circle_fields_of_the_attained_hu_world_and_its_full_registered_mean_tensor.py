"""Full rotating Fourier fields, all plateau poses and the mixed radial comparison tensor."""
from pathlib import Path
from fractions import Fraction
import math,sys,json,importlib.util
import numpy as np
from scipy.optimize import linprog

def mod(path,name):
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
LABEL=[(k,v,p) for k in range(9) for v in range(3) for p in range(1 if k==0 else 2)]
def lift(v):
    c=np.zeros(len(LABEL)*19+6);j=0
    for k in range(9):
        for t in range(3):
            if k==0 and t==1:continue
            i=LABEL.index((k,t,1 if t==1 else 0))
            c[19*i:19*(i+1)]=v[j*19:(j+1)*19];j+=1
    c[-6:]=[0,v[-3],0,v[-2],0,v[-1]]
    return c

def pose(a):
    R=[];d=[]
    for i,val in enumerate(a):
        j=(i+1)%3;k=(i+2)%3
        h=np.eye(3);q=np.zeros((3,3));co,si=np.cos(val),np.sin(val)
        h[j,j]=h[k,k]=co;h[j,k]=-si;h[k,j]=si
        q[j,j]=q[k,k]=-si;q[j,k]=-co;q[k,j]=co
        R.append(h);d.append(q)
    return R[2]@R[1]@R[0],[R[2]@R[1]@d[0],R[2]@d[1]@R[0],d[2]@R[1]@R[0]]

def instrument(F):
    class Fields:
        def __init__(self,rad,rr,theta,_n,_k):
            rr=np.asarray(rr);theta=np.asarray(theta);r,u=np.meshgrid(rr,theta,indexing='ij');r=r.ravel();u=u.ravel()
            self.e=np.c_[np.cos(u),np.sin(u),np.zeros(len(u))];self.t=np.c_[-np.sin(u),np.cos(u),np.zeros(len(u))]
            self.Z=np.zeros_like(self.e);self.Z[:,2]=1;self.r=r;self.u=u
            w,wp,h=np.repeat([rad.wh(float(x)) for x in rr],len(theta),axis=0).T
            self.base=np.array([r[:,None]*self.e+h[:,None]*self.Z,self.e+w[:,None]*self.Z,r[:,None]*self.t,
                          wp[:,None]*self.Z,self.t,-r[:,None]*self.e])
            self.spl=[np.repeat(b,len(theta),axis=0) for b in F.profile_kernel(25,rr,rad.a,rad.b)]
            self.cut=F.switch(r,rad.a,.69);self.h0=rad.h0
        def world(self,c,der):
            X=self.base.copy();n=len(self.u)
            if der:B=np.zeros((6,n,3,len(c)))
            for i,(k,t,p) in enumerate(LABEL):
                q=c[19*i:19*i+19]
                if not der and not np.any(q):continue
                co=np.cos(k*self.u);si=np.sin(k*self.u)
                a,ap=(si,k*co) if p else (co,-k*si)
                a,ap=a[:,None],ap[:,None];app=-k*k*a
                if t==0:v=a*self.e;dv=ap*self.e+a*self.t;dd=(app-a)*self.e+2*ap*self.t
                elif t==1:v=a*self.t;dv=ap*self.t-a*self.e;dd=(app-a)*self.t-2*ap*self.e
                else:v=a*self.Z;dv=ap*self.Z;dd=app*self.Z
                for ij,(d,s) in enumerate(((v,0),(v,1),(dv,0),(v,2),(dv,1),(dd,0))):
                    row=self.spl[s];X[ij]+=(row@q)[:,None]*d
                    if der:B[ij,:,:,19*i:19*i+19]=d[:,:,None]*row[:,None,:]
            co,dr,drr=[v[:,None] for v in self.cut];W=self.base.copy();W[0,:,2]-=self.h0
            def include(R,b):
                z=W@R.T;z[0]+=b
                return np.array([co*z[0],dr*z[0]+co*z[1],co*z[2],
                    drr*z[0]+2*dr*z[1]+co*z[3],dr*z[2]+co*z[4],co*z[5]])
            R,dR=pose(c[-6:-3]);X+=include(R-np.eye(3),c[-3:])
            if not der:return X
            for j,G in enumerate(dR):B[:,:,:,-6+j]=include(G,np.zeros(3))
            for j,v in enumerate(np.eye(3)):B[:,:,:,-3+j]=include(np.zeros((3,3)),v)
            return X,B
    from types import SimpleNamespace
    return SimpleNamespace(Fields=Fields)

def ring(K,F,rad,r,n,c,jac=False):
    primitive=K.primitive
    u=np.arange(n)*2*np.pi/n
    field=F.Fields(rad,[r],u,15,6)
    data=field.world(c,jac)
    Z,B=data if jac else (data,None)
    X,R,T,RR,RT,TT=Z;s=np.linalg.norm(T,axis=1);ell=s.mean()
    sr=(T*RT).sum(1)/s;er=sr.mean();h=(R*T).sum(1)/s
    arc=primitive(s);ar=primitive(sr)
    W=h+er*arc/ell-ar;meanW=(W*s).mean()/ell;W=W-meanW;S=(R*R).sum(1)-h*h
    if np.min(s)<=0 or np.min(S)<=0:raise ArithmeticError('invalid material immersion')
    P=S+W*W;A=(s*P).mean()/ell
    G=np.ones((n,2,2));G[:,0,0]=P/A;G[:,1,0]=G[:,0,1]=W/np.sqrt(A)
    lam,V=np.linalg.eigh(G)
    N=np.cross(R,T);N/=np.linalg.norm(N,axis=1)[:,None]
    I=np.array([R,T]).transpose(1,0,2);inv=np.linalg.inv(np.linalg.cholesky(I@I.swapaxes(1,2)))
    II=np.einsum('nki,ni->nk',np.array([RR,RT,TT]).transpose(1,0,2),N)[:,[0,1,1,2]].reshape(n,2,2)
    focal=.29*abs(np.linalg.eigvalsh(inv@II@inv.swapaxes(1,2))).max()
    row=dict(error=float(abs(lam-1).max()),focal=float(focal),projection=float(N[:,2].min()),
             radial_target=[A+meanW**2,ell*meanW,ell**2],shear=float(abs(W).max()),schur=[float(S.min()),float(S.max())],
             top_height=float(.315-X[:,2].min()),bottom_height=float(.315-X[:,2].max()),
             maximum_projected_radius=float(np.linalg.norm(X[:,:2],axis=1).max()))
    row["squared_error"]=float(np.mean((G[:,0,0]-1)**2+2*G[:,0,1]**2))
    if not jac:return row
    def dot(x,b):return np.einsum('ni,nij->nj',x,b)
    ds=dot(T,B[2])/s[:,None];dell=ds.mean(0)
    dsr=(dot(RT,B[2])+dot(T,B[4])-sr[:,None]*ds)/s[:,None]
    dh=(dot(T,B[1])+dot(R,B[2])-h[:,None]*ds)/s[:,None]
    dW=dh+(arc/ell)[:,None]*dsr.mean(0)+(er/ell)*primitive(ds)-(er*arc/ell**2)[:,None]*dell-primitive(dsr)
    dmean=(ds*W[:,None]+s[:,None]*dW).mean(0)/ell
    dW-=dmean[None,:]
    dS=2*(dot(R,B[1])-h[:,None]*dh);dP=dS+2*W[:,None]*dW
    dA=(ds*P[:,None]+s[:,None]*dP).mean(0)/ell-A*dell/ell
    da=dP/A-G[:,0,0,None]*dA/A
    db=dW/np.sqrt(A)-G[:,0,1,None]*dA/(2*A)
    row["squared_error_gradient"]=2*np.mean((G[:,0,0,None]-1)*da+2*G[:,0,1,None]*db,axis=0)
    loads=[]
    for i,sign in ((0,-1),(1,1)):
        price=sign*(lam[:,i]-1);idx=np.argsort(-price)[:6]
        v=V[idx,:,i];vx,vy=v[:,0,None],v[:,1,None]
        grad=sign*(vx*vx*da[idx]+2*vx*vy*db[idx])
        loads.extend(zip(price[idx],grad))
    return row,loads

def main(argv):
    fs,ps,cs,bs,ds,ks,ms,nest,interval,parent,radial,out=map(Path,argv)
    import importlib.util
    def module(p,n):
        sp=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
    F0,P,C,B,D,K,M,N,J=[module(p,n) for p,n in zip((fs,ps,cs,bs,ds,ks,ms,nest,interval),'FPCBDKMNJ')]
    rad=D.reference(F0,P,C,B,radial);F=instrument(F0)
    pfile=next(parent.rglob('actual-free-pose-third-hu-world-family.json'));old=json.loads(pfile.read_text());st=len(old['records'])
    if st!=14:raise ValueError('the fourteen attained free-plate worlds are required')
    baseold=np.load(pfile.parent/('whole-hu-world-with-free-inner-pose-%02d.npz'%st))['coefficient']
    current=lift(baseold);c=current.copy();p,q=old['registered_phases'];out.mkdir(parents=True,exist_ok=True)
    actual_cap=json.loads(next(parent.rglob('complete-phase-and-diameter-enclosure-of-the-new-free-inner-plate.json')).read_text())
    transfer=[]
    for rad1 in (.02,.11,.325,.455,.678,.875,.97):
        th=np.arange(47)*2*np.pi/47
        z=F0.Fields(rad,[rad1],th,25,8).world(baseold,False);y=F.Fields(rad,[rad1],th,25,8).world(c,False)
        transfer.append(float(np.max(abs(z-y)/(1+abs(z)))))
    if max(transfer)>1.e-11:raise ArithmeticError(('full chiral six-jet transfer',transfer))
    if actual_cap['angular_clock_unresolved_radial_cells'] or actual_cap['least_normalized_tangent_speed']<=0:
        raise ValueError('positive arclength chart not certified on the actual parent')
    cap_n=actual_cap['cap_radius_upper'];side_n=actual_cap['diameter_upper']//2
    if max(cap_n,side_n)*2000000>=2774474*J.S:raise ValueError('planned diameter budget does not enclose the actual nine input fields')
    # Fixed decimal budget; signed focal numerator from the stored kernel is at radius .29.
    rstar=.2774474;fmax=float(Fraction(29,100)/Fraction(2774474,10000000))
    def bound(z):
        # At fixed material point, every radial B-spline is a partition of unity, and
        # the polar rigid block rotates a vector of length < 1.26. Use 1.27 here.
        groups=z[:-6].reshape(-1,19);base=current[:-6].reshape(-1,19);v=[Fraction(0)]*3
        exact=lambda u:Fraction.from_float(float(u))
        for j,(k,t,phase) in enumerate(LABEL):
            v[t]+=max(abs(exact(a)-exact(b)) for a,b in zip(groups[j],base[j]))
        ds=[abs(exact(a)-exact(b)) for a,b in zip(z[-6:],current[-6:])]
        point=J.root(J.I(sum(q*q for q in v)))[1]+J.I(Fraction(127,100)*sum(ds[:3])+sum(ds[3:]))[1]
        return cap_n+point
    def scan(z,rs,na):
        class Space:
            @staticmethod
            def Fields(rad,rr,theta,n,k):return F.Fields(rad,rr,theta,25,8)
        rr=[ring(K,Space,rad,float(x),na,z) for x in rs]
        return dict(error=max(x['error'] for x in rr),raw_focal=max(x['focal'] for x in rr),
          physical_focal=max(x['focal'] for x in rr)/fmax,projection=min(x['projection'] for x in rr),
          height=min(x['bottom_height'] for x in rr),projected_radius=max(x['maximum_projected_radius'] for x in rr),
          error_r=float(rs[np.argmax([x['error'] for x in rr])]),focal_r=float(rs[np.argmax([x['focal'] for x in rr])]))
    class Space:
        @staticmethod
        def Fields(rad,rr,theta,n,k):return F.Fields(rad,rr,theta,25,8)
    rings=np.unique(np.r_[.003,.013,.035,.04,rad.breaks,np.linspace(rad.a,rad.b,56),rad.g[0][0]+.00047,rad.g[1][0]-.00052])
    fine=np.unique(np.r_[.0017,.021,.04,rad.breaks,np.linspace(rad.a,rad.b,103),rad.g[0][0]+.00036,rad.g[1][0]-.00049,1.057])
    par=scan(c,fine,131);marks,grad,weights=N.signed(F,K,M,rad,c,p,q,True)
    fdvec=.02*np.sin(np.arange(len(c))*.37);fdvec[-6:]=np.array([.3,-.5,.2,-.7,.37,.42])
    hh=1e-6
    m1=N.signed(F,K,M,rad,c+hh*fdvec,p,q,False,weights);m0=N.signed(F,K,M,rad,c-hh*fdvec,p,q,False,weights)
    err=abs((m1-m0)/(2*hh)-grad@fdvec)/(1+abs(grad@fdvec))
    if err>1e-6:raise ArithmeticError(('actual moving polar plate sensitivity',err))
    trial=c+.003*fdvec;z0,zz=ring(K,F,rad,.48,67,trial,True)
    def en(c0):return ring(K,F,rad,.48,67,c0)['squared_error']
    fdE=(en(trial+hh*fdvec)-en(trial-hh*fdvec))/(2*hh);eerr=abs(fdE-z0['squared_error_gradient']@fdvec)/(1+abs(fdE))
    if eerr>2e-7:raise ArithmeticError(('actual off-mirror mean tensor derivative',eerr))
    print('LIFT, NON-MIRROR METRIC AND POSE DERIVATIVES',max(transfer),eerr,err,flush=True)
    history=[];reject=[];left=min(marks.values());initial_metric=par['error']
    print('COMPLETE ATTAINED PARENT, FREE PLATE LOAD, SIGNED WITNESS',actual_cap,err,par,marks,flush=True)
    def save():
        np.savez_compressed(out/('complete-chiral-hu-cap-and-metric-%02d.npz'%len(history)),coefficient=c)
        (out/'attained-chiral-hu-caps-and-the-full-registered-mean-metric.json').write_text(json.dumps(dict(parent_enclosure=actual_cap,
          registered_phases=[p,q],parent_witness=left,truth=par,marks=marks,records=history,rejected=reject,
          full_field_degrees=len(c),transfer=transfer,mixed_metric_check=eerr,parent_metric=initial_metric,diameter_budget=2.774474,projection_and_curvature_sampled=True,
          coefficient_perturbation_radius_upper=bound(c)),indent=2))
    save()
    for st in range(16):
        rings=np.unique(np.r_[rings,par['error_r'],par['focal_r']])
        G=[];H=[]
        for rad0 in rings:
            _,ee=ring(K,Space,rad,float(rad0),73,c,True);G.extend(ee)
            H.extend(N.geometry(F,rad,float(rad0),73,c))
        es=np.array([x[0] for x in G]);ej=np.vstack([x[1] for x in G]);fs=np.array([x[0] for x in H]);fj=np.vstack([x[1] for x in H])
        marks,grad,weights=N.signed(F,K,M,rad,c,p,q,True);prev=min(marks.values());yes=False
        # Finite designs are compared on a common registered radial metric coming from
        # each actual candidate. The true .30 material threshold remains the endpoint goal.
        for price,tr in ((.025,.014),(.09,.006),(.35,.0025)):
            ub=min(initial_metric+.007,par['error']+.0015)
            A=np.vstack((np.c_[ej,-np.ones(len(G))],np.c_[fj,np.zeros(len(H))]))
            sol=linprog(np.r_[-grad,price],A_ub=A,b_ub=np.r_[-es,.998*fmax-fs],
               bounds=[(-tr,tr)]*(len(c)-6)+[(-2.4*tr,2.4*tr)]*3+[(-1.8*tr,1.8*tr)]*3+[(0,ub)],method='highs')
            if not sol.success:continue
            for k in range(9):
                gain=2.**-k;test=c+gain*sol.x[:-1]
                size=bound(test)
                if 2*max(side_n,size)*1000000>2774474*J.S:continue
                rough=scan(test,rings,73)
                if rough['error']>ub+.0002 or rough['physical_focal']>.999 or rough['projection']<.04:continue
                val=scan(test,fine,131)
                if val['error']>ub or val['physical_focal']>.999 or val['projection']<.04 or val['height']<.278 or val['projected_radius']>1.0600000001:
                    rings=np.unique(np.r_[rings,val['error_r'],val['focal_r']]);reject.append(val);continue
                w=N.signed(F,K,M,rad,test,p,q,False);lo=min(w.values())
                if lo<=prev+max(1e-6,.05*max(val['error']-par['error'],0)):continue
                c=test;par=val;marks=w;history.append(dict(gain=gain,physical_central_pose=c[-6:].tolist(),odd_sector=float(max(np.max(abs(c[19*i:19*(i+1)])) for i,(k,t,ph) in enumerate(LABEL) if (k==0 and t==1) or (k and ph!=(1 if t==1 else 0)))),
                   marks=w,independent=val,cap_radius_numerator_bound=size));save();yes=True
                print('ACTUAL INCREASE OF BOTH-SIGN MARK WITH THE MOVING INNER PLATE',len(history),w,val,flush=True);break
            if yes:break
        if not yes:break
    print('FINAL WHOLE CHIRAL FIELD BUDGET AND FOCAL, ACTUAL RETURN',bound(c)/J.S,len(history),par,marks,flush=True)
if __name__=='__main__':main(sys.argv[1:])
