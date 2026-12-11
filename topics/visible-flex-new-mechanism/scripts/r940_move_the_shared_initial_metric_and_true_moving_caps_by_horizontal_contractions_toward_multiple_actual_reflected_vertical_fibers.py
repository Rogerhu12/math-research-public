"""Jointly move both true cap metrics toward actual initial vertical fibers, preserving its diameter bound."""
import json
from copy import copy
from pathlib import Path
import numpy as np
from r940_change_the_initial_induced_metric_and_all_fifth_sphere_caps_with_positive_vertical_profiles_and_an_integrated_global_diameter_constraint import (restore,make_fields,DiskWorld,DiskAudit,PhysicalHeight,HeightProfile,regular_polar_path_quadrature,bank,at,TIMES,TAU,Points,tensor,WaistContacts,boundary_path_envelope,reach_route_cloud)
from r940_release_all_signed_time_knots_of_the_physical_closed_waist_inside_the_true_macro_and_curvature_windows_of_the_attained_cap import price_jets,contact_jac
class AnchorField:
    """Horizontal convex combinations of vertical fibers through real initial material points."""
    def __init__(self,initial,collar,anchors):
        self.collar=float(collar);self.material=np.asarray(anchors,float)
        self.points=initial(self.material)[:,0,:]
        if np.min(self.points[:,2]-self.collar)<=0:raise ValueError('a selected physical fiber does not reach the active height')
        self.count=len(self.points);self.n=3*self.count;self.R=1.+np.max(np.linalg.norm(self.points[:,:2],axis=1))
    def basis(self,z):
        d=self.points[None,:,2]-self.collar
        u=(np.abs(z[:,None])-self.collar)/d
        ok=(u>0.)&(u<1.);x=np.clip(u,0.,1.);p=x*(1.-x);v=1.-2*x
        B=64*p**3
        B1=192*p*p*v*np.sign(z[:,None])/d
        B2=384*p*(v*v-p)/(d*d)
        return B*ok,B1*ok,B2*ok
    def columns(self,jets):
        X=jets[:,0,:];T=jets[:,1:3,:];S=jets[:,3:6,:]
        B,B1,B2=self.basis(X[:,2]);gap=self.points[None,:,:2]-X[:,None,:2]
        n=len(X);D=np.zeros((n,6,3,self.count));rhs=np.einsum('nka,nk->nak',gap,B)
        D[:,0,:2]=rhs
        for a in range(2):
            D[:,a+1,:2]=np.einsum('nk,n,nkj->njk',B1,T[:,a,2],gap)-np.einsum('nk,nj->njk',B,T[:,a,:2])
        for q,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            factor=B2*(T[:,a,2]*T[:,b,2])[:,None]+B1*S[:,q,2,None]
            cross=T[:,a,2,None]*T[:,b,:2]+T[:,b,2,None]*T[:,a,:2]
            D[:,q+3,:2]=np.einsum('nk,nkj->njk',factor,gap)-np.einsum('nk,nj->njk',B1,cross)-np.einsum('nk,nj->njk',B,S[:,q,:2])
        # Position-dependent barycentric weights also change tangents to the horizontal levels.
        x=X[:,:2];t=T[:,:,:2];w=S[:,:,:2];a=1./np.sqrt(self.R*self.R+np.sum(x*x,axis=1));v=np.einsum('ni,nji->nj',x,t)
        ai=-a[:,None]**3*v;F=np.zeros((n,6,3));F[:,0,0]=1.;F[:,0,1:]=x*a[:,None]
        F[:,1:3,1:]=t*a[:,None,None]+x[:,None,:]*ai[:,:,None]
        for q,(i,j) in enumerate(((0,0),(0,1),(1,1))):
            aj=3*a**5*v[:,i]*v[:,j]-a**3*(np.sum(t[:,i]*t[:,j],axis=1)+np.sum(x*w[:,q],axis=1))
            F[:,3+q,1:]=w[:,q]*a[:,None]+t[:,i]*ai[:,j,None]+t[:,j]*ai[:,i,None]+x*aj[:,None]
        out=np.zeros((n,6,3,self.count,3))
        def prod(ij,ik):return D[:,ij,:,:,None]*F[:,ik,None,None,:]
        out[:,0]=prod(0,0)
        for i in (1,2):out[:,i]=prod(i,0)+prod(0,i)
        for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
            out[:,k]=prod(k,0)+prod(i,j)+prod(j,i)+prod(0,k)
        return out.reshape(n,6,3,self.n)
    def transform(self,z,c):
        out=z.copy()
        if np.any(c):
            for begin in range(0,len(z),384):
                section=slice(begin,begin+384)
                out[section]+=np.einsum('nijk,k->nij',self.columns(z[section]),c)
        return out
    def proof(self,c):
        from fractions import Fraction
        rows=[[Fraction.from_float(float(x)) for x in a] for a in c]
        zero=all(rows[0][i]>=abs(rows[0][i+1])+abs(rows[0][i+2]) for i in range(0,self.n,3))
        def cost(q):
            total=0
            for i in range(0,self.n,3):
                b=abs(q[i+1])+abs(q[i+2]);total+=max(0,q[i]+b)+3*b/2
            return total
        excess=max(cost(q) for q in rows)
        return dict(initial_convex_partition=zero,largest_horizontal_derivative_cost=str(excess),admissible=zero and excess<1)

