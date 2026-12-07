"""Physical second-jet objectives for one complete shoulder between a saddle disk and a south pole."""
import numpy as np
from scipy.spatial import ConvexHull,cKDTree,distance
R=.49
LIMIT=4.9
def flat_normals(X):
    c=np.cross(X[:,1],X[:,2]);a=np.linalg.norm(c,axis=1)
    N=c/np.maximum(a[:,None],1.e-14)
    return N,a
def apply_normal_load(X,N,a,LN,L):
    p=(LN-N*np.einsum('ij,ij->i',LN,N)[:,None])/np.maximum(a[:,None],1.e-14)
    L[:,1]+=np.cross(X[:,2],p);L[:,2]+=np.cross(p,X[:,1])
def setup_form(X,n):
    t=X[:,1:3]
    G=np.einsum('nia,nja->nij',t,t)
    h=np.einsum('nia,na->ni',X[:,3:],n)
    II=np.zeros_like(G);II[:,0,0]=h[:,0];II[:,0,1]=II[:,1,0]=h[:,1];II[:,1,1]=h[:,2]
    return G,II
def actual_eigenpairs(X,N,A,II):
    e=X[:,1];v=X[:,2];et=np.maximum(1e-12,np.linalg.norm(e,axis=1))
    f=np.einsum('ni,ni->n',e,v)/et;gj=np.maximum(1e-12,A/et)
    inv=np.zeros_like(II)
    inv[:,0,0]=1/et;inv[:,1,0]=-f/(et*gj);inv[:,1,1]=1/gj
    S=inv@II@np.swapaxes(inv,1,2);k,V=np.linalg.eigh(S)
    directions=np.swapaxes(inv,1,2)@V
    return k,directions
def form_load(X,N,V,du,dG,dH,L,LN):
    a,b=V.T
    W=a[:,None]*X[:,1]+b[:,None]*X[:,2]
    grad=(2*du*dG)[:,None]*W
    L[:,1]+=a[:,None]*grad;L[:,2]+=b[:,None]*grad
    y=du*dH
    co=np.column_stack((a*a,2*a*b,b*b))
    L[:,3:]+=co[:,:,None]*(y[:,None]*N)[:,None,:]
    LN+=y[:,None]*np.einsum('nj,nja->na',co,X[:,3:])
def diameter(X,scale,L):
    # Every hull point contributes its true farthest counterpart.
    # The maximum of these rows is the exact discrete diameter.
    hull=ConvexHull(X).vertices;pts=X[hull];far=[]
    for i in range(0,len(hull),96):
        rr=distance.cdist(pts[i:i+96],pts,'sqeuclidean')
        far.extend(np.argmax(rr,axis=1).tolist())
    a=hull;b=hull[np.array(far)];delta=X[a]-X[b];ds=np.linalg.norm(delta,axis=1)
    eps=L-(ds+scale)
    return a,b,ds,delta,eps
