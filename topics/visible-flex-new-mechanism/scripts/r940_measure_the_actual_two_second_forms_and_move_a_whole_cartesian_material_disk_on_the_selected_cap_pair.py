"""Read the attained two-world fields at arbitrary material points in the regular Cartesian cap disk."""
from pathlib import Path
import numpy as np
from r940_install_a_single_congruent_pole_patch_and_price_every_transition_jet_on_the_two_attained_macro_waist_cap_worlds import actual,weights,Disk
from r940_cover_the_entire_registered_material_disk_with_two_independent_physical_spline_fields_against_both_finite_gram_pencils import disk_jets,basis,cardinal,previous_fields,previous_change
class Points:
    def __init__(self,p,y,u):
        self.y=np.asarray(y);self.u=np.asarray(u);self.w=weights(p,self.y)
class FinalPair:
    def __init__(self,root,field):
        self.d=Disk(root);f,=root.rglob('actual-local-world-fields-on-the-registered-cap-pair.npz');old=np.load(f);self.dc=old['coeff'];self.loc=old['centers'];self.width=old['radii'];self.M=old['polar']
        z=np.load(field);self.c=z['coefficients'];self.centers=z['centers'];self.m=int(z['m']);self.D=float(z['D0_upper'])
    def jets(self,y,u,positions=False):
        d=self.d
        if np.max(y)>.999:
            y=np.asarray(y,dtype=np.longdouble);u=np.asarray(u,dtype=np.longdouble)
        w=Points(d.p,y,u);s=slice(None);v=actual(d,w.y,w.u,self.M);v=previous_change(v,previous_fields(w,s,d,self.loc,self.width),self.dc)
        B=basis(w,d,s,self.m,self.centers);v+=np.einsum('nks,tsj->tnkj',B,self.c);z,p,q,xx,xy,yy=disk_jets(w,d,s);J=np.stack((p,q),axis=1);det=J[:,0,0]*J[:,1,1]-J[:,0,1]*J[:,1,0]
        Ji=np.stack((J[:,[1,0],1]*[1,-1],J[:,[1,0],0]*[-1,1]),axis=1)/det[:,None,None]
        T=Ji@v[:,:,1:3];dd=v[:,:,3:6]-np.stack((xx,xy,yy),axis=1)@T;K=np.stack((dd[:,:,[0,1]],dd[:,:,[1,2]]),axis=2)
        H=np.einsum('nai,tnijk,nbj->tnabk',Ji,K,Ji,optimize=True)
        pair=(np.asarray(T,float),np.asarray(H,float))
        if positions:return (np.asarray(v[:,:,0],float),)+pair
        return pair
    def corner(self):
        d=self.d;p=d.p;u=np.array([0.,np.pi/2]);z=np.exp(1j*u)+np.exp(1j*np.outer(u,p.w.k))@p.w.H[-1,0]
        T=2*np.stack((np.column_stack((z.real*p.scale[0],z.imag*p.scale[1],np.zeros(2))),(np.eye(2)+self.M.sum(axis=0)).T@d.poleT))
        local=[]
        for q,r in zip(self.loc,self.width):
            a=-q/r;h=max(0.,1-a@a);g=-8*h**3*a/r
            local.extend((g,a[0]*g+h**4*np.array([1/r,0.]),a[1]*g+h**4*np.array([0.,1/r])))
        T+=2*np.array(local).T@self.dc
        X,X1,_=cardinal(-self.centers[:,0]);Y,Y1,_=cardinal(-self.centers[:,1])
        T+=self.m*np.stack((X1*Y,X*Y1))@self.c
        return T