class FiberWorld:
    def __init__(self,world,field,coef):
        self.parent=world;self.field=field;self.coef=coef;self.F=world.F;self.s=world.s;self.c=world.c
        self.cache={};self.ext=world.base.ext;self.sigma=world.base.sigma;self.base=world.base
    def pair(self,t,y,v):
        q=self.parent.point(float(t),y,v);xy=np.c_[y,v];Y,V,J,_=bank.map2(y,v,at(t,self.F.mc))
        original=self.parent.any(0.,np.c_[Y,V])
        a=Points(self.F.W.p,Y,TAU*V).w;b=Points(self.F.W.p,y,TAU*v).w
        tr=J.swapaxes(-1,-2)*np.stack((a[0],TAU*a[1]),axis=1)[:,None,:]/np.stack((b[0],TAU*b[1]),axis=1)[:,:,None]
        baseline=tr@original.z[:,1:3]
        E=q.inv@baseline
        if np.max(abs(E@E.swapaxes(-1,-2)-np.eye(2)))>3e-7:raise ArithmeticError('incorrect initial material coframe')
        d0=np.einsum('nij,njak->niak',tr,self.field.columns(original.z)[:,1:3])
        dt=self.field.columns(q.z)
        return copy(q),baseline,d0,dt
    def point(self,t,y,v,parent=None):
        q=copy(self.parent.point(float(t),y,v))
        Y,V,J,_=bank.map2(y,v,at(t,self.F.mc));original=self.parent.any(0.,np.c_[Y,V])
        a=Points(self.F.W.p,Y,TAU*V).w;b=Points(self.F.W.p,y,TAU*v).w
        tr=J.swapaxes(-1,-2)*np.stack((a[0],TAU*a[1]),axis=1)[:,None,:]/np.stack((b[0],TAU*b[1]),axis=1)[:,:,None]
        T=tr@self.field.transform(original.z,self.coef[0])[:,1:3]
        q.inv=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
        q.z=self.field.transform(q.z,at(t,self.coef));return q
    def any(self,t,xy):
        xy=np.asarray(xy);key=(float(t),xy.tobytes())
        if key not in self.cache:
            if len(self.cache)>40:self.cache.clear()
            self.cache[key]=self.point(t,xy[:,0],xy[:,1])
        return self.cache[key]
class FiberAudit(DiskAudit):
    def polar(self,t):
        V=self.W;H=V.parent;p=self.g.ref.pole0
        def pole(s):
            z=p+bank.POLE@at(s,H.F.parent)+V.ext.pole(s,V.sigma)
            old=H.profile.transform(z[None],at(s,H.coef))
            return V.field.transform(old,at(s,V.coef))[0]
        Z=pole(t);Q=pole(0.);E=np.linalg.solve(np.linalg.cholesky(Q[1:3]@Q[1:3].T),Z[1:3])
        return float(np.max(abs(np.linalg.eigvalsh(E@E.T)-1))),float(bank.RNEW*np.max(abs(tensor(Z[None])[3])))
