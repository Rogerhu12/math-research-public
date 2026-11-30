"""Fit local Cartesian position, tangent, and normal curvature on the actual six-accept R937 shape."""
from copy import copy
from pathlib import Path
import json
import numpy as np
from scipy.spatial import cKDTree
from r937_terminal_strip_as_six_physical_boundary_values import TerminalObserver,LEFT,HIGH
from r937_curvature_and_two_ordered_contact_derivatives import Cloud
from r937_exact_time_swept_active_and_stationary_partner_rows import Swept
from r937_continue_real_contact_and_fold_with_time_eliminated import checks,options,measure,strict
from r937_repair_the_actual_bvp_contact_and_curvature import costs,put
from r937_actual_fixed_target_and_whole_shell_principal_steps import target


ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
POWERS=((0,0,1.),(1,0,1.),(0,1,1.),(2,0,.5),(1,1,1.),(0,2,.5))
COEFF={}
for order in range(3):
    z=np.r_[[0.]*order,1.,0.,-3.,0.,3.,0.,-1.]
    for d in range(3):COEFF[order,d]=np.polynomial.polynomial.polyder(z,d)


def delta(a,b):
    return (a-b+np.pi)%(2*np.pi)-np.pi


def one_basis(t,p,chart):
    c,a,h,b=chart;x=(t-c)/h;y=delta(p,a)/b
    inside=(abs(x)<1)&(abs(y)<1)
    X=np.where(inside,x,0.);Y=np.where(inside,y,0.)
    fx={(o,d):np.polynomial.polynomial.polyval(X,k)/h**d for (o,d),k in COEFF.items()}
    fy={(o,d):np.polynomial.polynomial.polyval(Y,k)/b**d for (o,d),k in COEFF.items()}
    rows=[np.stack([w*fx[i,dt]*fy[j,dp] for i,j,w in POWERS],axis=-1) for dt,dp in ORDERS]
    return np.where(inside[...,None,None],np.stack(rows,axis=-2),0.)


class Local:
    def __init__(self,parent,centres):
        self.cap=parent;self.centres=centres;self.q=np.zeros((6*len(centres),3))
    def with_q(self,q):
        out=copy(self);out.q=np.asarray(q).reshape(self.q.shape);return out
    def basis(self,t,p):
        t,p=np.broadcast_arrays(t,p)
        return np.concatenate([one_basis(t,p,z) for z in self.centres],axis=-1)
    def add(self,t,p,y):
        t,p=np.broadcast_arrays(t,p);out=np.asarray(y,dtype=np.result_type(y,self.q)).copy()
        for i,(c,a,h,b) in enumerate(self.centres):
            mask=(abs(t-c)<h)&(abs(delta(p,a))<b)
            if mask.any():
                out[mask]+=one_basis(t[mask],p[mask],self.centres[i])@self.q[i*6:(i+1)*6]
        return out
    def field(self,t,p):return self.add(t,p,self.cap.field(t,p))


def eig(X):
    return np.linalg.eigh((X+X.swapaxes(1,2))/2)


class Dense:
    def __init__(self,labels,y,mapping,radius):
        self.t,self.p=labels;self.Y=y;self.r=radius
        self.c,self.m,self.D=mapping;self.P=y[:,0];self.T=y[:,1:3]
        p=np.cross(y[:,1],y[:,2]);self.area=np.linalg.norm(p,axis=1)
        if not np.isfinite(y).all() or self.area.min()<=1e-13:raise ArithmeticError('bad actual dense immersion')
        self.N=p/self.area[:,None]
        self.B=np.stack(((y[:,1]-self.c[:,None]*y[:,2])/self.m[:,None],y[:,2]/self.D[:,None]),axis=1)
        self.e,self.U=eig(self.B@self.B.swapaxes(1,2)-np.eye(2))
        self.L=np.linalg.cholesky(self.T@self.T.swapaxes(1,2))
        h=y[:,[3,4,4,5]].reshape(-1,2,2,3);ii=np.einsum('nijc,nc->nij',h,self.N)
        W=np.linalg.solve(self.L,ii);W=np.linalg.solve(self.L,W.swapaxes(1,2)).swapaxes(1,2)
        self.k,V=eig(W);self.v=np.linalg.solve(self.L.swapaxes(1,2),V)
        self.contacts=[]
        for side in (1,-1):
            rot=np.array([1.,1.,side]);dst=self.P*rot;tree=cKDTree(dst)
            for sign in (-1,1):
                _,jj=tree.query(self.P+sign*radius*self.N,k=2);ix=np.arange(len(dst))
                j=jj[ix,((side==1)&(jj[:,0]==ix)).astype(int)]
                d=dst[j]-self.P;d2=np.einsum('ni,ni->n',d,d)
                ok=d2>1.e-14
                vals=np.full(len(dst),-np.inf)
                vals[ok]=2*sign*radius*np.einsum('ni,ni->n',self.N[ok],d[ok])/d2[ok]-1.
                self.contacts.append((side,sign,j,vals))
        self.stats=dict(eta=float(abs(self.e).max()),rms=float(np.sqrt((self.e**2).mean())),
                        curvature=float(abs(self.k).max()*radius),ball_defect=float(max(max(z[3]) for z in self.contacts)),
                        min_area=float(self.area.min()))
        if not all(np.isfinite(list(self.stats.values()))):raise ArithmeticError('nonfinite measured spatial defect')