import json,sys
from fractions import Fraction
from scipy import sparse
import clarabel
from r940_install_a_single_congruent_pole_patch_and_price_every_transition_jet_on_the_two_attained_macro_waist_cap_worlds import TAU
def det2(A):return A[:,0,0]*A[:,1,1]-A[:,0,1]*A[:,1,0]
def pack(A):return np.stack((A[:,0,0],A[:,0,1],A[:,1,1]),axis=1)
def second(T,H):
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None];return np.einsum('nabj,nj->nab',H,N)
class Chart:
    def __init__(self,m=4):
        self.m=m;self.shape=np.array([(i,j) for i in range(-m-1,m+2) for j in range(-m-1,m+2) if max(abs(i)-2,0)**2+max(abs(j)-2,0)**2<m*m]);self.n=len(self.shape)
        x,dx,_=cardinal(-self.shape[:,0]);y,dy,_=cardinal(-self.shape[:,1]);self.B0=x*y;self.d0=m*np.stack((dx*y,x*dy))
    def basis(self,y,u):
        r=np.sqrt(1-y);z=r[:,None]*np.stack((np.cos(u),np.sin(u)),axis=1);k=self.m
        x,dx,_=cardinal(k*z[:,0,None]-self.shape[None,:,0]);b,db,_=cardinal(k*z[:,1,None]-self.shape[None,:,1])
        t=np.clip(y/.24,0,1);h=t**3*(10-15*t+6*t*t);dh=-2*z*(30*(t*(1-t))**2/.24)[:,None]
        B=x*b-self.B0;g=h[:,None,None]*k*np.stack((dx*b,x*db),axis=1)+dh[:,:,None]*B[:,None];return z,h[:,None]*B,g
    def lip(self,C):
        p={tuple(v):[Fraction.from_float(float(x)) for x in q] for v,q in zip(self.shape,C)};zero=(Fraction(0),Fraction(0))
        diff=[Fraction(0),Fraction(0)]
        for i in range(-self.m-3,self.m+3):
            for j in range(-self.m-3,self.m+3):
                a=p.get((i,j),zero)
                for l,key in enumerate(((i+1,j),(i,j+1))):
                    b=p.get(key,zero);diff[l]=max(diff[l],sum(abs(u-v) for u,v in zip(a,b)))
        size=max(sum(abs(t) for t in q) for q in p.values())
        return self.m*sum(diff)+Fraction(125,4)*size
class Held:
    def __init__(self,world,chart,yy,uu):
        y,u=np.meshgrid(yy,uu,indexing='ij');self.y=y.ravel();self.u=u.ravel();self.shape=y.shape;self.chart=chart;self.world=world
        L=[];b=[]
        for j in range(0,len(self.y),256):
            t,h=world.jets(self.y[j:j+256],self.u[j:j+256]);g=t[0]@t[0].swapaxes(1,2);L.extend(np.linalg.inv(np.linalg.cholesky(g)));b.extend(second(t[0],h[0]))
        self.L=np.array(L);self.b0=np.array(b)
    def evaluated(self,C,ids,der):
        y=self.y[ids];u=self.u[ids];L=self.L[ids]
        if np.max(y)>.999:
            y=y.astype(np.longdouble);u=u.astype(np.longdouble)
        z,B,G=self.chart.basis(y,u);disp=B@C
        Y=y-2*np.einsum('ni,ni->n',z,disp)-np.einsum('ni,ni->n',disp,disp);U=u+np.arctan2(z[:,0]*disp[:,1]-z[:,1]*disp[:,0],np.einsum('ni,ni->n',z,z+disp))
        if Y.min() < -2e-14 or Y.max()>=1:raise ValueError('charted regular annulus escaped')
        T,H=self.world.jets(np.maximum(Y,0.),U);J=np.eye(2)+G@C;LJ=L@J;E=LJ@T[1];R=E@E.swapaxes(1,2)-np.eye(2)
        if not der:return np.asarray(R,float)
        b0=L@self.b0[ids]@L.swapaxes(1,2);bt=LJ@second(T[1],H[1])@LJ.swapaxes(1,2)
        scale=np.array([1.,np.sqrt(2),1.]);a=pack(b0)*scale;b=pack(bt)*scale;S=np.cross(a,b);n=np.linalg.norm(S,axis=1);sine=n/np.maximum(1e-20,np.linalg.norm(a,axis=1)*np.linalg.norm(b,axis=1));S/=np.maximum(n,1e-20)[:,None];det=S[:,0]*S[:,2]-.5*S[:,1]**2;cols=[];grad=L@G
        for ax in (0,1):
            W=LJ@H[1,:,:,ax];d=grad[:,:,:,None]*T[1,:,ax,None,:][:,None]+B[:,None,:,None]*W[:,:,None]
            h=np.einsum('nijk,nlk->nilj',d,E);g=h+h.swapaxes(1,2);cols.append(np.stack((g[:,0,0],g[:,0,1],g[:,1,1]),axis=1))
        D=np.stack(cols,axis=-1).reshape(len(y),3,-1)
        return tuple(np.asarray(a,float) for a in (R,D,S,sine,det))
    def score(self,C):
        E=np.concatenate([self.evaluated(C,slice(j,j+256),False) for j in range(0,len(self.y),256)]);return abs(np.linalg.eigvalsh(E)).max(axis=1)