class ReturnedPaths:
    """Use only previously retained material nodes. Re-evaluate all world points on the new physical pair."""
    def __init__(self,parent,field,aux):
        from fractions import Fraction
        case=json.loads(next(aux.rglob('proved_all_waist_distance_star_of_the_actual_initial_world_and_true_terminal_chord.json')).read_text())
        self.curves=[];self.R=bank.RNEW;self.n=field.n
        seen=set()
        for layer in case['stages']:
            for entry in layer.get('supporting_paths',[]):
                seq=tuple((float(y),float(Fraction(v))%1.) for y,v in entry['material_points'])
                if len(seq)<2 or seq in seen or seq[::-1] in seen:continue
                seen.add(seq);xy=np.array(seq);z=parent.any(0.,xy).z;D=field.columns(z)[:,0]
                if np.max(abs(D[[0,-1]]))>3e-11:raise ArithmeticError('a new physical field displaces a verified waist mark')
                # All stages with these two world fields are literally fixed on an open neighborhood of the whole marked waist.
                target=0.;state=None
                for t in np.unique(np.r_[TIMES,np.linspace(0.,1.,15)]):
                    a,v=bank.inverse(xy[[0,-1],0],xy[[0,-1],1],at(t,parent.F.mc))
                    foot=parent.any(float(t),np.c_[a,v]).z
                    if np.max(abs(field.columns(foot)))>2e-8:raise ArithmeticError('nonzero new waist two-jet in a returned path')
                    normal=tensor(foot)[2];d=foot[1,0]-foot[0,0];chord=np.linalg.norm(d)
                    if chord<=1e-14:continue
                    vertical=np.clip(abs(normal@(d/chord)),0.,1.);angle=np.arcsin(vertical)
                    correction=self.R*sum(angle-vertical) if chord>=self.R*sum(angle) else 0.
                    if chord+correction>target:
                        target=float(chord+correction);state=[float(t),float(chord),float(correction)]
                if target>0:self.curves.append((np.diff(z[:,0],axis=0),np.diff(D,axis=0),target,state,xy[[0,-1]].tolist()))
        if not self.curves:raise ArithmeticError('empty attained path certificate')
    def values(self,coef):
        rows=[];rhs=[];details=[]
        for base,deriv,target,state,feet in self.curves:
            d=base+np.einsum('ijk,k->ij',deriv,coef)
            norm=np.linalg.norm(d,axis=1);u=norm/(2*self.R)
            if np.max(u)>=1.-3e-10:continue
            length=2*self.R*np.arcsin(u).sum()
            if length<=0:continue
            e=d/np.maximum(norm,1.e-30)[:,None]
            grad=np.einsum('ij,ijk,i->k',e,deriv,1./np.sqrt(1.-u*u))
            rows.append(grad/target);rhs.append(length/target)
            details.append(dict(material_endpoints=feet,terminal_case=state,upper_if_reach=float(length),
                                target_over_initial=float(target/length),max_edge_over_two_r=float(max(u))))
        return np.array(rows).reshape(-1,self.n),np.array(rhs),details
    def record(self,value,coef):
        _,_,z=self.values(coef);value['returned_path_conditions']=z
        if z:
            old=value['network_peak'];peak=max(q['target_over_initial']-1 for q in z)
            value['network_peak']=max(old,peak);value['score']+=2.4*(value['network_peak']-old)