def charts(d):
    groups=[(np.max(abs(d.e),axis=1),7),(d.r*np.max(abs(d.k),axis=1),4)]
    cont=np.max(np.stack([z[3] for z in d.contacts]),axis=0)
    groups.append((cont,4))
    selected=[];fields=[]
    for values,count in groups:
        added=0
        for i in np.argsort(values)[::-1]:
            if not np.isfinite(values[i]):break
            t,p=d.t[i],d.p[i]
            h=min(.17/d.m[i],.95*(t-LEFT),.95*(HIGH-t),.14)
            a=min(1.20,.38/d.D[i])
            if h<1e-5 or any(abs(t-c)<.56*max(h,v) and abs(delta(p,k))<.60*max(a,b) for c,k,v,b in selected):continue
            selected.append((float(t),float(p),float(h),float(a)));fields.append(float(values[i]))
            added+=1
            if added==count:break
    if not selected:raise ValueError('all selected dense sites belong to the two hard collars')
    return selected,fields


def matrix(F,d,ids):
    a=F.basis(d.t[ids],d.p[ids])
    return (a[:,:,None,:,None]*np.eye(3)[None,None,:,None,:]).reshape(len(ids),6,3,F.q.size)


def selected(v,n):
    return np.argsort(v)[::-1][:min(len(v),n)]


def rows(F,d):
    rows=[];vals=abs(d.e).ravel();ii,jj=np.unravel_index(selected(vals,100),d.e.shape)
    # Supply directions from each sign separately, including compressed and expansive branches.
    ix=np.r_[ii,np.argsort(d.e[:,0])[:35],np.argsort(d.e[:,1])[-35:]]
    jx=np.r_[jj,np.zeros(min(35,len(d.e)),int),np.ones(min(35,len(d.e)),int)]
    D=matrix(F,d,ix);v=d.U[ix,:,jx];X=np.einsum('na,nai->ni',v,d.B[ix])
    a=v[:,0]/d.m[ix];b=v[:,1]/d.D[ix]-a*d.c[ix]
    dX=a[:,None,None]*D[:,1]+b[:,None,None]*D[:,2]
    rows.append(('gram',abs(d.e[ix,jx]),2*np.sign(d.e[ix,jx])[:,None]*np.einsum('ni,nic->nc',X,dX)))
    ix,jx=np.unravel_index(selected(abs(d.k).ravel(),100),d.k.shape)
    def dn(A,ids):
        rhs=-np.einsum('ni,naij->naj',d.N[ids],A[:,1:3])
        w=np.linalg.solve(d.L[ids].swapaxes(1,2),np.linalg.solve(d.L[ids],rhs))
        return np.einsum('nai,naj->nij',d.T[ids],w)
    A=matrix(F,d,ix);dkN=dn(A,ix);e=d.v[ix,:,jx];k=d.k[ix,jx]
    s=np.stack((e[:,0]**2,2*e[:,0]*e[:,1],e[:,1]**2),axis=-1)
    Z=np.einsum('na,nai->ni',s,d.Y[ix,3:]);dZ=np.einsum('na,naij->nij',s,A[:,3:])
    V=np.einsum('na,nai->ni',e,d.T[ix]);dV=np.einsum('na,naij->nij',e,A[:,1:3])
    J=np.einsum('ni,nij->nj',Z,dkN)+np.einsum('ni,nij->nj',d.N[ix],dZ)-2*k[:,None]*np.einsum('ni,nij->nj',V,dV)
    rows.append(('dense_curvature',d.r*abs(k)-1,d.r*np.sign(k)[:,None]*J))
    for side,sign,jj,vals in d.contacts:
        ids=selected(vals,45);ids=ids[np.isfinite(vals[ids])]
        if not len(ids):continue
        js=jj[ids];rot=np.array([1.,1.,side])
        A=matrix(F,d,ids);B=matrix(F,d,js);D=d.P[js]*rot-d.P[ids]
        d2=np.einsum('ni,ni->n',D,D);u=np.einsum('ni,ni->n',d.N[ids],D)
        de=B[:,0]*rot[None,:,None]-A[:,0]
        dv=np.einsum('ni,nij->nj',D,dn(A,ids))+np.einsum('ni,nij->nj',d.N[ids],de)
        dv-=2*(u/d2)[:,None]*np.einsum('ni,nij->nj',D,de)
        rows.append(('dense_signed_ball',vals[ids],(2*sign*d.r/d2)[:,None]*dv))
    return rows


def accept(s,t):
    return (s['eta']<t['eta'] and s['rms']<t['rms']
            and max(0.,s['curvature']-1)<=max(1.e-10,max(0.,t['curvature']-1)*(1+1.e-4))
            and max(0.,s['ball_defect'])<=max(1.e-9,max(0.,t['ball_defect'])*(1+1.e-4)))