def exactpole(w,m,C,der):
    P,Q=w.corner();L=np.linalg.inv(np.linalg.cholesky(P@P.T));J=np.eye(2)+m.d0@C;T=L@J@Q;R=T@T.T-np.eye(2)
    if not der:return R
    G=L@m.d0;cols=[]
    for ax in (0,1):
        d=G[:,:,None]*Q[ax];A=np.einsum('ijk,lk->ilj',d,T);A+=A.swapaxes(0,1).copy();cols.append(np.stack((A[0,0],A[0,1],A[1,1])))
    return R,np.stack(cols,axis=-1).reshape(3,-1)
def proposal(R,D,penalty,linear,trust):
    n=len(linear);forms=[];rhs=[];cones=[]
    for sign in (-1,1):
        p=sign*R;A=sign*D;z=np.stack((.5*(A[:,0]+A[:,2]),.5*(A[:,0]-A[:,2]),A[:,1]),axis=1)
        forms.append(sparse.hstack((sparse.csc_matrix(-z.reshape(-1,n)),np.tile([-1.,0,0],len(R))[:,None]),format='csc'));rhs.append(np.column_stack((p.trace(axis1=1,axis2=2)/2,(p[:,0,0]-p[:,1,1])/2,p[:,0,1])).ravel());cones.extend(clarabel.SecondOrderConeT(3) for _ in R)
    eye=sparse.eye(n,format='csc')
    for A in (eye,-eye):
        forms.append(sparse.hstack((A,sparse.csc_matrix((n,1))),format='csc'));rhs.append(np.full(n,trust));cones.append(clarabel.NonnegativeConeT(n))
    cfg=clarabel.DefaultSettings();cfg.verbose=False;sol=clarabel.DefaultSolver(sparse.block_diag((sparse.triu(penalty),sparse.csc_matrix((1,1))),format='csc'),np.r_[linear,1.],sparse.vstack(forms,format='csc'),np.concatenate(rhs),cones,cfg).solve()
    return np.asarray(sol.x[:-1]).reshape(-1,2) if str(sol.status) in ('Solved','AlmostSolved') else None