class FiberRoutes:
    def __init__(self,world,field,data,order):
        self.returned_paths=getattr(world,'returned_paths',None)
        ids=data['edges'];edge=ids[np.all(ids>0,axis=1)];p=data['coord']
        s,self.w,self.order=regular_polar_path_quadrature(p,edge,order)
        self.blocks=[]
        for j in range(0,len(edge),24):
            e=edge[j:j+24];a=p[e[:,0]];dv=p[e[:,1]]-a
            x=a[:,None,:]+s[None,:,None]*dv[:,None,:];r2=np.sum(x*x,axis=2)
            if np.min(r2)<1e-18:raise ArithmeticError('quadrature in exceptional polar parameter')
            y=np.maximum(0.,1.-r2).ravel();v=np.arctan2(x[:,:,1],x[:,:,0]).ravel()/TAU
            dy=-2*np.einsum('nki,ni->nk',x,dv);du=(x[:,:,0]*dv[:,None,1]-x[:,:,1]*dv[:,None,0])/r2
            wt=Points(world.F.W.p,y,TAU*v).w;dirs=np.stack((dy.ravel()*wt[0],du.ravel()*wt[1]),axis=1)
            Z=world.any(0.,np.c_[y,v]).z
            D=field.columns(Z);tangent=np.einsum('ni,nij->nj',dirs,Z[:,1:3])
            load=np.einsum('ni,nijk->njk',dirs,D[:,1:3])
            self.blocks.append((tangent.reshape(len(e),len(s),3),load.reshape(len(e),len(s),3,field.n)))
            world.cache.clear();world.base.cache.clear()
        self.e=edge-1
    def length(self,c):
        lens=[];jac=[]
        for T,B in self.blocks:
            u=T+np.einsum('eqjk,k->eqj',B,c);speed=np.linalg.norm(u,axis=2)
            if np.min(speed)<1e-12:raise ArithmeticError('degenerate material route')
            lens.append(speed@self.w);jac.append(np.einsum('eqj,eqjk,q->ek',u/speed[:,:,None],B,self.w))
        return np.concatenate(lens),np.vstack(jac)
    def graph(self,V,data):
        P=bank.Graph.__new__(bank.Graph);P.W=V;P.e=self.e;P.i,P.j=self.e.T;P.L=self.length(V.coef[0])[0];P.pts={}
        xy=data['coord'][1:];P.y=np.maximum(0.,1.-np.sum(xy*xy,axis=1));P.y[P.y<1e-12]=0.
        P.v=np.arctan2(xy[:,1],xy[:,0])/TAU
        Z,_=P.native(0.);P.lower=2*bank.RNEW*np.sin(np.minimum(np.pi/2,bank.mag(Z[P.i]-Z[P.j])/(2*bank.RNEW)))
        return P