def correct(field,labels,Y,out,anchor='six original wide steps',grids=((7,35),(9,47)),phases=7,allow_curvature_repair=False):
    out=Path(out);result=dict(steps=[],whole_fixed_metric_verified=False,complete=False)
    t,p=map(np.array,zip(*[(float(a),2*np.pi*float(b)) for a,b in labels],strict=True))
    # The true eight-angle frozen tensor is evaluated at each original radius.
    ut,ix=np.unique(t,return_inverse=True);mapping=tuple(z[ix] for z in target(ut,np.zeros(3)))
    g=[TerminalObserver(n,m,bool(j),field.end) for j,(n,m) in enumerate(grids)]
    phase=np.linspace(0.,np.pi,phases)
    # Determine the full-time radius on the original complete marked physical site clouds.
    prior=field.registered
    prior.w=field.end.w
    rad=max(np.sqrt(29097./4000000.),*(Swept(Cloud(z,prior,0.)).tau for z in g))
    d=Dense((t,p),Y,mapping,rad);parent_six=Y
    def defect(s):return max(0.,s['curvature']-1.,s['ball_defect'])
    def repair(new,old):
        d=defect(old)
        return bool(allow_curvature_repair and d>1e-4 and defect(new)<d-min(.01,.10*d) and
                    new['eta']<=old['eta']+.004 and new['rms']<=old['rms']+.001)
    for it in range(3):
        centres,weights=charts(d);F=Local(prior,centres);F.w=field.end.w
        before,sweep=measure(F,g,phase)
        r=dict(iteration=it,centers=centres,rank_scores=weights,dense_before=d.stats,
               full_before=costs(before),selected_trial=None,trials=[])
        result['steps'].append(r);put(out/'local-steps.json',result)
        groups=rows(F,d)
        for i,grid in enumerate(g):
            for beta in (0.,np.pi/2,np.pi):
                c=Cloud(grid,F,beta);local=c.rows(26);groups.extend(local)
                if beta==0:groups.extend(Swept(c).rows(26))
                if i==1 and beta==np.pi/2:
                    r['genuine_signed_jets']=[checks(grid,F,beta,c,local,seed) for seed in (252749,371659)]
                    if not all(s['passed'] for s in r['genuine_signed_jets']):raise ArithmeticError('failed signed local jet columns')
        steps,r['linear']=options(groups,F.q.size,.0025)
        best=None;best_dense=None;best_state=None
        for tag,step in steps:
            for scale in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                x=F.with_q(F.q+scale*step.reshape(F.q.shape));extra=x.add(t,p,parent_six)
                rec=dict(weight=tag,scale=scale,accepted=False)
                try:fresh=Dense((t,p),extra,mapping,rad)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                    rec['error']=str(e);r['trials'].append(rec);continue
                rec['dense']=fresh.stats;r['trials'].append(rec)
                if not accept(fresh.stats,d.stats) and not repair(fresh.stats,d.stats):continue
                a,b=measure(x,g,phase);rec['full']=costs(a);rec['swept']=[dict(k=z['k'],D=z['D'],ball=z['ball']) for z in b]
                new_radius=max(np.sqrt(29097./4000000.),*(z['tau'] for z in b))
                fresh=Dense((t,p),extra,mapping,new_radius);rec['new_radius_dense']=fresh.stats
                standard=accept(fresh.stats,d.stats) and strict(a,before,b,sweep)
                recovered=repair(fresh.stats,d.stats) and all(
                    z['eta']<=old['eta']+.004 and z['rms']<=old['rms']+.001 and
                    z['k']<=max(1.+1e-10,old['k']) and z['ball']>=min(-1e-10,old['ball'])
                    for z,old in zip(a,before,strict=True))
                recovered=recovered and all(z['k']<=max(1.+1e-10,old['k']) and
                    z['ball']>=min(-1e-10,old['ball']) for z,old in zip(b,sweep,strict=True))
                score=(defect(fresh.stats),fresh.stats['eta']) if repair(fresh.stats,d.stats) else (defect(d.stats),fresh.stats['eta'])
                if (standard or recovered) and (best is None or score<best):
                    best=score;best_state=x;best_dense=fresh
                    r['selected_trial']=[tag,scale,'all_metric_and_geometry' if standard else 'geometry_repair'];rec['accepted']=True
        put(out/'local-steps.json',result)
        if best_state is None:break
        prior=best_state;prior.w=field.end.w;d=best_dense;parent_six=d.Y;rad=d.r
        np.savez(out/('actual-local-step-'+str(it)+'.npz'),q=prior.q,centres=np.asarray(centres),anchor=anchor)
    result.update(complete=True,final_dense=d.stats,full_radius_for_dense_cuts=rad,
                  trace='all accepted charts compose additively in iteration order on '+anchor)
    put(out/'local-steps.json',result)
    print(json.dumps(dict(accepted=[s['selected_trial'] for s in result['steps']],final=d.stats,
        complete=True,whole_metric=False),separators=(',',':')),flush=True)
