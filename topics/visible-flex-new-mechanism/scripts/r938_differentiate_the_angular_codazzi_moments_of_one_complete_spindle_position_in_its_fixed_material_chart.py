"""Weak Codazzi constraints and Cartesian derivatives on an irregular, fully periodic material grid."""
import numpy as np
import r938_exchange_the_actual_gaussian_curvature_and_signed_positive_shape_extrema_of_a_complete_registered_spindle as geo
sp=geo.sp


def orient(delta):return (delta+np.pi)%(2*np.pi)-np.pi


def weights(t,u):
    """Vertex quadrature on the oriented original material cylinder, including its two rims."""
    if t.ndim!=2 or t.shape!=u.shape or t.shape[0]<3 or t.shape[1]<6:raise ValueError('Insufficient cylindrical grid')
    nr,nc=t.shape;area=np.zeros_like(t);boundary=np.zeros_like(t)
    order=np.argsort(np.mod(u[0],2*np.pi),kind='stable')
    ids=np.arange(t.size).reshape(t.shape)[:,order]
    q0,q1=ids[:-1],ids[1:];q2,q3=np.roll(q1,-1,axis=1),np.roll(q0,-1,axis=1)
    tf,uf=t.ravel(),u.ravel()
    least=np.inf
    for a,b,c in ((q0,q1,q2),(q0,q2,q3)):
        cross=(tf[b]-tf[a])*orient(uf[c]-uf[a])-(tf[c]-tf[a])*orient(uf[b]-uf[a])
        least=min(least,float(cross.min()))
        for j in (a,b,c):np.add.at(area.ravel(),j.ravel(),cross.ravel()/(12*np.pi))
    if least < -1e-12 or abs(area.sum()-(t[-1].mean()-t[0].mean()))>2e-8:raise ValueError('The material quadrature is not an oriented cylinder')
    for j,sg in ((0,-1),(-1,1)):
        uj=u[j,order];gap=orient(np.roll(uj,-1)-uj)
        if gap.min() < -1e-12 or abs(gap.sum()-2*np.pi)>2e-9:raise ValueError('The complete rim is not in winding order')
        boundary[j,order]=sg*(gap+np.roll(gap,1))/(4*np.pi)
    return area.ravel(),boundary.ravel(),least


def smooth_steps(t,centers,widths):
    z=(t[None,:]-centers[:,None]+widths[:,None])/(2*widths[:,None])
    z=np.clip(z,0,1)
    return 1-z**3*(10+z*(-15+6*z)),-30*z**2*(1-z)**2/(2*widths[:,None])


class WeakRows:
    def __init__(self,g,shape,op):
        self.g=g;self.shape=shape
        w,bd,least=weights(g.s.reshape(shape),g.u.reshape(shape))
        self.mass=float(w.sum());self.least_triangle=least
        L=g.basis.spline.t[-1]
        c=np.asarray(op['weak_cuts'])*L;width=np.asarray(op['weak_widths'])*L
        h,dh=smooth_steps(g.s,c,width)
        p,v,acc,lam,lp=g.param
        A=[];B=[];D=[];families=[];labels=[]
        for k in op['weak_modes']:
            co=np.cos(k*g.u);sn=np.sin(k*g.u)
            E=(dh*w-h*bd)
            for n in range(len(c)):
                # E1 integrates phi_t Z - lambda phi_u m + phi P_t n and subtracts the two rims.
                A.append(E[n]*co);B.append(h[n]*w*lam*k*sn/p**2);D.append(h[n]*w*v*co)
                families.append(7);labels.append((int(k),float(c[n])))
                # E2 uses sin(k u). Its zero mode, the average of m, uses constant angle weight instead.
                A.append(np.zeros_like(w));B.append(E[n]*(sn if k else co))
                D.append(-h[n]*w*lam*p*k*co)
                families.append(8);labels.append((int(k),float(c[n])))
        self.A,self.B,self.D=map(np.asarray,(A,B,D));self.families=np.asarray(families,int);self.labels=labels

    def physical(self,W,need_rows):
        g=self.g;p,v,acc,lam,lp=g.param
        xu,xt=W[2],W[1]
        raw=np.cross(xu,xt);area=np.linalg.norm(raw,axis=1)
        if area.min()<1e-9:raise ValueError('Lost physical tangent plane')
        N=raw/area[:,None]
        T=[W[5]/p[:,None],W[4]*(p/lam)[:,None],W[3]/lam[:,None]**2]
        z,m,n=[sp.dot(q,N) for q in T];resid=self.A@z+self.B@m+self.D@n
        if not need_rows:return resid,None
        Q=[]
        for Y,h,du,dt,ang in zip(T,(z,m,n),(1/p,p/lam,1/lam**2),(0,1,2),(2,1,0),strict=True):
            q=(Y-h[:,None]*N)/area[:,None]
            coeff=[None,np.cross(q,xu),np.cross(xt,q),None,None,None]
            coeff[sp.ORD.index((dt,ang))]=du[:,None]*N
            Q.append(geo.cartesian_rows(g,np.arange(len(p)),coeff))
        return resid,self.A@Q[0]+self.B@Q[1]+self.D@Q[2]

    def report(self,W):
        val,_=self.physical(W,False);res={};peaks=[]
        for j in (7,8):
            ix=np.flatnonzero(self.families==j);idx=ix[np.argmax(abs(val[ix]))];k,t=self.labels[idx]
            peaks.append(abs(val[idx]));res[str(j)]=dict(maximum=float(abs(val[idx])),signed=float(val[idx]),harmonic=k,cut=t)
        return np.asarray(peaks),res

    def rows(self,W,op,verify):
        resid,J=self.physical(W,True);diag=None
        if verify:
            vec=np.sin(np.arange(J.shape[1])*.19+.62);vec/=np.linalg.norm(vec)
            D=self.g.change(vec);h=2e-5/max(1.,np.max(np.linalg.norm(D,axis=2)))
            above,_=self.physical(W+h*D,False);below,_=self.physical(W-h*D,False)
            slope=J@vec
            diag=dict(step=h,max_error=float(np.max(abs((above-below)/(2*h)-slope))),maximum_slope=float(abs(slope).max()))
        # All low harmonics and every radial cutoff are imposed with both signs.
        return np.vstack((J,-J)),np.r_[resid,-resid],np.tile(self.families,2),diag


