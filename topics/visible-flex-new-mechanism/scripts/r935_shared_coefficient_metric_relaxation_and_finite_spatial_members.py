"""Lift a common bank of physical Cartesian scalar columns and extract actual three-dimensional fields."""
import numpy as np
from scipy.linalg import hadamard
from scipy.optimize import linprog
from scipy import sparse
from r935_finite_curvature_cones_in_the_measured_tangent_plane import Section


def canonical_columns(S):
    k=(S.basis.side_count-S.basis.n)//3
    return np.vstack([s*S.basis.side_count+S.basis.n+np.arange(3*k).reshape(k,3) for s in (0,1)])


def select_modes(S,sections,physical,cfg,iteration):
    ids=canonical_columns(S);m=len(ids)//2
    signal=np.zeros(2*m);mass=np.zeros(2*m)
    for sec in sections:
        T=sec.M@sec.Y[:,1:3]
        E=T@T.swapaxes(1,2)-np.eye(2)
        dual=E@T
        for s in (0,1):
            a=slice(s*sec.half,(s+1)*sec.half);b=slice(s*m,(s+1)*m)
            B=sec.M[a]@sec.fields[s][1][:,:,1:3].swapaxes(1,2)
            grad=np.einsum('nij,nik->kj',dual[a],B)
            signal[b]+=np.linalg.norm(grad,axis=1)/len(B)
            mass[b]+=np.mean(np.sum(B*B,axis=1),axis=0)
    signal/=np.sqrt(np.maximum(mass,1e-20))
    geom=np.zeros_like(signal)
    for batch in physical:
        for name,val,grad in batch:
            if name in ('ball','curvature','material_motion') and val>0:
                d=np.linalg.norm(np.asarray(grad)[ids],axis=1)
                geom+=d/max(1e-10,np.max(d))
    score=signal/max(np.max(signal),1e-15)+cfg['geometry_selection']*geom/max(np.max(geom),1e-15)
    selected=[]
    n=cfg['modes_per_side']
    for s in (0,1):
        order=s*m+np.argsort(-score[s*m:(s+1)*m],kind='stable')
        selected.extend(order[:n-1])
        selected.append(order[min(n-1+iteration%max(1,len(order)-n+1),len(order)-1)])
    return np.asarray(selected,int),ids[np.asarray(selected,int)],score


