"""Use the induced metric of the actual initial world, in its original
harmonic label, as the fixed reference. A periodic interpolation tables
the three entries for the optimizer. The final audit evaluates the actual
initial tangent differential at every recovered material point."""
from pathlib import Path
import numpy as np
from scipy.ndimage import spline_filter
from scipy.spatial import cKDTree
from scipy.optimize import linprog
from scipy.sparse import hstack,csr_matrix
from joint_gauged_physical_area_and_harmonic_invariants import Physical,directional_jet,SPEC
from actual_coupled_area_physics import (broad_patch,bowl,chart,mix,spatial,material,
    time_pair,lift_inverse,report)
from complete_registered_tensor import Controls,cardinal
from all_time_embedded_reference import exact_lip
from realizable_quartic_initial_comparison import selected

class Actual:
    def __init__(self,p):
        self.f=Physical(p)
        a=np.load(p/'physically_strained_equal_area_torus_and_registered_curvature_controlled_reference.npz')
        self.tk=a['time'];self.c=a['control'];self.spec=list(zip(*(a[v] for v in SPEC)))
        self.ctrl=Controls(self.f.w.at['anchors'],(9,11),(1,1),9)
    def world(self,t,q):
        W=self.f.raw(t,q);Y=W.copy();tree=cKDTree(W[:,0]);c=mix(t,self.tk,self.c)
        for value,(kind,center,n,axis,h,_) in zip(c,self.spec):
            if value==0:continue
            ii=np.array(tree.query_ball_point(center,h),int);sl=W[ii]
            v=bowl(sl,center,axis,h) if kind==2 else broad_patch(sl,center,h)
            if kind==3:v=directional_jet(sl,center,axis,v)
            Y[ii]+=value*v[:,:,None]*n
        return Y
    def inverse_initial(self,p):
        f=self.f;offs=f.w.f.offset[0];kn=f.w.f.R[0]
        if np.any(f.C[0]) or np.any(self.c[0]):raise ArithmeticError('initial diagram')
        q,J=lift_inverse(p+offs,kn)
        if abs((chart(q,kn)[0]-p-offs+.5)%1-.5).max()>1e-8:raise ArithmeticError('initial inverse')
        X=self.world(0.,q)[:,1:3];S=np.linalg.solve(J.transpose(0,2,1),X)
        return S@S.transpose(0,2,1)
    def phases(self,times,shape,offset):
        q=material(shape,offset);result=[];f=self.f
        for t in times:
            W=self.world(t,q);T=W[:,1:3];ar=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1).mean()
            p,J=chart(q,mix(t,f.w.f.tp,f.w.f.R));p=(p-mix(t,f.w.f.tp,f.w.f.offset))%1
            c=mix(t,f.cs.tem,f.C);V,Vx,Vy=spatial(p,f.cs.shape)
            J=(np.eye(2)+np.stack((Vx@c,Vy@c),axis=-1))@J;p=(p+V@c)%1
            S=np.linalg.solve(J.transpose(0,2,1),T)
            result.append(Phase(t,p,(S@S.transpose(0,2,1))*(self.f.A0/ar if t else 1.),self.ctrl))
        return result

def pack(G):return np.stack((G[:,0,0],G[:,0,1],G[:,1,1]),axis=-1)
def matrix(v):
    return np.stack((v[:,0],v[:,1],v[:,1],v[:,2]),axis=1).reshape(-1,2,2)

class Reference:
    def __init__(self,f,sh):
        self.f=f;self.shape=sh
        z=np.indices(sh).reshape(2,-1).T/np.array(sh)
        v=np.vstack([pack(f.inverse_initial(z[j:j+1600])) for j in range(0,len(z),1600)]).reshape(*sh,3)
        self.C=np.stack([spline_filter(v[:,:,k],order=3,mode='grid-wrap') for k in range(3)],axis=-1)
    def at(self,z,true=False):
        if true:return self.f.inverse_initial(z),None
        a,h,dx=cardinal(z[:,0],self.shape[0]);b,k,dy=cardinal(z[:,1],self.shape[1]);v=self.C[a[:,:,None],b[:,None,:]]
        def sample(x,y):return matrix(np.einsum('ni,nj,nijk->nk',x,y,v,optimize=True))
        return sample(h,k),np.stack((sample(dx,k),sample(h,dy)),axis=-1)

class Phase:
    def __init__(self,t,p,G,ctrl):
        self.t=t;self.p=p;self.G=G
        self.b,self.x,self.y=spatial(p,ctrl.shape)
        self.cell=np.floor(p*ctrl.shape).astype(int)@np.array([ctrl.shape[1],1])
    def price(self,c,ref,active=False,true=False,slots=None):
        p=(self.p+self.b@c)%1;J=np.eye(2)+np.stack((self.x@c,self.y@c),axis=-1)
        g,H=ref.at(p,true);M=J.transpose(0,2,1)@g@J;R=np.linalg.inv(np.linalg.cholesky(M))
        E,V=np.linalg.eigh(R@self.G@R.transpose(0,2,1));e=np.array([E[:,0].min(),E[:,1].max()])
        if not active:return e
        V=R.transpose(0,2,1)@V;vals=[];design=[];idx=[]
        for k,side in ((0,-1),(1,1)):
            v=side*(E[:,k]-1);i=selected(v,self.cell,8) if slots is None else slots[k]
            U=V[i,:,k];w=(J[i]@U[:,:,None])[:,:,0];dg=np.einsum('ni,nijd,nj->nd',w,H[i],w);dJ=2*np.einsum('nij,nj->ni',g[i],w)
            work=self.b[i,:,None]*dg[:,None,:]+(self.x[i]*U[:,0,None]+self.y[i]*U[:,1,None])[:,:,None]*dJ[:,None,:]
            design.append((-side*E[i,k])[:,None,None]*work);vals.extend(v[i]);idx.append(i)
        return e,np.asarray(vals),np.concatenate(design),idx