def main(root,out):
    out.mkdir(exist_ok=True);f,=root.rglob('actual-distributed-global-two-cap-fields.npz');world=FinalPair(root,f);m=Chart();C=np.zeros((m.n,2))
    ys=np.unique(np.r_[0.,(np.arange(65)+.6)/65,np.arange(60,512,6)/512,[.9453125,.861328125,.875,.99609375,1-1e-7]]);us=TAU*(np.arange(91)+.559)/91
    w=Held(world,m,ys,us);err=w.score(C);peak=float(max(err.max(),abs(np.linalg.eigvalsh(exactpole(world,m,C,False))).max()));base=peak;hist=[];stack=[];trust=.0009;forced=set()
    for it in range(10):
        ids0=np.arange(0,len(err),13);R0=[];D0=[];S0=[];sin0=[];det0=[]
        for a in np.array_split(ids0,(len(ids0)+191)//192):
            r,g,z,h,dd=w.evaluated(C,a,True);R0.extend(r);D0.extend(g);S0.extend(z);sin0.extend(h);det0.extend(dd)
        R0,D0,S0,sin0,det0=map(np.asarray,(R0,D0,S0,sin0,det0));wt=np.array([1.,np.sqrt(2),1.]);J=D0*wt[None,:,None];e=pack(R0)*wt
        active=(sin0>.025)&(abs(det0)>.03);j=np.einsum('ni,nic->nc',S0,J);res=np.einsum('ni,ni->n',S0,e);J=J.reshape(-1,2*m.n);e=e.ravel()
        H=(J.T@J+2*j[active].T@j[active])*(14/len(ids0))+.25*np.eye(2*m.n);grad=(J.T@e+2*j[active].T@res[active])*(14/len(ids0))
        if it==0:
            v=np.sin(np.arange(C.size)*.51).reshape(C.shape);ix=ids0[::17];rr,dd,*_=w.evaluated(C,ix,True);a=1.e-7;check=(w.evaluated(C+a*v,ix,False)-w.evaluated(C-a*v,ix,False))/(2*a);fd=abs(pack(check)-dd@v.ravel()).max()
            T,Hess=world.jets(np.array([1-1e-10]),np.array([.53]));polegap=float(np.max(abs(T[:,0]-world.corner())))
            print('GENUINE CARTESIAN POLE AND DERIVATIVE',polegap,fd,'RANK SURVEY',len(ids0),int(active.sum()),np.quantile(sin0,[.1,.5,.9]),np.quantile(abs(det0),[.1,.5,.9]),'FIRST',peak,flush=True)
            if fd>9e-6 or polegap>.0004:raise ValueError('regular coordinate or pole mismatch')
        loc=err.reshape(w.shape);ids=set(np.argsort(err)[-55:])|forced
        for a in np.array_split(np.arange(len(ys)),14):
            for b in np.array_split(np.arange(len(us)),10):
                ii,jj=np.unravel_index(loc[np.ix_(a,b)].argmax(),(len(a),len(b)));ids.add(a[ii]*len(us)+b[jj])
        ix=np.array(sorted(ids));R,D,*_=w.evaluated(C,ix,True);rp,dp=exactpole(world,m,C,True);direction=proposal(np.concatenate((R,rp[None])),np.concatenate((D,dp[None])),H,grad,trust)
        accepted=False
        if direction is not None:
            for back in range(8):
                b=2.**-back;new=C+b*direction;lip=m.lip(new)
                if lip>=Fraction(3,5):continue
                v=w.score(new);forced.add(int(v.argmax()));p=float(max(v.max(),abs(np.linalg.eigvalsh(exactpole(world,m,new,False))).max()))
                if p>=peak-2e-7:continue
                C,err,peak=new,v,p;hist.append(dict(step=it,alpha=b,peak=p,lip=float(lip)));stack.append(C.copy());print('TRUE CARTESIAN MATERIAL STEP',hist[-1],flush=True);accepted=True;break
        trust=np.clip(trust*(1.15 if accepted else .43),.000012,.002)
    y=np.unique(np.r_[np.arange(512)/512,(np.arange(173)+.63)/173,np.arange(21)/21,1-1.8e-7]);u=TAU*(np.arange(233)+.719)/233
    fine=Held(world,m,y,u);old=float(max(fine.score(np.zeros_like(C)).max(),abs(np.linalg.eigvalsh(exactpole(world,m,np.zeros_like(C),False))).max()))
    if abs(old-.025753861367402653)>4e-7:raise ValueError('independent initial spectrum mismatch')
    best=None;val=old;held=[]
    for ix in sorted(set(range(0,len(stack),3))|({len(stack)-1} if stack else set())):
        c=stack[ix];v=fine.score(c);p0=float(abs(np.linalg.eigvalsh(exactpole(world,m,c,False))).max());px=max(v.max(),p0);j=int(v.argmax());held.append((ix,float(px),p0,float(fine.y[j]),float(fine.u[j])))
        if px<val:best=ix;val=px;np.savez_compressed(out/'actual-regular-complete-material-disk-on-the-selected-cap-worlds.npz',chart=c,sites=m.shape,m=m.m,D0=world.D)
    print('REFINED FULL MATERIAL AND POLE',json.dumps(dict(parent=old,best=best,held=held,D0=world.D)),flush=True);(out/'actual-chart-and-curvature-rank.json').write_text(json.dumps(dict(history=hist,held=held,best=best)))
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
