"""Physical disk metric lower bounds from both harmonic trial energies on exact stored polyhedral coordinates."""
import sys,json,time
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.linalg import eigh
from flint import arb,ctx
def table(Y,T):
    A=Y[T[:,1]]-Y[T[:,0]];B=Y[T[:,2]]-Y[T[:,0]];C=np.cross(A,B);n=np.linalg.norm(C,axis=1)
    N=C/n[:,None];g1=np.cross(B,N)/n[:,None];g2=np.cross(N,A)/n[:,None]
    return n/2,np.stack((-g1-g2,g1,g2),axis=1),N
def stiffness(Y,T):
    ar,g,N=table(Y,T);local=np.einsum('fai,fbi,f->fab',g,g,ar);rows=np.broadcast_to(T[:,:,None],local.shape);cols=np.broadcast_to(T[:,None,:],local.shape)
    K=sparse.coo_matrix((local.ravel(),(rows.ravel(),cols.ravel())),shape=(len(Y),len(Y))).tocsc()
    return (K+K.T)/2
def solve_disk(Y,T,H):
    K=stiffness(Y,T);k=len(H);n=len(Y);u=np.empty((n,H.shape[1]));u[:k]=H
    u[k:]=splu(K[k:,k:].tocsc()).solve(-K[k:,:k]@H)
    # h linear in the same marked boundary fraction at the two states; orientation affects only the choice of stream sign.
    b=(np.roll(H,1,axis=0)-np.roll(H,-1,axis=0))/2
    rhs=np.zeros_like(u);rhs[:k]=b;w=np.zeros_like(u);w[1:]=splu(K[1:,1:].tocsc()).solve(rhs[1:])
    U=u.T@(K@u);L=2*b.T@w[:k]-w.T@(K@w)
    return (U+U.T)/2,(L+L.T)/2,u,w
def load_vertices(Y,T,v):
    a,g,N=table(Y,T);du=np.einsum('fai,fa->fi',g,v[T]);d2=np.sum(du*du,axis=1)
    vec=a[:,None,None]*(d2[:,None,None]*g-2*np.einsum('fai,fi->fa',g,du)[:,:,None]*du[:,None,:])
    c=np.zeros_like(Y);np.add.at(c,T.ravel(),vec.reshape(-1,3));return c
def area_vertices(Y,T):
    a,g,N=table(Y,T);q=np.zeros_like(Y);np.add.at(q,T.ravel(),(a[:,None,None]*g).reshape(-1,3));return q
def exact(v):
    n,d=float(v).as_integer_ratio();return arb(n)/d
