"""Couple a full Cartesian displacement and one new common tensor in the certified material chart of the equal area torus."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import csr_matrix,vstack,hstack
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import geometry as E
from forward_material import inverse,interpolate
from affine_prior import baseworld
from joint_all import signed_witness

n,m,nt=10,12,9
N=n*m;P=nt*N*3;size=P+N*3
radius=.266478
def tr(x):return x.swapaxes(-1,-2)
def lengths(v):return np.linalg.norm(v,axis=-1)
def hat(t):
    p=t*(nt-1);i=min(int(p),nt-2);a=np.zeros(nt);a[i]=i+1-p;a[i+1]=p-i;return a
def packed(x):
    return x[:,[0,1,1,2]].reshape(-1,2,2)
def normed(x):return x/lengths(x)[:,None]

class Grid:
    def __init__(self,k,l,shift):
        self.z=E.grid(k,l,shift).y;self.b=E.Basis(self.z,n,m);self.zshape=(k,l)
def physrow(b,i,loads):
    ans=np.zeros((N,3))
    for k,v in loads:
        row=b.b[k].getrow(i);ans[row.indices]+=row.data[:,None]*v
    return ans.ravel()

class Family:
    def __init__(self,path):
        self.w=E.World(path);self.C=np.load(path/'actual-diameter-torus-shape-registration-and-target.npz')['controls']
        self.K=np.fromfile(path/'complete-forward-area-shear-material-charts.bin','<f8').reshape(69,81,73,3)
        self.g=np.fromfile(path/'static-positive-tensor-in-the-forward-area-shear-chart.bin','<f8').reshape(81,73,3)
        self.scales={};self.basis=E.grid(141,151,.155);self.area=self.raw_area(0.)
    def raw_area(self,t):
        h=E.hats(t)@self.C;g=self.basis
        T=self.w.at_grid(t,g)[:,1:3]+g.small.jets(h[:240].reshape(8,10,3))[:,1:3]
        return lengths(np.cross(T[:,0],T[:,1])).mean()
    def six(self,t,z):
        if t not in self.scales:self.scales[t]=np.sqrt(self.area/self.raw_area(t))
        K=interpolate(self.K,t);x,dK=inverse(K,z)
        basis=E.Basis(x,81,73,2);small=E.Basis(x,8,10,2)
        W=self.scales[t]*(basis.jets(self.w.controls(t)[0])+small.jets((E.hats(t)@self.C)[:240].reshape(8,10,3)))
        U=basis.jets(K)[:,:,:2];M=np.linalg.inv(dK)
        T=tr(M)@W[:,1:3]
        H=W[:,[3,4,4,5]].reshape(-1,2,2,3)-np.einsum('pjd,pabj->pabd',T,U[:,[3,4,4,5]].reshape(-1,2,2,2))
        H=np.einsum('pai,pabd,pbj->pijd',M,H,M,optimize=True)
        return np.stack([W[:,0],T[:,0],T[:,1],H[:,0,0],H[:,0,1],H[:,1,1]],axis=1)

class Station:
    def __init__(self,w,t,grid):
        self.t=t;self.grid=grid;self.b=grid.b;self.time=hat(t);self.base=w.six(t,grid.z)
        self.L=np.linalg.cholesky(packed(E.Basis(grid.z,81,73,0).jets(w.g)[:,0]))
        self.base_area=lengths(np.cross(self.base[:,1],self.base[:,2])).mean()

    def state(self,C,h,rows=False):
        c=np.einsum('k,knd->nd',self.time,C)
        W=self.base+self.b.jets(c);x,T=W[:,0],W[:,1:3]
        normal=normed(np.cross(T[:,0],T[:,1]))
        G=T@tr(T);inv=np.linalg.inv(G)
        density=lengths(np.cross(T[:,0],T[:,1]));scale=np.sqrt(self.base_area/density.mean())
        H=W[:,[3,4,4,5]].reshape(-1,2,2,3);B=np.einsum('pijd,pd->pij',H,normal)
        sq=np.linalg.inv(np.linalg.cholesky(G))
        curvature,V=np.linalg.eigh(sq@B@tr(sq));i=np.arange(len(W));k=np.argmax(abs(curvature),axis=1)
        focal=radius*abs(curvature[i,k])/scale
        tree=cKDTree(x*scale);aa=[];bb=[]
        for sig in (-1,1):
            _,b=tree.query(x*scale+sig*radius*normal,k=7)
            a=i.repeat(7);b=b.ravel();good=a!=b;aa.append(a[good]);bb.append(b[good])
        a=np.concatenate(aa);b=np.concatenate(bb);ch=x[b]-x[a];ls=(ch*ch).sum(1);nd=(normal[a]*ch).sum(1)
        ball=2*radius*abs(nd)/(scale*ls)
        M=self.L@(np.eye(2)+packed(self.b.b[0]@h))@tr(self.L)
        q=np.linalg.inv(np.linalg.cholesky(M));lam,U=np.linalg.eigh(scale*scale*q@G@tr(q));errs=abs(lam-1)
        y=dict(metric=float(errs.max()),low=float(lam.min()),high=float(lam.max()),rms=float(np.sqrt(np.mean((lam-1)**2))),
            focal=float(focal.max()),ball=float(ball.max()),scale=float(scale),X=x*scale,G=scale*scale*G)
        if not rows:return y
        mean=np.einsum('p,pij,pjd->pid',density/density.sum(),inv,T,optimize=True)
        logarea=(self.b.b[1].T@mean[:,0]+self.b.b[2].T@mean[:,1]).ravel()
        dr=[];dh=[];pr=[];kind=[]
        def row(v,hv,price,label):
            dr.append(v);dh.append(hv);pr.append(float(price));kind.append(label)
        # Include both signs for the full physical tensor as well as a few large errors of either sign.
        for j in (0,1):
            for z in np.argsort(errs[:,j])[-45:]:
                d=q[z].T@U[z,:,j];tau=d@T[z];mu=lam[z,j];sg=np.sign(mu-1)
                v=2*scale*scale*physrow(self.b,z,[(1,d[0]*tau),(2,d[1]*tau)])-mu*logarea
                voice=self.L[z].T@d;field=np.array([voice[0]**2,2*voice[0]*voice[1],voice[1]**2])
                hv=-mu*physrow(self.b,z,[(0,field)])
                row(sg*v,sg*hv,abs(mu-1),'g')
        zero=np.zeros(3*N)
        for z in np.argsort(focal)[-38:]:
            j=k[z];d=sq[z].T@V[z,:,j];tau=d@T[z];cur=curvature[z,j]
            hdd=np.einsum('i,j,ijd->d',d,d,H[z]);cf=inv[z]@T[z]@hdd
            loads=[(1,-cf[0]*normal[z]-2*cur*d[0]*tau),(2,-cf[1]*normal[z]-2*cur*d[1]*tau),
                   (3,d[0]**2*normal[z]),(4,2*d[0]*d[1]*normal[z]),(5,d[1]**2*normal[z])]
            v=radius*np.sign(cur)/scale*physrow(self.b,z,loads)+.5*focal[z]*logarea
            row(v,zero,focal[z],'f')
        for u in np.argsort(ball)[-52:]:
            z,w=a[u],b[u];coef=inv[z]@T[z]@ch[u]/nd[u]
            pos=normal[z]/nd[u]-2*ch[u]/ls[u]
            v=physrow(self.b,z,[(0,-pos),(1,-coef[0]*normal[z]),(2,-coef[1]*normal[z])])+physrow(self.b,w,[(0,pos)])
            row(ball[u]*(v+.5*logarea),zero,ball[u],'b')
        keep=csr_matrix(np.stack(dr));dirs=hstack([keep*a for a in self.time]+[csr_matrix(np.stack(dh))],format='csr')
        return y,dirs,np.array(pr),np.array(kind)


def summary(sts,C,h):
    values=[x.state(C,h) for x in sts]
    return dict(metric=max(z['metric'] for z in values),rms=float(np.sqrt(np.mean([z['rms']**2 for z in values]))),
        lo=min(z['low'] for z in values),hi=max(z['high'] for z in values),focal=max(z['focal'] for z in values),
        ball=max(z['ball'] for z in values),macro=[signed_witness(values[0]['X'],values[-1]['X'],sig)['lower']/2.66478 for sig in (1,-1)],
        scale_lo=min(z['scale'] for z in values),scale_hi=max(z['scale'] for z in values))

def direction(sts,C,h,trust):
    mats=[];rhs=[]
    for st in sts:
        y,A,v,k=st.state(C,h,True)
        if st.t==0:
            only=k=='g';A=A[only];v=v[only];k=k[only]
        cap=min(.99975,max(.9989,max(y['focal'],y['ball'])+.00001))
        g=k=='g';last=csr_matrix((-g.astype(float))[:,None])
        mats.append(hstack((A,last),format='csr'))
        rhs.extend(np.where(g,-v,cap-v))
    A=vstack(mats,format='csr');eye=__import__('scipy').sparse.eye(size,format='csr')
    zz=csr_matrix((size,1));Aw=hstack([A,csr_matrix((A.shape[0],size))],format='csr')
    AA=vstack((Aw,hstack([eye,zz,-eye]),hstack([-eye,zz,-eye])),format='csr')
    # World displacements stay fixed at the initial time, so the proved initial diameter applies.
    bounds=[(0,0)]*(N*3)+[(-trust,trust)]*((nt-1)*N*3)+[(-5*trust,5*trust)]*(N*3)+[(0,2)]+[(0,None)]*size
    r=linprog(np.r_[np.zeros(size),1.,np.full(size,.000025)],A_ub=AA,b_ub=np.r_[rhs,np.zeros(2*size)],bounds=bounds,method='highs')
    if not r.success:return None,str(r.message)
    return (r.x[:P].reshape(nt,N,3),r.x[P:size].reshape(N,3)),[float(r.x[size]),A.shape[0],int(r.nit)]

def verify(st,C,h):
    rng=np.random.default_rng(463)
    c=rng.normal(size=C.shape);c[0]=0;v=rng.normal(size=h.shape)
    d=np.r_[c.ravel(),v.ravel()];d/=np.linalg.norm(d);c=d[:P].reshape(C.shape);v=d[P:].reshape(h.shape)
    y,A,pr,kind=st.state(C,h,True);data=[]
    for eps in (3e-6,6e-7):
        cmp=[st.state(C+eps*sg*c,h+eps*sg*v) for sg in (-1,1)]
        checks=[]
        for label,k in (('g','metric'),('f','focal'),('b','ball')):
            idx=np.flatnonzero(kind==label);j=idx[np.argmax(pr[idx])];step=(cmp[1][k]-cmp[0][k])/(2*eps);true=float((A[j]@d)[0])
            checks.append(abs(step-true))
        data.append(checks)
    if max(np.min(data,axis=0))>8e-5:raise ValueError('full geometry and tensor pullback derivative '+str(data))
    return data

def main():
    src=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    w=Family(src);C=np.zeros((nt,N,3));h=np.zeros((N,3))
    U=Grid(29,37,.243);V=Grid(43,49,.269)
    ts=np.linspace(0,1,9);hs=np.linspace(0,1,17)
    work=[Station(w,t,U) for t in ts];held=[Station(w,t,V) for t in hs]
    initial=summary(held,C,h);state=initial;tests=verify(held[9],C,h);states=[];attempts=[]
    trust=.003
    for j in range(6):
        move,meta=direction(work+held,C,h,trust);trials=[];accepted=False
        if move is not None:
            d,e=move
            for alpha in (1.,.5,.25,.125,.0625,.03125):
                c=C+alpha*d;k=h+alpha*e
                if np.linalg.eigvalsh(np.eye(2)+packed(k))[:,0].min()<.58:continue
                st=summary(held,c,k)
                okay=(st['metric']<state['metric']-1e-5 and st['rms']<state['rms']-1e-6 and
                      st['focal']<min(1.,max(.9998,initial['focal']+.00001)) and st['ball']<min(1.,max(.9999,initial['ball']+.00001)) and min(st['macro'])>.302 and
                      max(lengths(c[-1]))<.024)
                trials.append([alpha,st,bool(okay)])
                if okay:
                    C,h,state=c,k,st;states.append([j,alpha,st]);accepted=True
                    print('accepted full-world motion in the audited material torus',j,alpha,st,flush=True);break
        attempts.append([meta,trials])
        if not accepted:trust*=.59
        np.savez_compressed(o/'full-forward-chart-world-and-common-physical-field.npz',world=C,tensor=h,shape=[nt,n,m])
    fine=Grid(83,89,.312);independent=[]
    for t in np.linspace(0,1,65):
        st=Station(w,t,fine).state(C,h);independent.append([t,st['metric'],st['rms'],st['low'],st['high'],st['focal'],st['ball'],st['scale']])
        if t==0:first=st['X']
        if t==1:macro=[signed_witness(first,st['X'],sg)['lower']/2.66478 for sg in (1,-1)]
    a=np.array(independent)
    result=dict(initial=initial,accepted=states,attempts=attempts,derivative=tests,independent=independent,
            independent_peak=float(a[:,1].max()),independent_rms=float(np.sqrt(np.mean(a[:,2]**2))),
            independent_eigen=[float(a[:,3].min()),float(a[:,4].max())],independent_geometry=a[:,5:7].max(0).tolist(),
            independent_signed=macro,endpoint_control_sup=float(max(lengths(C[-1]))))
    print('retained physical and metric evaluation',result['independent_peak'],result['independent_geometry'],result['independent_signed'],len(states),flush=True)
    (o/'complete-forward-field-and-free-tensor-steps.json').write_text(json.dumps(result,indent=1,default=lambda value:value.item()))
    print('independent full physical field in the original strictly oriented chart',
          {k:v for k,v in result.items() if k not in ('independent','attempts','accepted')},'steps',len(states),flush=True)
if __name__=='__main__':main()