class Field:
    def __init__(self,sec,selected,m,unit):
        self.sec=sec;self.Y=sec.Y;self.T=sec.M@self.Y[:,1:3]
        self.jet=np.zeros((len(self.Y),6,len(selected)))
        for s in (0,1):
            a=slice(s*sec.half,(s+1)*sec.half)
            keep=np.flatnonzero(selected//m==s)
            self.jet[a][:,:,keep]=unit*sec.fields[s][1][:,selected[keep]%m].swapaxes(1,2)
        self.B=sec.M@self.jet[:,1:3]
        self.G0=self.T@self.T.swapaxes(1,2)
    def relaxed(self,U,H):
        a=(self.T@U)@self.B.swapaxes(1,2)
        return self.G0+a+a.swapaxes(1,2)+(self.B@H)@self.B.swapaxes(1,2)
    def actual(self,U):
        V=self.Y+self.jet@U.T
        T=V[:,1:3];W=np.cross(T[:,0],T[:,1]);det=np.einsum('ni,ni->n',W,W)
        if not np.all(det>1e-20):return 1e8,1e8
        n=W/np.sqrt(det)[:,None]
        G=T@T.swapaxes(1,2);II=np.einsum('njk,nk->nj',V[:,3:6],n)
        half=(G[:,1,1]*II[:,0]-2*G[:,0,1]*II[:,1]+G[:,0,0]*II[:,2])/(2*det)
        kg=(II[:,0]*II[:,2]-II[:,1]**2)/det
        curvature=np.max(abs(half)+np.sqrt(np.maximum(0.,half**2-kg)))
        g=self.sec.M@G@self.sec.M.swapaxes(1,2)
        return float(np.max(abs(np.linalg.eigvalsh(g)-1))),float(curvature)


def fit(S,grids,ph,physical,c,diameter,iteration):
    cfg=c['lifted_cartesian']
    secs=[Section(S,g,float(b)) for g in grids for b in ph]
    selected,ids,priority=select_modes(S,secs,physical,cfg,iteration)
    m=len(canonical_columns(S))//2;k=len(selected);unit=cfg['unit']
    fields=[Field(s,selected,m,unit) for s in secs]
    ir,jr=np.triu_indices(k);fac=1+(ir!=jr)
    nu=3*k;nh=len(ir);base=nu+nh
    names=['metric','curvature','ball','material_motion','inner_diameter','material_chord']
    weights=np.asarray(cfg['weights']);ind={n:i for i,n in enumerate(names)}
    nvars=base+len(names);A=[];b=[];physical_rows=[]
    def put(off,row,name=None):
        z=np.zeros(nvars);z[:base]=row
        if name is not None:z[base+ind[name]]=-1.
        A.append(z);b.append(-off)
    def hh(i,j):return fac*i[ir]*j[jr]
    def unwrap(v):
        U=v[:nu].reshape(3,k);H=np.zeros((k,k))
        H[ir,jr]=v[nu:base];H[jr,ir]=v[nu:base]
        return U,H
    for batch in physical:
        for name,val,grad in batch:
            if name in ind and name!='metric':
                d=unit*np.asarray(grad)[ids].T.ravel()
                put(val,np.r_[d,np.zeros(nh)],name);physical_rows.append((name,float(val),d))
    def oracle(v):
        U,H=unwrap(v);peaks={name:0. for name in names}
        Q=np.block([[np.eye(3),U],[U.T,H]])
        val,vec=np.linalg.eigh(Q)
        for j in np.flatnonzero(val<-cfg['psd_tolerance']):
            a,t=vec[:3,j],vec[3:,j]
            put(-a@a,np.r_[-2*np.outer(a,t).ravel(),-hh(t,t)])
        for field in fields:
            ev,evec=np.linalg.eigh(field.relaxed(U,H))
            for direction,sign in ((0,-1),(1,1)):
                r=sign*(ev[:,direction]-1)
                peaks['metric']=max(peaks['metric'],float(np.max(r)))
                half=field.sec.half
                for h in (0,1):
                    start=h*half;ii=start+np.argsort(r[start:start+half])[-cfg['cuts']:]
                    for i in ii:
                        u=evec[i,:,direction];z=u@field.T[i];t=u@field.B[i]
                        put(sign*(z@z-1),sign*np.r_[2*np.outer(z,t).ravel(),hh(t,t)],'metric')
        for name,val0,d in physical_rows:peaks[name]=max(peaks[name],float(val0+d@v[:nu]))
        return peaks,float(val[0])
    zero=np.zeros(nvars);p0,_=oracle(zero)
    trace=np.r_[np.zeros(nu),(ir==jr).astype(float)]
    put(-cfg['total_coefficient_square'],trace)
    obj=np.r_[cfg['trace_cost']*trace,weights]
    bounds=[(-1.,1.)]*nu+[(0.,1.) if i==j else (-1.,1.) for i,j in zip(ir,jr)]+[(0.,None)]*len(names)
    history=[];best=None;cost=float('inf')
    for it in range(cfg['rounds']):
        result=linprog(obj,A_ub=sparse.csr_matrix(np.asarray(A)),b_ub=np.asarray(b),bounds=bounds,
                       method='highs',options={'time_limit':cfg['lp_seconds']})
        if result.x is None:
            history.append(dict(status=int(result.status),why=result.message));break
        v=result.x;peaks,lo=oracle(v)
        U,H=unwrap(v)
        ev,E=np.linalg.eigh(H-U.T@U);pos=np.maximum(0.,ev)
        # Keep the true U, and measure the matrix perturbation that pays for the Schur defect.
        Sres=(E*pos)@E.T;Hpos=U.T@U+Sres
        peaks['metric']=max(float(np.max(abs(np.linalg.eigvalsh(f.relaxed(U,Hpos))-1))) for f in fields)
        score=sum(weights[ind[n]]*z for n,z in peaks.items())+cfg['trace_cost']*np.trace(Hpos)
        history.append(dict(round=it,relaxed_lp=float(result.fun),projected_score=float(score),
                      model_eigenvalue=lo,schur_spectrum=ev.tolist(),projected_metric=peaks['metric'],cuts=len(A)))
        if score<cost:best=(U.copy(),Sres.copy(),Hpos.copy());cost=score
        if result.success and lo>=-cfg['psd_tolerance'] and score<=result.fun+cfg['separation_gap']:break
    if best is None:return [],dict(center=p0,selected=selected.tolist(),history=history)
    U,Sres,Hpos=best;ev,V=np.linalg.eigh(Sres);order=np.flatnonzero(ev>cfg['round_epsilon'])[::-1]
    L=np.sqrt(ev[order])[:,None]*V[:,order].T
    r=len(L);bank=[('physical mean',U)];orient=[]
    if r:
        for row in L:
            C=np.zeros((3,3))
            for f in fields:
                t=f.T+f.B@U.T;w=f.B@row
                v=np.einsum('nij,ni->nj',t,w)
                C+=np.einsum('n,nij,nik->jk',np.sum(w*w,axis=1),t,t)+v.T@v
            _,vectors=np.linalg.eigh(C);orient.append(vectors[:,0])
        axes=np.asarray(orient).T;u,_,vt=np.linalg.svd(axes[:,:min(r,3)],full_matrices=False)
        ortho=axes.copy();ortho[:,:min(r,3)]=u@vt
        msign=1<<(r.bit_length());signs=hadamard(msign)[:,1:r+1]
        for family,directions in [('least mixed strain',axes),('orthogonal leading axes',ortho)]:
            for j,s in enumerate(signs):
                bank.append((family+' '+str(j),U+(directions*s)@L))
    ranked=[];rows=[]
    for name,mat in bank:
        for alpha in cfg['preselection_scales']:
            u=alpha*mat;flat=u.ravel();g,kp=map(max,zip(*(f.actual(u) for f in fields)))
            got=dict(metric=g,curvature=max(0.,.1*diameter*kp-1.),ball=0.,material_motion=0.,inner_diameter=0.,material_chord=0.)
            for kind,value,d in physical_rows:
                got[kind]=max(got[kind],float(value+d@flat))
            val=sum(weights[ind[key]]*v for key,v in got.items())
            dq=np.zeros(S.basis.count);dq[ids.ravel()]=unit*u.T.ravel()
            row=dict(kind=name,scale=alpha,score=float(val),metric=g,
                     actual_node_maximum_curvature_times_parent_radius=.1*diameter*kp,
                     estimates=got)
            rows.append(row);ranked.append((val,len(rows)-1,dq))
    ranked.sort(key=lambda z:z[0]);chosen=[];seen=[]
    # Retain distinct reconstructions as well as the lowest true nodal metric/curvature scores.
    representatives=[]
    for kind in ('physical mean','least mixed strain','orthogonal leading axes'):
        for item in ranked:
            if rows[item[1]]['kind'].startswith(kind) and np.max(abs(item[2]))>=1e-9:
                representatives.append(item);break
    ordered=ranked[:2]+representatives+ranked[2:]
    for _,i,dq in ordered:
        if np.max(abs(dq))<1e-9 or any(np.max(abs(dq-d))<1e-8 for d in seen):continue
        seen.append(dq);chosen.append((rows[i],dq))
        if len(chosen)>=cfg['true_candidates']:break
    return chosen,dict(selected=selected.tolist(),columns=ids.tolist(),selection_score=priority.tolist(),
        center=p0,history=history,mean=U.tolist(),positive_schur=Sres.tolist(),H=Hpos.tolist(),
        rounding_rank=r,thresholded_positive_trace=float(np.sum(ev[ev<=cfg['round_epsilon']])),
        finite_reconstructions=rows,requires_real_surface_replay=True,continuous_qualification=False)