def exchange(grids,states,weak,weak_states,peaks,B,H,op,it):
    info=[geo.rows(g,W,B,H,op,False) for g,W in zip(grids,states,strict=True)]
    info+= [q.rows(W,op,it==0) for q,W in zip(weak,weak_states,strict=True)]
    A=np.vstack([d[0] for d in info]);V=np.concatenate([d[1] for d in info]);F=np.concatenate([d[2] for d in info])
    scale=op['coefficient_size'][it%len(op['coefficient_size'])]/np.maximum(np.max(abs(A),axis=0),op['coefficient_floor'])
    ns=A.shape[1];nc=9;ep=np.eye(nc)[F]
    cuts=[np.column_stack((A*scale,-ep))];rhs=[-V]
    weights=np.array(op['merit_weights']);obj=np.r_[np.zeros(ns),weights]
    caps=np.maximum(peaks,np.array([np.max(V[F==j],initial=0.) for j in range(nc)]))+np.array(op['linear_slack'])
    bounds=[(-1,1)]*ns+[(0,float(x)) for x in caps]
    logs=[];proposal=None
    for ix in range(op['exchanges']):
        mat=geo.csr_matrix(np.vstack(cuts));sol=geo.linprog(obj,A_ub=mat,b_ub=np.concatenate(rhs),bounds=bounds,method='highs')
        log=dict(success=bool(sol.success),rows=mat.shape[0],message=str(sol.message));logs.append(log)
        if not sol.success:break
        proposal=sol.x[:ns]*scale
        log['epigraph']=sol.x[ns:].tolist()
        more=[];limits=[];tr=np.array(op['jet_trust'])
        for g in grids:
            D=g.change(proposal)
            for k,(dr,du) in enumerate(sp.ORD):
                mag=np.linalg.norm(D[k],axis=1)
                ids=geo.old.worst(mag/tr[k],g.s,g.u,op,op['trust_sites'])
                ids=ids[mag[ids]>tr[k]*1.001]
                if len(ids):
                    ray=D[k,ids]/mag[ids,None]
                    J=np.concatenate([ray[:,a,None]*g.basis.matrix(g.f,dr,du,a,ids) for a in range(3)],axis=1)
                    more.append(np.column_stack((J*scale,np.zeros((len(ids),nc)))));limits.extend([tr[k]]*len(ids))
        log['additional_trust_cuts']=len(limits)
        if not limits or ix+1==op['exchanges']:break
        cuts+=more;rhs.append(np.asarray(limits))
    if proposal is not None:
        actual=np.max([np.linalg.norm(g.change(proposal),axis=2).max(axis=1) for g in grids],axis=0)
        shrink=min(1.,np.min(np.array(op['jet_trust'])/actual.clip(1e-16)))
        proposal*=shrink;logs[-1].update(unscaled_all_six=actual.tolist(),actual_scale=float(shrink))
    return proposal,logs,[d[3] for d in info]