def dot(a,b):return sum((x*y for x,y in zip(a,b)),arb(0))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def prod(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def directed_parts(Y,T,fields):
    V=[tuple(map(exact,p)) for p in Y];vf=[[exact(x) for x in c] for c in fields];ener=[arb(0) for _ in vf];area=arb(0)
    for i,j,k in T:
        a=minus(V[j],V[i]);b=minus(V[k],V[i]);N=prod(a,b);dd=dot(N,N).sqrt();assert dd>0
        area+=dd/2
        for h,f in enumerate(vf):
            x=f[j]-f[i];y=f[k]-f[i];w=tuple(x*v-y*u for u,v in zip(a,b))
            ener[h]+=dot(w,w)/(2*dd)
    return area,ener
def bound(Y,T,vals,marks):
    H=marks;F=[solve_disk(y,t,H) for y,t in zip(Y,T)];n=len(H)
    v=[];data=[];U=[];W=[]
    for cur,ref in [(0,1),(1,0)]:
        ev,vec=eigh(F[cur][1],F[ref][0]);q=vec[:,-1];h=H@q;u=F[ref][2]@q;u[:n]=h;w=F[cur][3]@q
        v.append(h);U.append(u);W.append(w);data.append(dict(cur=cur,ref=ref,float_ratio=float(ev[-1]),frozen_weight=q))
    arr=[None,None];en=[None,None]
    for i in [0,1]:
        # Direction i uses this state as the dual and direction 1-i as primal.
        arr[i],en[i]=directed_parts(Y[i],T[i],[W[i],U[1-i]])
    qs=[];ratios=[];gradient=[]
    for i in [0,1]:
        j=1-i;h=[exact(x) for x in v[i]];w=[exact(x) for x in W[i][:n]]
        # 2∮ h dψ. The sign convention matches the assembled boundary vector exactly.
        B=sum(((h[k]+h[(k+1)%n])*(w[(k+1)%n]-w[k]) for k in range(n)),arb(0))
        l=B-en[i][0];u=en[j][1];r=l/u;assert l>0
        eps=(r-1)/(r+1)
        f=[None,None];f[i]=-load_vertices(Y[i],T[i],W[i])/float(l.mid());f[j]=-load_vertices(Y[j],T[j],U[i])/float(u.mid())
        gradient.append(f)
        qs.append(dict(dual_disk=i,primal_disk=j,interval=str(r),lower=float(np.nextafter(float(r.lower()),-np.inf)),upper=float(np.nextafter(float(r.upper()),np.inf)),lower_energy=str(l),
                       upper_energy=str(u),relative_common_epsilon_lower=float(np.nextafter(float(eps.lower()),-np.inf))))
        ratios.append(float(r.mid()))
    ar=max(float((arr[0]/arr[1]).mid()),float((arr[1]/arr[0]).mid()));aeps=abs((arr[0]-arr[1])/(arr[0]+arr[1]))
    return dict(directed_areas=[str(x) for x in arr],area_error_interval=str(aeps),area_error_lower=float(np.nextafter(float(aeps.lower()),-np.inf)),energy=qs,
                material_circle_nodes=n,trace_count=H.shape[1]),gradient,[(F[i][0],F[i][1],F[i][2],F[i][3]) for i in [0,1]],data
def main(source,out):
    ctx.prec=144;ts=time.perf_counter()
    z=[np.load(source/f'whole-cap-free-domain-material-and-world-{j}.npz') for j in range(2)];l=z[0]['l'];phi=l*(2*np.pi/33.088)
    assert np.array_equal(l,z[1]['l'])
    modes=np.stack([f(i*phi) for i in range(1,9) for f in (np.cos,np.sin)],axis=1)
    Y=[q['world'] for q in z];T=[q['tri'] for q in z]
    r,grad,F,vec=bound(Y,T,None,modes)
    for i in [0,1]:
        U,L,u,w=F[i];np.savez_compressed(out/f'physical-disk-stress-and-energy-{i}.npz',U=U,L=L,potential=u,stream=w,
              X=Y[i],T=T[i],outer_values=modes,material_l=l,area_gradient=area_vertices(Y[i],T[i]),log_ratio_gradient_0=grad[0][i],
              log_ratio_gradient_1=grad[1][i],frozen_weights=np.array([q['frozen_weight'] for q in vec]))
    fd=[]
    for i in [0,1]:
        rng=np.random.default_rng(192+i);d=rng.normal(size=Y[i].shape);d[:len(l)]=0;d/=np.linalg.norm(d,axis=1).max()
        for h in [2e-5,2e-6]:
            val=[]
            for sig in [-1.,1.]:
                Y1=Y[i]+h*sig*d;I=solve_disk(Y1,T[i],modes)
                a,b=(I,F[1]) if i==0 else (F[0],I)
                val.append([np.log(eigh(a[1],b[0],eigvals_only=True)[-1]),np.log(eigh(b[1],a[0],eigvals_only=True)[-1])])
            num=(np.asarray(val[1])-val[0])/(2*h);exactd=np.array([np.sum(d*gg[i]) for gg in grad])
            fd.append(dict(disk=i,step=h,numeric=num.tolist(),gradient=exactd.tolist(),err=float(np.max(abs(num-exactd)))))
    r.update(seconds=time.perf_counter()-ts,derivative_checks=fd,scope='directed piecewise-flat physical triangles and traces linear in their fixed edge fractions')
    (out/'summary.json').write_text(json.dumps(r,indent=2)+'\n');print('CLOSED_CAP_TRUE_DN',json.dumps(r),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