def joint_direction(world,field,c,route,data,kept,eps,trust,coefficient_window=None,support_centers=None):
    from scipy.optimize import linprog
    from scipy import sparse
    centers={} if support_centers is None else {float(r['time']):r for r in support_centers if r.get('valid') and r['minimum']>.6*bank.RNEW}
    V=FiberWorld(world,field,c);nt,p=c.shape;n=nt*p;nr=n+4;rows=[];rhs=[];cuts=[]
    def time_weights(t):
        j=int(np.clip(np.searchsorted(TIMES,t,'right')-1,0,nt-2));a=(t-TIMES[j])/(TIMES[j+1]-TIMES[j])
        return ((j,1.-a),(j+1,a))
    def lift(a,t):
        r=np.zeros((len(a),n))
        for j,w in time_weights(t):r[:,j*p:(j+1)*p]+=w*a
        return r
    def add(a,b,slot):
        if not len(b):return
        z=np.zeros((len(b),nr));z[:,:n]=a
        if slot is not None:z[:,n+slot]=-1.
        rows.append(sparse.csr_matrix(z));rhs.extend(np.asarray(b).ravel())
    def both(value,jac,t,slot,limit,count):
        for sign in (-1.,1.):
            ids=np.argsort(sign*value)[-count:]
            add(lift(sign*jac[ids],t),limit-sign*value[ids],slot)
    if route.returned_paths is not None:
        jac,length,_=route.returned_paths.values(c[0]);stretch=np.sqrt(1.+eps)
        add(lift(-stretch*jac,0.),stretch*length-1.,3)
    L,Lj=route.length(c[0]);P=route.graph(V,data)
    ids=np.isin(P.i+1,data['index'])&np.isin(P.j+1,data['index'])
    coords,_=P.native(1.);ch=bank.mag(coords[P.i[ids]]-coords[P.j[ids]])
    add(lift(-Lj[ids]/L[ids,None],0.),1.-ch/L[ids],3)
    y,u=np.meshgrid(np.unique(np.r_[.001,.008,.022,.057,.11,.21,.53,.87,.979,.997,(np.arange(25)+.31)/25]),(np.arange(49)+.47)/49,indexing='ij')
    grid=np.c_[y.ravel(),u.ravel()];tt=np.unique(np.r_[TIMES,np.linspace(0.,1.,15)])
    for t in tt:
        extra=np.array(sorted(kept.get(t,[]))).reshape(-1,2);xy=np.vstack((grid,extra[extra[:,0]<1.]))
        q,T,D0,Dt=V.pair(t,xy[:,0],xy[:,1]);U=T+np.einsum('nijk,k->nij',D0,c[0]);Z=q.z+np.einsum('nijk,k->nij',Dt,at(t,c))
        inv=np.linalg.inv(np.linalg.cholesky(U@U.swapaxes(-1,-2)))
        G,_,_,_,_=tensor(Z)
        _,eig=np.linalg.eigh(inv@G@inv.swapaxes(-1,-2))
        rays=[(inv.swapaxes(-1,-2)@eig)[:,:,k] for k in (0,1)]
        for a in np.pi*np.arange(0,6)/6:rays.append(np.einsum('nji,j->ni',inv,[np.cos(a),np.sin(a)]))
        for ray in rays:
            x=np.einsum('ni,nij->nj',ray,Z[:,1:3]);u=np.einsum('ni,nij->nj',ray,U)
            B=np.einsum('ni,nijk->njk',ray,Dt[:,1:3]);A=np.einsum('ni,nijk->njk',ray,D0)
            for sign in (-1.,1.):
                factor=1.+sign*eps
                residual=sign*(np.sum(x*x,axis=1)-factor*np.sum(u*u,axis=1))
                h=np.argsort(residual)[-55:]
                linear=lift(2*sign*np.einsum('ij,ijk->ik',x[h],B[h]),t)+lift(-2*sign*factor*np.einsum('ij,ijk->ik',u[h],A[h]),0.)
                J=B[h] if sign>0 else np.sqrt(factor)*A[h]
                jt=t if sign>0 else 0.
                add(linear,-residual[h],0);cuts.append((linear,residual[h],J,jt))
        _,_,kv,K=price_jets(Z,inv,Dt)
        both(kv.ravel(),K.reshape(-1,p),t,1,.993,100)
        if float(t) in centers:
            row=centers[float(t)];origin=np.r_[row['center_xy'],0.]
            normal=row['outward_orientation']*tensor(Z)[2];offset=Z[:,0]-origin
            h=np.einsum('ni,ni->n',offset,normal);T=Z[:,1:3]
            b=np.linalg.solve(G,np.einsum('ni,nji->nj',offset,T)[:,:,None])[:,:,0]
            dh=np.einsum('ni,nik->nk',normal,Dt[:,0])-np.einsum('ni,nj,njik->nk',normal,b,Dt[:,1:3])
            ids=np.argsort(h)[:48]
            add(lift(-dh[ids]/bank.RNEW,t),h[ids]/bank.RNEW-1.,2)
        val,grad=contact_jac(Z,Dt,bank.RNEW);idx=np.argsort(val)[-120:];add(lift(grad[idx],t),-val[idx],2)
        S=WaistContacts(V,t,[],V.sigma,163,tensor,bank.RNEW)
        S.dvertices=np.zeros((*S.vertices.shape,p));S.dnormals=np.zeros((*S.normals.shape,p))
        v,_,g,*_=S.price(Z,Dt);idx=np.argsort(v.ravel())[-100:];add(lift(g.reshape(-1,p)[idx],t),-v.ravel()[idx],2)
        V.cache.clear();world.cache.clear();world.base.cache.clear()
    cap=.84
    if coefficient_window is None:
        for i in range(0,p,3):
            for sx in (-1.,1.):
                for sy in (-1.,1.):
                    A=np.zeros((1,n));A[0,i:i+3]=[-1.,sx,sy]
                    add(A,np.array([-(A[0,:p]@c[0])]),None)
        bounds=[(max(-trust,(0. if j==0 and k%3==0 else -cap)-c[j,k]),min(trust,cap-c[j,k])) for j in range(nt) for k in range(p)]
    else:
        lo,hi=coefficient_window;lower=np.broadcast_to(lo,c.shape);upper=np.broadcast_to(hi,c.shape)
        bounds=[(max(-trust,lower[j,k]-c[j,k]),min(trust,upper[j,k]-c[j,k])) for j in range(nt) for k in range(p)]
    history=[]
    for _ in range(14):
        sol=linprog(np.r_[np.zeros(n),1.,3.,1.5,2.4],A_ub=sparse.vstack(rows),b_ub=np.array(rhs),
                    bounds=bounds+[(0.,None)]*4,method='highs')
        if not sol.success:return None,dict(message=sol.message)
        d=sol.x[:n];peak=0.;added=0
        for linear,base,J,t in cuts:
            dc=at(t,d.reshape(nt,p));z=J@dc;squared=np.sum(z*z,axis=1)
            err=base+linear@d+squared-sol.x[n];bad=np.flatnonzero(err>1e-7)
            peak=max(peak,float(np.max(err)))
            if not len(bad):continue
            bad=bad[np.argsort(err[bad])[-5:]];added+=len(bad)
            T=linear[bad]+lift(2*np.einsum('ij,ijk->ik',z[bad],J[bad]),t)
            add(T,-base[bad]+squared[bad],0)
        proposed=c+d.reshape(nt,p)
        for j in range(nt if coefficient_window is None else 0):
            values=proposed[j].reshape(-1,3);length=np.sum(abs(values[:,1:]),axis=1)
            active=(values[:,0]+length)>0.;cost=np.maximum(0.,values[:,0]+length).sum()+1.5*length.sum()
            excess=float(cost-cap);peak=max(peak,excess)
            if excess>1.e-9:
                coeff=np.c_[active,(active.astype(float)+1.5)[:,None]*np.sign(values[:,1:])].ravel()
                row=np.zeros((1,n));row[0,j*p:(j+1)*p]=coeff
                add(row,np.array([cap-coeff@c[j]]),None);added+=1
        history.append((peak,added))
        if not added:break
    ans=c+d.reshape(nt,p)
    if coefficient_window is None:
        initial=ans[0].reshape(-1,3);initial[:,0]=np.maximum(initial[:,0],np.nextafter(np.sum(abs(initial[:,1:]),axis=1),np.inf))
        for row in initial:
            if np.max(abs(row))<1.e-14:row[:]=0.
    return ans,dict(cut_history=history,remaining_finite_quadratic_model_violation=peak,guide_epigraphs=sol.x[n:].tolist(),rows=len(rhs))

