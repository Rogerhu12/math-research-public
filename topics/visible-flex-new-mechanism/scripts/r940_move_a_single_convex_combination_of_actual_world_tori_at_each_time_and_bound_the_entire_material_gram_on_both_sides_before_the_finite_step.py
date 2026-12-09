"""Real section mixtures, one global material tensor and both finite Loewner bounds."""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from eight_actual_world_and_one_full_tensor import Stage,TARGET,NC
from world_covector_harmonic_torus import covectors
from true_world_scale_and_entire_positive_tensor import endpoints
from joint_after_post_parallel import compiled
from constant_area_parallel_repair import report

AXES=np.array([[[1,0,0],[0,-1,0],[0,0,0]],[[0,0,0],[0,1,0],[0,0,-1]],
               [[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],[[0,0,0],[0,0,1],[0,1,0]]],float)
SHIFTS=((2,0),(-2,0),(0,2),(0,-2),(2,2),(-2,-2),(2,-2),(-2,2))
NW=20
def templates(K):
    C=K.astype(float);V=[np.roll(C,tuple(-i for i in xy),axis=(0,1))-C for xy in SHIFTS]
    for A in AXES:
        z=C@A.T*.045;V.extend([z,-z])
    sm=gaussian_filter(C,(3.,3.,0.),mode='wrap')
    h=2*sm-C-gaussian_filter(sm,(3.,3.,0.),mode='wrap')
    V.extend([h,-.5*h]);return np.rint(V).astype(np.int64)
def sb(t,c):
    # Spatial similarity can be applied analytically at every time. The
    # linear initial ramp is allowed by continuity into the C2 topology.
    return np.sqrt(mix(c['scale_time'],t,c['squared_scale'])/2**32)*(1.+(3./128)*min(64*t,1.))
def target(f,t,q):
    z=(q-mix(f['shift_time'],t,f['registered_shift']))%1
    rho=np.exp(Basis(z,21,25,0).jets(f['rho'])[:,0,0])
    return z,rho[:,None,None]*np.linalg.inv(f['H0'])
def pack(A):return A[..., [0,0,1],[0,1,1]]
def unpack(A):return A[..., [0,1,1,2]].reshape(*A.shape[:-1],2,2)
def vpack(v):return np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
class Level:
    def __init__(self,st,V):
        self.b=st.b;self.A=pack(st.Z@st.Z.swapaxes(-1,-2))
        dT=st.p@V[:,:,1:3];du=dT@st.Z.swapaxes(1,2)
        self.lo=pack(du+du.swapaxes(-1,-2))
        self.hi=self.lo+pack(dT@dT.swapaxes(-1,-2))
        self.dT=dT;self.z=st.Z
    def directions(self,w,c,actual=False):
        target=unpack(self.b@c.reshape(-1,3))+np.eye(2)
        V=np.linalg.inv(np.linalg.cholesky(target))
        out=[]
        if actual:
            t=self.z+np.tensordot(w,self.dT,axes=1);G=t@t.swapaxes(-1,-2)
        for col,d in enumerate((self.lo,self.hi)):
            M=G if actual else unpack(self.A+np.tensordot(w,d,axes=1))
            ev,e=np.linalg.eigh(V@M@V.swapaxes(1,2))
            out.append((ev[:,col],(V.swapaxes(1,2)@e)[:,:,col]))
        return out

def add(rows,rhs,n,ids,vals,k):
    rows.append(csr_matrix((vals,(np.zeros(len(ids),int),ids)),shape=(1,n)));rhs.append(float(k))
def metric_row(rows,rhs,n,level,j,i,sg,vec,eps,nt):
    v=vec/np.linalg.norm(vec);P=vpack(v);b=level.b.getrow(i)
    fac=1+sg*eps;Q=level.hi if sg==1 else level.lo
    g=Q[:,i]@P;zero=level.A[i]@P
    inds=np.r_[j*NW+np.arange(NW),nt*NW+(3*b.indices[:,None]+np.arange(3)).ravel(),n-2]
    values=np.r_[sg*g,(-sg*fac*b.data[:,None]*P).ravel(),-1.]
    add(rows,rhs,n,inds,values,sg*(fac-zero))
def loadfiles():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    c=np.load(p/'actual_world_scale_path_and_complete_shared_positive_torus_tensor.npz')
    q=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    return p,o,f,c,q
def main():
    ctx.prec=192;p,o,f,c,old=loadfiles()
    K=f['world'];ts=f['time'];gseed=compiled();nD,dD=direct_diameter(K[0]);r=nD/(dD*10)
    indices=np.unique(np.r_[np.round(np.linspace(0,len(ts)-1,31)).astype(int),
                           np.searchsorted(ts,f['section_time'])])
    tk=ts[indices];nt=len(tk);n=nt*NW+6*NC+2
    extra=np.unique(f['feet'][::8].reshape(-1,2),axis=0)
    q=np.vstack((points((31,37),.289),extra));B=Basis(q,*SH,2)
    rows=[];rhs=[];levels=[];prior=[];granges=[];endV=None
    for j,it in enumerate(indices):
        t=tk[j];scale=sb(t,c);z,G0=target(f,t,q);W=B.jets(K[it].astype(float)/DEN)*scale
        ds=templates(K[it]);dW=np.stack([scale*B.jets(k.astype(float)/DEN) for k in ds])
        st=Stage(W,None,q,z,G0,np.zeros((*TARGET,3)),r,gseed)
        lev=Level(st,dW);levels.append(lev);prior.append(st.price)
        R,rv,kind,_,_=covectors(st,B,9)
        ge=kind!=0;D=R[ge].reshape(ge.sum(),-1)@(scale*ds.reshape(NW,-1)/DEN).T
        J=j*NW+np.arange(NW);granges.append((D,rv[ge]))
        for h,val in zip(D,rv[ge]):add(rows,rhs,n,np.r_[J,n-1],np.r_[h,-1.],.995-val)
        add(rows,rhs,n,J,np.ones(NW),1.)
        if j:
            for a in range(NW):
                for sg in (1,-1):add(rows,rhs,n,[j*NW+a,(j-1)*NW+a],[sg,-sg],.36)
        if j==nt-1:endV=ds
    # Guarantee a finite perturbation budget for both registered component
    # witnesses for every mixture along the segment. The first endpoint is fixed.
    from eight_actual_world_and_one_full_tensor import control_decay
    regs=points((25,29));q0=Basis(regs,*SH,0);q1=Basis(regs+f['registered_shift'][-1],*SH,0)
    X=q0.jets(K[0].astype(float)/DEN)[:,0];Y=sb(1.,c)*q1.jets(K[-1].astype(float)/DEN)[:,0]
    dY=np.array([sb(1.,c)*q1.jets(k.astype(float)/DEN)[:,0] for k in endV])
    for sg,w0 in zip((1.,-1.),old['motion_weights']):
        val,_,_=control_decay(X,Y,w0,sg);w=w0/w0.sum();mu=np.einsum('n,ani->ai',w,dY)
        bound=np.sqrt(np.einsum('n,ani,ani->a',w,dY-mu[:,None],dY-mu[:,None]))
        add(rows,rhs,n,(nt-1)*NW+np.arange(NW),bound,val-.303*nD/dD)
    for a in range(NC):
        i,j=np.unravel_index(a,TARGET)
        for aa in (np.ravel_multi_index(((i+1)%TARGET[0],j),TARGET),
                   np.ravel_multi_index((i,(j+1)%TARGET[1]),TARGET)):
            for h in range(3):
                for sg in (1,-1):
                    add(rows,rhs,n,nt*NW+np.array([3*a+h,3*aa+h]),[sg,-sg],.065)
    for k in range(3*NC):
        for sg in (1,-1):add(rows,rhs,n,[nt*NW+k,nt*NW+3*NC+k],[sg,-1.],0.)
    prior=np.array(prior);prior_eps=max(1.-prior[:,0].min(),prior[:,1].max()-1)
    eps=max(.3,prior_eps-.065)
    bounds=[(0.,0.)]*NW+[(0.,1.)]*((nt-1)*NW)+[(-.16,.16)]*(3*NC)+[(0.,.16)]*(3*NC)+[(0.,None),(0.,None)]
    obj=np.r_[np.full(nt*NW,.00002/nt),np.zeros(3*NC),np.full(3*NC,.003/(3*NC)),1.,8.]
    base=np.zeros(n);best=base.copy()
    score0=prior_eps+10*max(0.,prior[:,2:].max()-.995)
    scorebest=score0
    keys=set();hist=[]
    def append(w,c0,limit):
        added=0;worst=0.
        for j,l in enumerate(levels):
            for idx,(edge,v) in enumerate(l.directions(w[j],c0)):
                sg=2*idx-1
                for i in np.argsort(-sg*(edge-1))[:limit]:
                    y=v[i]/np.linalg.norm(v[i])
                    if y[0]<0:y=-y
                    key=(j,idx,int(i),int(round(y[0]*4096)),int(round(y[1]*4096)))
                    worst=max(worst,sg*(edge[i]-1))
                    if key in keys:continue
                    keys.add(key);metric_row(rows,rhs,n,l,j,i,sg,y,eps,nt);added+=1
        return added,worst
    append(base[:nt*NW].reshape(nt,NW),base[nt*NW:nt*NW+3*NC],5)
    for k in range(12):
        sol=linprog(obj,A_ub=vstack(rows,format='csr'),b_ub=rhs,bounds=bounds,method='highs')
        if not sol.success:raise ArithmeticError('physical shared simplex '+str(sol.message))
        w=sol.x[:nt*NW].reshape(nt,NW);c0=sol.x[nt*NW:nt*NW+3*NC]
        addcount,suff=append(w,c0,4)
        bestline=None
        for step in (.0625,.125,.25,.5,.75,1.):
            scaled=step*w;cc=step*c0
            trial=[l.directions(a,cc,actual=True) for l,a in zip(levels,scaled)]
            tr=max(max(1-b[0][0].min(),b[1][0].max()-1.) for b in trial)
            geo=max(np.max(y+D@ww) for (D,y),ww in zip(granges,scaled))
            sc=tr+10*max(0.,geo-.995)
            if bestline is None or sc<bestline[0]:bestline=[sc,step,tr,geo]
            if sc<scorebest:
                scorebest=sc;best=step*sol.x.copy()
        hist.append([k,float(sol.x[-2]),float(sol.x[-1]),float(suff),bestline,addcount])
        print('true simplex Jensen full row exchange',hist[-1],flush=True)
        if addcount==0:break
    w=best[:nt*NW].reshape(nt,NW);C=np.rint(best[nt*NW:nt*NW+3*NC].reshape(*TARGET,3)*2**32)/2**32
    drift=[]
    for i,t in enumerate(ts):
        ww=mix(tk,t,w);ds=templates(K[i])
        drift.append(np.rint(np.tensordot(ww,ds,axes=1)).astype(np.int64))
    drift=np.array(drift)
    if np.any(drift[0]):raise ArithmeticError('unexpected movement of certified initial world')
    hq=np.vstack((points((48,57),.371),extra));bb=Basis(hq,*SH,2)
    xt=np.unique(np.r_[tk,ts[::3],(np.arange(175)+.691)/175,1.]);allv=[];allm=[];allfoot=[]
    sn=int(c['squared_scale'][-1])*131**2;sd=2**32*128**2
    for a in (0,16,64,128,256):
        P=K+(a*drift+128)//256
        macro=endpoints(P,old['motion_weights'],f['registered_shift'][-1],sn,arb(nD)/dD,sd)
        vals=[];feet=[]
        for t in xt:
            z,G0=target(f,t,hq);W=sb(t,c)*bb.jets(mix(ts,t,P)/DEN)
            st=Stage(W,None,hq,z,G0,C*a/256,r,gseed)
            vals.append(st.price);i,j=np.unravel_index(np.argmax(abs(st.edge)),st.edge.shape)
            feet.append(hq[[st.e[:,0].argmin(),st.e[:,1].argmax(),np.argmax(abs(st.k))//2,i,st.ids[i,j]]])
        v=np.asarray(vals);prices=[v[:,0].min(),v[:,1].max(),v[:,2].max(),v[:,3].max()]
        print('actual curving whole-world convex mixture and one full tensor',a,nD,macro,prices,flush=True)
        allv.append(v);allm.append(macro);allfoot.append(feet)
    np.savez_compressed(o/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz',
        time=ts,world_increment=drift,tensor=C,shape_knots=tk,weights=w,shift_time=f['shift_time'],
        registered_shift=f['registered_shift'],steps=[0,16,64,128,256],checks=xt,prices=allv,feet=allfoot,D=[nD,dD],motion=allm)
    report(o,'finite_material_gram_sandwich_and_actual_complete_torus_control_mixtures.json',
           dict(times=nt,world_columns=nt*NW,common_controls=3*NC,initial_control_change=int(abs(drift[0]).max()),
            weight_sum_range=[float(w.sum(1).min()),float(w.sum(1).max())],
            previous_work=score0,selected_work_score=scorebest,history=hist,endpoint_witness=allm))
if __name__=='__main__':main()