def evaluate(nodes,f,ref,x,active=False,true=False,slots=None):
    fields,_=f.ctrl.fields(np.r_[x,np.zeros(3)]);prices=[];rows=[];values=[];indices=[]
    for i,n in enumerate(nodes):
        j,h=time_pair(n.t,f.ctrl.tem);c=(1-h)*fields[j]+h*fields[j+1]
        z=n.price(c,ref,active,true,None if slots is None else slots[i])
        prices.append(z[0] if active else z)
        if not active:continue
        v,d,idx=z[1:];A=np.zeros((len(v),f.ctrl.nm))
        for k,w in ((j,1-h),(j+1,h)):
            if k and w:A[:,f.ctrl.starts[k]:f.ctrl.starts[k+1]]=w*f.ctrl.place(k,d)
        rows.append(A);values.extend(v);indices.append(idx)
    e=np.array(prices);summary=np.array([e[:,0].min(),e[:,1].max()])
    return (summary,np.vstack(rows),np.array(values),indices) if active else summary

def error(v):return max(1-v[0],v[1]-1)

def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=Actual(p)
    ref=Reference(f,(113,127))
    train=f.phases(np.unique(np.r_[np.linspace(0,1,15),(np.arange(9)+.519)/9]),(31,37),.243)
    watch=f.phases(np.r_[0,1,(np.arange(23)+.437)/23],(37,43),.647);work=train+watch
    x=np.zeros(f.ctrl.nm);r=evaluate([train[-1]],f,ref,x,True)
    d=np.random.default_rng(2251).normal(size=len(x))*.001;step=2**-18
    a=evaluate([train[-1]],f,ref,step*d,True,slots=r[-1])[2];b=evaluate([train[-1]],f,ref,-step*d,True,slots=r[-1])[2]
    fd=float(np.max(abs((a-b)/(2*step)-r[1]@d)))
    if fd>4e-6:raise ArithmeticError(('metric registration differential',fd))
    start=evaluate(work,f,ref,x);hist=[];trust=1.
    for j in range(23):
        old,J,v,_=evaluate(work,f,ref,x,True);M=csr_matrix(J)
        lp=linprog(np.r_[np.full(2*len(x),.001),1.],A_ub=hstack([M,-M,-np.ones((len(v),1))],format='csr'),
            b_ub=-v,bounds=[(0,.0035*trust)]*(2*len(x))+[(0,5.)],method='highs')
        if not lp.success:hist.append(dict(status=lp.message));break
        delta=lp.x[:len(x)]-lp.x[len(x):-1];ok=False;attempt=[]
        for h in (1.,.5,.25,.125,.0625,.03125):
            y=np.rint((x+h*delta)*2**38)/2**38
            F=f.ctrl.fields(np.r_[y,np.zeros(3)])[0]
            if f.ctrl.lip(F)>=.72:continue
            e=error(evaluate(work,f,ref,y));attempt.append([h,e])
            if e<error(old)-4e-7:x=y;ok=True;break
        hist.append(dict(step=j,accepted=ok,old=old.tolist(),trials=attempt))
        if not ok:trust*=.49
        if trust<.017:break
    del work,train,watch
    check=f.phases(np.r_[0,1,(np.arange(41)+.697)/41],(47,59),.893)
    old=evaluate(check,f,ref,x*0,true=True);actual=evaluate(check,f,ref,x,true=True);approx=evaluate(check,f,ref,x)
    initial=evaluate(check[:1],f,ref,x,true=True)
    L=exact_lip(np.zeros((f.ctrl.n,2)),f.ctrl,x)
    result=dict(accepted=sum(i.get('accepted',False) for i in hist),unknowns=len(x),working=error(start),
        actual_parent=old.tolist(),actual_end=actual.tolist(),interpolated_end=approx.tolist(),end_error=error(actual),
        exact_initial_chart_numerical_identity=initial.tolist(),fd=fd,global_material_displacement_lipschitz=str(L),
        samples=len(check)*len(check[0].p),history=hist,reference='first fundamental form of the current actual initial physical surface, pulled back through its own marked degree one chart; no initial area correction')
    np.savez_compressed(out/'anchored_registration_to_the_current_eight_step_torus_initial_surface.npz',unknown=x,shape=f.ctrl.shape,knots=f.ctrl.tem,
        pivots=f.ctrl.piv,free=f.ctrl.free,registered=actual,parent=old,initial=initial)
    report(out,'actual-current-initial-torus-as-the-single-realized-metric.json',result)
    print('current-initial-torus-metric', {k:v for k,v in result.items() if k!='history'},flush=True)
if __name__=='__main__':main()