def objective(J,guide,hardX,hardN,weights=None,radial_quadrature=None):
    weight=dict(focal=4.,pencil=2.,rank=1.,ordinary=4.,opposite=3.,diameter=3.,length=0.)
    if weights:weight.update(weights)
    shape=J.shape
    Y=J.reshape(-1,6,3)
    b=np.broadcast_to(guide,shape[:-2]).reshape(-1)
    b=np.maximum(b,.2);sf=np.stack((b*0+1,b*0+1,1/b,b*0+1,1/b,1/(b*b)),1)
    X=Y*sf[:,:,None];n=len(X);N,area=flat_normals(X)
    G,II=setup_form(X,N)
    k,V=actual_eigenpairs(X,N,area,II)
    cost=0.;L=np.zeros_like(X);LN=np.zeros_like(N);summary={}
    def rows(unit,diff,key):
        nonlocal cost
        w=weight[key]/len(unit);cost+=.5*w*np.sum(unit**2)
        return w*unit*diff
    summary['kmin']=float(k.min());summary['kmax']=float(k.max())
    summary['max_abs_k']=float(np.max(np.abs(k)))
    summary['min_area_scaled']=float(area.min())
    ii,jj=np.unravel_index(np.argmax(np.abs(k)),k.shape)
    summary['worst_curvature_node']=list(map(int,np.unravel_index(ii,shape[:2])))
    summary['curvature_at_worst']=k[ii].tolist()
    for j in (0,1):
        kr=k[:,j];kbar=np.abs(kr)*R-1
        # asinh tempers singular initial jets, while the feasible set stays exact.
        v=np.maximum(0,kbar)
        du=rows(np.arcsinh(v),R*np.sign(kr)/np.sqrt(1+v*v),'focal')
        form_load(X,N,V[:,:,j],du,-kr,np.ones(n),L,LN)
    for sign in (-1,1):
        eig,Q=np.linalg.eigh(G+sign*R*II)
        val=eig[:,0];eff=np.minimum(0,val)
        du=rows(eff,np.ones(n),'pencil')
        form_load(X,N,Q[:,:,0],du,np.ones(n),np.full(n,sign*R),L,LN)
    vals,Q=np.linalg.eigh(G);mineig=vals[:,0];gap=np.minimum(0,mineig-.040)
    summary['min_scaled_G']=float(mineig.min())
    form_load(X,N,Q[:,:,0],rows(gap,np.ones(n),'rank'),np.ones(n),np.zeros(n),L,LN)
    pos=np.vstack((X[:,0],hardX));nor=np.vstack((N,hardN));I=np.arange(len(pos))
    LP=np.zeros_like(pos);LG=np.zeros_like(pos);tree=cKDTree(pos)
    def add(dst,idx,values):np.add.at(dst,idx,values)
    for sign in (-1,1):
        center=pos+sign*R*nor;ds,other=tree.query(center,k=1)
        delta=center-pos[other]
        val=(R*R-ds*ds)/(2*R);summary['ordinary_'+str(sign)]=float(np.max(val))
        peak=int(np.argmax(val));summary['ordinary_pair_'+str(sign)]=[peak,int(other[peak])]
        lam=rows(np.maximum(val,0),np.ones(len(val)),'ordinary')
        grad=(-lam/R)[:,None]*delta
        LP+=grad;add(LP,other,-grad);LG+=sign*R*grad
    po=pos+R*nor;mi=pos-R*nor
    def opposite(cent,other,sgn):
        ds,j=cKDTree(other).query(cent,k=1);D=cent-other[j]
        val=(4*R*R-ds*ds)/(4*R);grad=(-rows(np.maximum(val,0),np.ones(len(ds)),'opposite')/(2*R))[:,None]*D
        LP[:]+=grad;add(LP,j,-grad);LG[:]+=sgn*R*grad;add(LG,j,sgn*R*grad)
        peak=int(np.argmax(val));summary['opposite_pair_'+str(sgn)]=[peak,int(j[peak])]
        return float(np.max(val))
    summary['opposite_plus']=opposite(po,mi,1);summary['opposite_minus']=opposite(mi,po,-1)
    for key,P,extra,normal in [('point_D',pos,0,0),('inside_ball_D',mi,2*R,-R)]:
        i,j,ds,delta,eps=diameter(P,extra,LIMIT)
        summary[key]=float(max(ds)+extra)
        im=int(np.argmax(ds));summary[key+'_pair']=[int(i[im]),int(j[im])]
        # The maximum is over a fixed physical point set, even when its hull changes.
        # Average active supporting pairs at a tie to choose a subgradient.
        margin=float(max(ds)+extra-LIMIT)
        valid=ds>=np.max(ds)-2e-12
        i=i[valid];j=j[valid];ds=ds[valid];delta=delta[valid]
        amount=weight['diameter']*max(margin,0.)/len(i)
        cost+=.5*weight['diameter']*max(margin,0.)**2
        grad=(amount/np.maximum(ds,1e-14))[:,None]*delta
        add(LP,i,grad);add(LP,j,-grad)
        if normal:
            add(LG,i,normal*grad);add(LG,j,-normal*grad)
    if radial_quadrature is not None:
        v1=Y[:,1];v2=Y[:,2];bb=np.maximum(1e-16,np.einsum('ij,ij->i',v2,v2))
        f=np.einsum('ij,ij->i',v1,v2)/bb
        v=v1-f[:,None]*v2;vv=np.linalg.norm(v,axis=1)
        rq=np.asarray(radial_quadrature)[:,None]
        gv=vv.reshape(shape[:2]);length=np.sum(rq*gv,axis=0)
        first=np.linalg.norm(v1,axis=1).reshape(shape[:2])
        summary['orthogonal_meridian_integrals']=[float(length.min()),float(length.mean()),float(length.max())]
        summary['axis_material_lengths']=[float(np.sum(rq[:,0]*first[:,i])) for i in (0,shape[1]//4)]
        shapeE=np.mean(first**2,axis=1)
        shapeF=np.mean(np.einsum('ij,ij->i',v1,v2).reshape(shape[:2]),axis=1)
        shapeG=np.mean(bb.reshape(shape[:2]),axis=1)
        summary['angular_average_metric_normal_length']=float(np.sum(rq[:,0]*np.sqrt(np.maximum(0,shapeE-shapeF**2/shapeG))))
        residual=np.maximum(0,5.89-length)
        dl=-rows(residual,np.ones(len(length)),'length')
        dg=(rq*dl[None,:]).ravel()[:,None]*v/np.maximum(vv[:,None],1.e-12)
        L[:,1]+=dg
        L[:,2]-=(f*b)[:,None]*dg
    L[:,0]+=LP[:n];LN+=LG[:n]
    apply_normal_load(X,N,area,LN,L)
    summary['loss']=float(cost)
    return cost,(L*sf[:,:,None]).reshape(shape),summary

"""Three prescribed axial and diagonal meridians with two signed circular turns and a true straight segment."""
import numpy as np
Q=1.15
A=.25
H=-2.50
def heading(x):return np.array([np.cos(x),np.sin(x)])
def left(x):return np.array([-np.sin(x),np.cos(x)])
def turn(a,b,s):
    d=(b-a+np.pi)%(2*np.pi)-np.pi
    if d*s<0:d+=s*2*np.pi
    return d
def csc(t,L,point,alpha,s1,s2,R):
    goal=np.array([A,H]);point=np.asarray(point);end=-np.pi
    c1=point+s1*R*left(alpha);c2=goal+s2*R*left(end)
    delta=c2-c1;dn=np.linalg.norm(delta);off=(s2-s1)*R
    if dn<=abs(off):raise ArithmeticError('no internal tangent for the mixed-turn receiver')
    line=np.sqrt(dn*dn-off*off);beta=np.arctan2(delta[1],delta[0])-np.arctan2(off,line)
    d1=turn(alpha,beta,s1);d2=turn(beta,end,s2);l1=abs(d1)*R;l2=abs(d2)*R
    length=l1+line+l2
    # Prescribe speed L and a vanishing acceleration of the length clock at both ends.
    eps=.10;c=(length-eps*L)/(1-eps)
    if c<=0:raise ArithmeticError('nonmonotone arclength clock')
    def prim(t):
        x=np.clip(t/eps,0,1)
        return eps*(x-x**3+.5*x**4)
    x=c*t+(L-c)*(prim(t)+eps/2-prim(1-t))
    a=alpha+s1*np.clip(x,0,l1)/R
    n=np.stack((-np.sin(a),np.cos(a)),axis=1)
    first=c1-s1*R*n
    first+=np.clip(x-l1,0,line)[:,None]*heading(beta)
    a=beta+s2*np.clip(x-l1-line,0,l2)/R
    n=np.stack((-np.sin(a),np.cos(a)),axis=1)
    first+=s2*R*(left(beta)-n)
    return first,dict(radius=R,turns=[d1,d2],straight=float(line),length=float(length),
                      min_horizontal=float(first[:,0].min()))
def sample(t,theta,L):
    r0=Q-Q**3/3.;rd=Q+Q**3/3
    hh,ch=csc(t,L,[r0,Q**2],2*np.arctan(Q),-1,-1,.56)
    lo,cl=csc(t,L,[r0,-Q**2],-2*np.arctan(Q),1,-1,.511)
    di,cd=csc(t,L,[rd,0.],0.,-1,-1,.545)
    c2=np.cos(2*theta)[None,:];s2=np.sin(2*theta)[None,:]
    mid=(hh+lo)/2;dif=(hh-lo)/2
    rho=mid[:,0,None]+dif[:,0,None]*c2+(di[:,0,None]-mid[:,0,None])*s2**2
    z=mid[:,1,None]+dif[:,1,None]*c2+(di[:,1,None]-mid[:,1,None])*s2**2
    tan=.5*(di[:,0,None]-mid[:,0,None])*np.sin(4*theta)[None,:]
    X=np.stack((rho*np.cos(theta)-tan*np.sin(theta),rho*np.sin(theta)+tan*np.cos(theta),z),axis=-1)
    return X,dict(high=ch,low=cl,diagonal=cd)

"""Finite triangle intersection audit for a latitude mesh with both polar disks."""
import numpy as np
from scipy.spatial import cKDTree
def mesh_from_rings(rings):
    X=[];unit=[];faces=[]
    for points in rings:
        n=len(points)
        if n==1 or np.max(np.linalg.norm(points-points[0],axis=1))<1e-12:
            ids=np.full(n,len(X));X.append(points[0])
        else:
            ids=np.arange(len(X),len(X)+n);X.extend(points)
        if unit:
            old=unit[-1]
            for i in range(n):
                k=(i+1)%n
                if old[i]!=old[k]:faces.append([old[i],ids[i],old[k]])
                if ids[i]!=ids[k]:faces.append([old[k],ids[i],ids[k]])
        unit.append(ids)
    return np.asarray(X),np.asarray(faces,dtype=np.int64)
def tri_audit(rings):
    X,I=mesh_from_rings(rings);T=X[I];C=T.mean(1);rad=np.linalg.norm(T-C[:,None,:],axis=2).max(1)
    tr=cKDTree(C);n=len(I);count=0;examples=[];pairs=0
    for k in range(0,n,100):
        js=tr.query_ball_point(C[k:k+100],rad[k:k+100]+rad.max()+1e-10)
        a=np.repeat(np.arange(k,k+len(js)),[len(v) for v in js]);b=np.concatenate(js)
        keep=b>a;a,b=a[keep],b[keep]
        keep=(np.linalg.norm(C[a]-C[b],axis=1)<=rad[a]+rad[b]+1e-10)
        keep&=~np.any(I[a,:,None]==I[b,None,:],axis=(1,2));a,b=a[keep],b[keep]
        pairs+=len(a)
        if not len(a):continue
        P=T[a];Q=T[b];e=np.roll(P,-1,axis=1)-P;f=np.roll(Q,-1,axis=1)-Q
        n1=np.cross(e[:,0],e[:,1]);n2=np.cross(f[:,0],f[:,1])
        axes=np.concatenate([n1[:,None],n2[:,None],
            np.cross(e[:,:,None,:],f[:,None,:,:]).reshape(len(P),9,3),
            np.cross(n1[:,None,:],e),np.cross(n2[:,None,:],f)],axis=1)
        al=np.linalg.norm(axes,axis=2);ax=axes/np.maximum(al,1.e-30)[:,:,None]
        rel=Q[:,0]-P[:,0];a1=np.einsum('nfc,nvc->nfv',ax,P-P[:,0,None])
        a2=np.einsum('nfc,nvc->nfv',ax,Q-Q[:,0,None]+rel[:,None])
        gap=np.maximum(a2.min(2)-a1.max(2),a1.min(2)-a2.max(2))
        hit=~np.any((al>1.e-15)&(gap>2.e-10),axis=1);count+=int(hit.sum())
        if len(examples)<20:examples.extend(np.c_[a[hit],b[hit]][:20-len(examples)].tolist())
    return dict(vertices=len(X),triangles=n,broad_pairs=pairs,nonadjacent_intersections=count,
                examples=examples)

"""Fit a closed three-dimensional shoulder at fixed hard jets, using the full physical reach objectives."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.integrate import simpson
O=Path('out')
def write(name,data):(O/name).write_text(json.dumps(data,indent=1))
def schedule(n,m,nt,sp,L):
    t=np.linspace(0,1,n);theta=2*np.pi*np.arange(nt)/nt
    return t,theta,TensorBasis(t,theta,L,spans=sp,modes=m)
def hard(radii,theta):
    X,N=base.enneper(radii[:,None],theta[None,:])
    X=np.asarray(X);N=np.asarray(N)
    # The primitive may put the six jets first or adjacent to its spatial axis.
    if X.shape==(6,len(radii),len(theta),3):X=X[0]
    elif X.shape==(len(radii),len(theta),6,3):X=X[:,:,0]
    elif X.shape!=(len(radii),len(theta),3):raise ArithmeticError(('hard shape',X.shape))
    if N.shape!=(len(radii),len(theta),3):raise ArithmeticError(('normal shape',N.shape))
    return X,N
def parts(theta,nr,ng):
    core,N=hard(np.linspace(0,1.15,nr),theta)
    f=np.linspace(.25,0,ng)[:,None]
    X=np.stack((f*np.cos(theta),f*np.sin(theta),f*0+theta[None,:]*0-2.5),axis=-1)
    n=np.zeros_like(X);n[:,:,2]=-1
    X0=np.vstack((core[0,:1],core[1:-1].reshape(-1,3),X[1:-1].reshape(-1,3),X[-1,:1]))
    N0=np.vstack((N[0,:1],N[1:-1].reshape(-1,3),n[1:-1].reshape(-1,3),n[-1,:1]))
    return X0,N0,core,X
def fit_initial(B,baseline,Y):
    target=Y-baseline[:,:,0];rs=target.shape
    def value(x):return B.eval(x.reshape(B.shape))[:,:,0].ravel()
    def tr(l):
        J=np.zeros_like(baseline);J[:,:,0]=l.reshape(rs)
        return B.transpose(J).ravel()
    M=LinearOperator((target.size,B.size),matvec=value,rmatvec=tr)
    A=lsmr(M,target.ravel(),damp=.001,atol=1e-9,btol=1e-9,maxiter=650)
    return A[0].reshape(B.shape)
def prep(B,L):
    i,k,_=B.shape
    P=np.pad(np.eye(i),((2,2),(0,0)))
    D=np.diff(P,2,axis=0);ev,E=np.linalg.eigh(D.T@D)
    freq=np.ceil(np.arange(k)/2);scale=1/np.sqrt(1+.15*((i+1)/L)**4*ev[:,None]+.006*freq[None,:]**4)
    def forward(x):return np.einsum('ij,jkc->ikc',E,scale[:,:,None]*x.reshape(B.shape))
    def adjoint(x):return (np.einsum('ij,ikc->jkc',E,x)*scale[:,:,None]).ravel()
    return forward,adjoint
def scene(t,theta,L,B):
    W=base.seed(t,theta,L,1.15,.25,-2.5)
    if W.shape!=(len(t),len(theta),6,3):raise ValueError(('template shape',W.shape))
    h,n,core,disk=parts(theta,max(11,round(len(t)/2)),8)
    guide=(1.15*(1+1.15**2)*(1-t)+.25*t)[:,None]
    # The same quadrature weights define the objective and its transpose.
    integral=simpson(np.eye(len(t)),x=t*L,axis=0)
    return W,h,n,core,disk,guide,integral
def check(B,t,theta,L,c,weights,test=False):
    W,h,n,core,disk,guide,integ=scene(t,theta,L,B)
    J=W+B.eval(c);val,Jbar,stats=objective(J,guide,h,n,weights,integ)
    F=J[:,:,0];stats['boundary_six_displacement']=float(np.max(np.abs(J[[0,-1]]-W[[0,-1]])))
    stats['meridian_high_half_turn']=float(np.unwrap(np.arctan2(J[:,0,1,2],J[:,0,1,0]))[-1]-np.unwrap(np.arctan2(J[:,0,1,2],J[:,0,1,0]))[0])
    stats['axis_halfspace_min']=float(min(F[:,0,0].min(),F[:,len(theta)//4,1].min()))
    if test:stats['triangles']=tri_audit([*core[:-1],*F,*disk[1:]])
    return val,stats,J
def main():
    global base,TensorBasis
    import template as base
    from tensor import TensorBasis
    O.mkdir(exist_ok=True);rng=np.random.default_rng(310712)
    L=6.2;t,theta,B=schedule(43,6,56,18,L);W,h,n,core,disk,guide,integ=scene(t,theta,L,B)
    # The two stored mothers are the already evaluated inputs. Verify the shared L=6.2 field
    # on its own saved angular and radial coordinates before fitting any controls.
    Z=None
    for path in sorted(Path('retained').rglob('*.npz')):
        with np.load(path) as z:
            if 'L' in z.files and 'shoulder_six' in z.files and abs(float(z['L'])-L)<1e-9:
                Z={k:z[k] for k in ('L','u','theta','shoulder_six')};break
    if Z is None:raise ArithmeticError('missing original L=6.2 reference field')
    if abs(float(Z['L'])-L)>1e-9:raise ArithmeticError(('unexpected retained field',path))
    original=base.seed(Z['u'],Z['theta'],L,1.15,.25,-2.5)
    baseerr=float(np.max(np.abs(original-Z['shoulder_six'])))
    if baseerr>1e-10:raise ArithmeticError(('actual seed mismatch',baseerr))
    print('ACTUAL_RETAINED_SHOULDER_CONTROL',baseerr,flush=True)
    ref,arcs=sample(t,theta,L);start=fit_initial(B,W,ref)
    cands=[('three-true-meridians',start),('common-Hermite',np.zeros(B.shape))]
    weights=dict(focal=2.,pencil=3.,rank=2.,ordinary=25.,opposite=12.,diameter=8.,length=.02)
    vals=[];topology=[]
    for key,c in cands:
        cost,stats,J=check(B,t,theta,L,c,weights,True)
        print('FIRST_ACTUAL_FIELD',key,json.dumps(stats),flush=True)
        np.savez_compressed(O/(key+'-initial.npz'),coeff=c,six=J,t=t,theta=theta)
        write(key+'-initial-summary.json',stats);vals.append(cost)
        topology.append((stats['axis_halfspace_min']<=0,abs(stats['meridian_high_half_turn']+np.pi+2*np.arctan(1.15))>.05,stats['triangles']['nonadjacent_intersections'],cost))
    write('signed-meridian-geometry.json',arcs)
    # Both the unstable raw stem and the signed-turn initializer are charged.
    # Start the first solve at the better physical objective.
    key,c=cands[min(range(len(cands)),key=lambda i:topology[i])];c=c.copy();forward,adjoint=prep(B,L)
    hist=[]
    for stage,work in enumerate([
       weights,
       dict(focal=3.,pencil=3.,rank=3.,ordinary=120.,opposite=75.,diameter=35.,length=.13),
       dict(focal=9.,pencil=8.,rank=5.,ordinary=240.,opposite=150.,diameter=60.,length=.35)]):
        p=c.copy()
        def fun(x):
            real=W+B.eval(p+forward(x))
            loss,loads,st=objective(real,guide,h,n,work,integ)
            return loss,adjoint(B.transpose(loads))
        if stage==0:
            zero=rng.normal(size=B.size)*7.e-5;fv,j=fun(zero)
            test=[]
            for i in range(2):
                d=rng.normal(size=B.size);d/=np.linalg.norm(d)
                ctr=(fun(zero+2e-6*d)[0]-fun(zero-2e-6*d)[0])/4e-6;ad=float(j@d)
                test.append([ctr,ad,abs(ctr-ad)/max(1.,abs(ctr),abs(ad))])
            print('ALL_WORLD_OBJECTIVE_DIRECTIONAL_CHECK',json.dumps(test),flush=True);write('actual-objective-directional-check.json',test)
        ans=minimize(fun,np.zeros(B.size),jac=True,method='L-BFGS-B',options=dict(maxiter=130,maxls=30,ftol=1e-13,gtol=1e-7,maxcor=28))
        c=p+forward(ans.x)
        loss,stats,J=check(B,t,theta,L,c,work,True);stats.update(stage=stage,iterations=int(ans.nit),evaluations=int(ans.nfev),message=str(ans.message))
        hist.append(stats);np.savez_compressed(O/f'physical-stage-{stage}.npz',coeff=c,t=t,theta=theta,six=J)
        print('TRUE_NONLINEAR_CROWN_STAGE',stage,json.dumps(stats),flush=True);write('true-stages.json',hist)
        # Independent physical tensor mesh with all hard labels reproduced directly.
        it,ia,ib=schedule(87,6,112,18,L);_,held,Ji=check(ib,it,ia,L,c,work,True)
        print('INDEPENDENT_COMPLETE_GEOMETRY',stage,json.dumps(held),flush=True)
        write(f'independent-physical-{stage}.json',held)
        np.savez_compressed(O/f'independent-physical-{stage}.npz',coeff=c,u=it,theta=ia,L=L,shoulder_six=Ji)
if __name__=='__main__':main()