def main(root,aux,out,recovered=None,completed_height=None):
    initial,rim,first,tab,five=restore(root,aux)
    case=completed_height if completed_height is not None else json.loads(next(aux.rglob('one_jointly_attained_initial_vertical_metric_and_all_true_waist_cap_phases.json')).read_text())
    if 'independent' not in case:
        from r940_change_the_initial_induced_metric_and_all_fifth_sphere_caps_with_positive_vertical_profiles_and_an_integrated_global_diameter_constraint import main as finish_attained_height
        case=finish_attained_height(root,aux,out,case)
    if 'independent' not in case or not case['initial_diameter_certificate']['diameter_comparison']:
        raise ValueError('a completed shared initial height field with its diameter certificate is required')
    co=np.array(case['world_coefficients']);angles=np.array(case['angular_controls'])
    if co.shape!=first.shape:raise ValueError('changed physical world dimension')
    ext=make_fields(initial,rim,angles,case['waist_extension_order'])[0]
    core=DiskWorld(initial,co,ext,case['waist_extension_sigma'])
    profile=HeightProfile(np.array(case['height_breaks']),case['degree'])
    world=PhysicalHeight(core,profile,np.array(case['coef']))
    # These fixed material coordinates name actual fiber endpoints on the parent induced-metric world.
    xy0=np.array([[y,(j+.19+.07*k)/4] for k,y in enumerate((.33,.62,.898)) for j in range(4)])
    rimz=world.any(0.,np.c_[np.zeros(9),np.arange(9)/9]).z[:,0,2]
    if np.ptp(rimz)>3e-10:raise ValueError('the restored material waist is not planar')
    collar=float(np.max(rimz)+.002)
    loc=world.any(0.,xy0).z[:,0,2];xy0=xy0[loc>collar+.015]
    if len(xy0)<3:raise ValueError('too few real reflected fibers')
    field=AnchorField(lambda xy:world.any(0.,xy).z,collar,xy0);c=np.zeros((len(TIMES),field.n))
    kept={}
    for t,y,v in case['kept']:
        if y<1.:kept.setdefault(float(t),set()).add((float(y),float(v)))
    data=np.load(next(aux.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz')))
    out.mkdir(exist_ok=True);path=out/'initial_convex_fibers_and_true_two_sided_control_of_every_relative_gram.json'
    rec=dict(source_independent=case['independent'],anchor_material=xy0.tolist(),anchor_points=field.points.tolist(),
             spatial_normalization_radius=field.R,position_dependent_weights_per_fiber=3,
             collar_height=collar,original_diameter=case['diameter'],initial_height_controls=case['coef'],
             world_coefficients=case['world_coefficients'],angular_controls=case['angular_controls'],coef=c.tolist(),steps=[],trials=[])
    if recovered is not None:
        if 'independent' in recovered:raise ValueError('the fiber independent field already exists')
        for key in rec:
            if key not in ('coef','steps','trials') and recovered.get(key)!=rec[key]:
                raise ValueError(('different frozen height or fiber definition',key))
        if not recovered.get('steps') or recovered['coef']!=recovered['steps'][-1]['coef']:
            raise ValueError('the actual accepted final fiber coefficients are missing')
        c=np.asarray(recovered['coef'],float)
        if c.shape!=(len(TIMES),field.n) or field.proof(c)!=recovered['steps'][-1]['diameter'] or not field.proof(c)['admissible']:
            raise ArithmeticError('the recovered fiber world has a different initial diameter proof')
        _,budget=bank.diameter_radius(initial.s)
        if budget['diameter_upper']!=case['diameter']['diameter_upper']:
            raise ArithmeticError('different induced initial diameter')
        kept={}
        for t,y,v in recovered['kept']:
            if y<1:kept.setdefault(float(t),set()).add((float(y),float(v)))
        rec=recovered.copy()
        rec['recovered_accepted_fiber_world']=True
        print('RESTORED ACTUAL FIBER STEPS FOR THEIR MISSING INDEPENDENT WORLD CHECK',len(rec['steps']),rec['steps'][-1]['iteration'],rec['steps'][-1]['factor'],flush=True)
    def save():
        rec['kept']=[[t,*x] for t,pts in kept.items() for x in sorted(pts)]
        tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(rec));tmp.replace(path)
    save()
    if recovered is None:
        # Differentiate the actual Cartesian ambient map independently of the surface coframe and all chart connections.
        rng=np.random.default_rng(770389);rngc=rng.uniform(-.015,.023,field.n);q=np.zeros((48,6,3))
        q[:,0,:2]=rng.normal(size=(len(q),2));q[:,0,2]=rng.uniform(collar+.001,np.max(field.points[:,2])+.005,len(q))
        q[:,1:]=rng.normal(size=q[:,1:].shape);true=field.transform(q,rngc);err=0.
        for u in ([1.,0.],[0.,1.],[.51,-.87]):
            u=np.array(u);sq=np.array([u[0]**2,2*u[0]*u[1],u[1]**2])
            tangent=np.einsum('i,nij->nj',u,q[:,1:3]);acc=np.einsum('i,nij->nj',sq,q[:,3:])
            def vals(h):
                v=np.zeros_like(q);v[:,0]=q[:,0]+h*tangent+h*h*acc/2;v[:,1]=tangent+h*acc
                z=field.transform(v,rngc);return z[:,0],z[:,1]
            p,dp=vals(1e-7);m,dm=vals(-1e-7)
            a=np.einsum('i,nij->nj',u,true[:,1:3]);b=np.einsum('i,nij->nj',sq,true[:,3:])
            err=max(err,float(np.max(abs((p-m)/2e-7-a)/(1+abs(a)))),float(np.max(abs((dp-dm)/2e-7-b)/(1+abs(b)))))
        if err>6e-6:raise ArithmeticError(('incorrect second derivatives of the physical fiber fields',err))
        rec['world_jet_check']=err;save()
    zero=np.zeros_like(co)
    def audit(c,route,ns,nn,nu,es,hs):
        V=FiberWorld(world,field,c);P=route.graph(V,data)
        A=FiberAudit(V,nn,nu,.363);E=bank.MatrixEnergy(V,*es);times=np.unique(np.r_[TIMES,np.linspace(0.,1.,ns),tab['time']])
        val=A.aggregate(zero,times,P,E,kept,True,hs);peak=-np.inf;w=None
        y,u=np.meshgrid(np.unique(np.r_[.0005,.007,.017,.053,.119,.179,.31,.47,.699,.89,.979,.997,(np.arange(nn)+.39)/nn]),(np.arange(nu)+.273)/nu,indexing='ij')
        grid=np.c_[y.ravel(),u.ravel()]
        for t in times:
            t=float(t);extra=np.asarray(sorted(kept.get(t,[]))).reshape(-1,2);xy=np.vstack((grid,extra[extra[:,0]<1.]))
            v=V.any(t,xy);q=v.z;D=np.zeros((*q.shape,0));S=WaistContacts(V,t,[],V.sigma,2*nu+1,tensor,bank.RNEW)
            upper,lower,*_=S.price(q,D);idx=np.unravel_index(np.argmax(upper),upper.shape)
            if upper[idx]>peak:peak=float(upper[idx]);w=[t,(-1,1)[idx[0]],xy[idx[1]].tolist(),peak,float(lower[idx])]
            sites=kept.setdefault(t,set())
            for j in np.argsort(upper.max(axis=0))[-3:]:sites.add(tuple(xy[j]))
            V.cache.clear();world.cache.clear();world.base.cache.clear()
        v=val['contact'];val['contact']=max(v,peak);val['score']+=1.5*(val['contact']-v);val['all_cylinder']=w
        if route.returned_paths is not None:route.returned_paths.record(val,c[0])
        return V,P,val
    if recovered is not None:
        from r940_stream_the_true_fifth_cap_fiber_world_in_independent_phase_blocks import checkpoint_fiber
        return checkpoint_fiber(world,field,c,rim,tab,co,kept,rec,aux,out,data,save)
    world.returned_paths=ReturnedPaths(world,field,aux)
    if recovered is None:
        route=FiberRoutes(world,field,data,10)
        V,P,cur=audit(c,route,15,32,91,(16,39),7);rec['first']=cur;save()
        print('ACTUAL INITIAL VERTICAL FIBERS AND INDUCED WORLD TENSOR',field.n,err,cur['gram'],cur['focus'],cur['contact'],cur['network_peak'],flush=True)
        trust=min(.045,.58/field.count)
        for j in range(5):
            z,info=joint_direction(world,field,c,route,data,kept,max(.01,.86*cur['gram']),trust)
            rec['last_model']=info;save()
            if z is None:break
            accepted=False
            for f in (1.,.5,.25,.125,.0625):
                trial=(1-f)*c+f*z;proof=field.proof(trial)
                if not proof['admissible']:continue
                Y,G,q=audit(trial,route,15,32,91,(16,39),7)
                row=dict(iteration=j,factor=f,coef=trial.tolist(),gram=q['gram'],focus=q['focus'],contact=q['contact'],
                         network=q['network_peak'],energy=q['energy_peak'],worst_focal=q['worst_focal'],score=q['score'],diameter=proof)
                rec['trials'].append(row);save()
                if q['score']<cur['score']-2e-6 and q['gram']<=cur['gram']+.00015 and q['focus']<=cur['focus']+.0003 and q['contact']<=cur['contact']+.0003:
                    c=trial;cur=q;V=Y;P=G;rec['coef']=c.tolist();rec['steps'].append(row);accepted=True;save()
                    print('ACCEPTED REAL INITIAL FIBER CONTRACTIONS AND SIGNED MOVING CAP PROFILES',j,f,q['gram'],q['focus'],q['contact'],q['network_peak'],flush=True);break
            trust=min(.06,trust*1.2) if accepted else .45*trust
            if trust<.001:break
    route=FiberRoutes(world,field,data,18);V,P,end=audit(c,route,35,64,193,(27,71),21)
    rec.update(independent=end,diameter_certificate=field.proof(c),all_waist_paths=boundary_path_envelope(P,rim,V));save()
    if recovered is None and 'initial_waist_speed_upper' in case:
        rec['conditional_reach_point_cloud']=(case['conditional_reach_point_cloud'] if not np.any(c[0]) and 'conditional_reach_point_cloud' in case else reach_route_cloud(V,case['initial_waist_speed_upper']));save()
        print('ACTUAL FIBER WORLD AND ALL UNMARKED BOUNDARY REGISTRATIONS IN THE CONDITIONAL REACH CLOUD',[(r['allowed_euclidean_position_error'],r['initial_rim_distance_upper'],r['common_free_metric_epsilon_lower']) for r in rec['conditional_reach_point_cloud']['point_box_cases']],flush=True)
    print('INDEPENDENT ACTUAL INDUCED INITIAL METRIC WITH A CONVEX HULL DIAMETER BOUND',len(rec['steps']),end['gram'],end['focus'],end['contact'],end['network_peak'],end['energy_peak'],rec['all_waist_paths']['complete_arclength_registration'],flush=True)
    return rec
if __name__=='__main__':main(*(Path(p) for p in __import__('sys').argv[1:4]))
