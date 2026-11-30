"""Fixed-label metric and contact rows, intrinsic curvature rows, and a projected full-space physical step."""
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import lsmr
from r935_whole_core_sparse_cartesian_spline_differential import component_columns
from r935_all_cartesian_derivatives_of_the_finite_ring_projection import (
    ProjectorColumns,prepare,variations,curvature_column,base_states)
from r935_ordered_ball_and_reference_diameter_convex_cuts import Phase,diameter_pair
from r935_bounded_signed_contact_rows_and_close_material_pairs import C,contact_model
from r935_actual_whole_image_witness_and_signed_restoration_columns import hold_model


class Constraints:
    def __init__(self,W,grids,basis,physical,lv):
        self.W=W;self.points={};self.values=[];self.triples=[];self.cache={};self.diameters=[];self.dterms=[]
        self.diameter_pairs=[];self.hold=[];self.contacts=[]
        def phase(i,b):
            key=(i,float(b))
            if key not in self.cache:self.cache[key]=Phase(W,grids[i],b)
            return self.cache[key]
        for i,g in enumerate(grids):
            P=phase(i,0.);D,pair=diameter_pair(P.base[:,0]);u,v=pair
            direction=(P.base[u,0]-P.base[v,0])/D
            self.diameters.append(D);self.dterms.append([(P,u,0,direction),(P,v,0,-direction)])
            self.diameter_pairs.append([int(u),int(v)])
        for terms in self.dterms:self.append(terms,0.)
        _,rh,eh=hold_model(W,grids,basis,physical)
        for h,event in zip(rh,eh,strict=True):
            i=next(k for k,g in enumerate(grids) if g.observer.id==event['grid'])
            P=phase(i,event['source_phase']);T=phase(i,event['target_phase']);a=event['source'];ids=event['face']
            w=np.asarray(event['weights']);n=(P.base[a,0]-w@T.base[ids,0])/event['distance']
            terms=[(P,a,0,-n)]+[(T,b,0,k*n) for b,k in zip(ids,w,strict=True)]
            terms.extend(self.diameter(i,.30));self.append(terms,h)
            self.hold.append(dict(grid=i,**{k:v for k,v in event.items() if k!='grid'}))
        _,_,details=contact_model(W,grids,basis,lv['pairs_per_sign'],lv['contact_band'])
        for entry in details:
            if not entry['sources']:continue
            i=next(k for k,g in enumerate(grids) if g.observer.id==entry['grid'])
            P=phase(i,entry['beta']);sg=entry['sign'];tau=.03*self.diameters[i]
            for a,b in zip(entry['sources'],entry['targets'],strict=True):
                t=P.base[a,1:3];N=np.cross(t[0],t[1]);N/=np.linalg.norm(N)
                d=P.base[b,0]-P.base[a,0];dd=d@d;nd=N@d;den=dd+C*tau*tau
                r=(2*sg*tau*nd-dd)/den;h=(2*sg*tau*N-2*(1+r)*d)/den
                cov=np.linalg.solve(t@t.T,t@d)
                terms=[(P,b,0,h),(P,a,0,-h),(P,a,1,-2*sg*tau*cov[0]*N/den),
                       (P,a,2,-2*sg*tau*cov[1]*N/den)]
                terms+=self.diameter(i,.06*(sg*nd-r*C*tau)/den)
                self.append(terms,max(0.,r+.12*dd/den))
                self.contacts.append(dict(grid=i,beta=P.beta,sign=sg,source=int(a),target=int(b)))
        keys=list(self.points)
        pp=np.asarray(keys) if keys else np.empty((0,2))
        self.state=prepare(W,pp[:,0],pp[:,1]) if keys else None
        if self.triples:
            row,col,data=zip(*self.triples,strict=True)
            self.weights=sp.coo_matrix((data,(row,col)),shape=(len(self.values),9*len(keys))).tocsr()
        else:self.weights=sp.csr_matrix((len(self.values),9*len(keys)))
        self.r=np.asarray(self.values);self.cache.clear()

    def diameter(self,i,multiple):
        return [(f,k,s,multiple*w) for f,k,s,w in self.dterms[i]]
    def append(self,terms,value):
        i=len(self.values);self.values.append(float(value))
        for P,index,slot,wt in terms:
            if P.iy[index]<0:continue
            key=(float(P.y[P.iy[index]]),float(P.p[P.ip[index]]+P.beta))
            k=self.points.setdefault(key,len(self.points))
            x,y,z=wt;c,s=np.cos(P.beta),np.sin(P.beta)
            for j,v in enumerate((c*x-s*y,s*x+c*y,z*P.sign[index])):
                if v:self.triples.append((i,9*k+3*slot+j,float(v)))


def part(s,ix):
    return {k:(v[ix] if k not in ('ik','shape','geometry','g') else v) for k,v in s.items()}


def support(s,table,basis,idx):
    flags=np.zeros(len(table[0].x)-1,bool)
    for a in table:flags|=np.any(a.c!=0,axis=tuple(k for k in range(a.c.ndim) if k!=1))
    y=s['y'];t=basis.radial.t
    cell=np.clip(np.searchsorted(table[0].x,y,side='right')-1,0,len(flags)-1)
    return (flags[cell]|((y>=t[idx+3])&(y<=t[idx+7])))


def row_builder(state,D,lv):
    g=state['g'];C0=g.B@g.B.swapaxes(1,2);h=C0.copy();h-=np.eye(2)
    residual=np.stack((h[:,0,0],np.sqrt(2.)*h[:,0,1],h[:,1,1]),axis=1)
    weights=np.sqrt((g.radial_weights[:,None]*g.angular_weights[None,:]).ravel())
    err=np.max(abs(np.linalg.eigvalsh(h)),axis=1)
    weights*=np.sqrt(.12+(err/max(.01,err.max()))**lv['peak_exponent'])
    K=state['geometry'][0];tau=.03*D;sel=np.abs(tau*K)>lv['curvature_on']
    curv=np.sign(K)*np.maximum(0.,abs(tau*K)-lv['curvature_goal'])
    return dict(weights=weights,residual=residual,selected=sel,curv=curv,tau=tau,
                grid=g,r=(weights[:,None]*residual).ravel(),ids=np.flatnonzero(sel.ravel()))


def sparse_at(rows,values,nrow,ncol):
    if not rows:return sp.csr_matrix((nrow,ncol))
    rr=np.concatenate(rows);vv=np.concatenate(values)
    m=sp.coo_matrix((vv.ravel(),(np.repeat(rr,ncol),np.tile(np.arange(ncol),len(rr)))),shape=(nrow,ncol)).tocsr()
    m.eliminate_zeros();return m


def assembly(W,basis,grids,physical,lv):
    jac=ProjectorColumns(W,basis);states=base_states(W,grids)
    extra=Constraints(W,grids,basis,physical,lv)
    plans=[row_builder(s,D,lv) for s,D in zip(states,extra.diameters,strict=True)]
    count=basis.count;order=int(lv['block_rows']);pieces=[[],[],[]]
    for axis in range(3):
        for idx in range(basis.radial_count):
            table=jac.block(idx,axis);M=[];K=[]
            if extra.state is not None:
                sx=extra.state;ii=np.flatnonzero(support(sx,table,basis,idx));z=np.zeros((len(sx['y']),3,3,count))
                for start in range(0,len(ii),order):
                    ix=ii[start:start+order]
                    z[ix]=variations(W,basis,part(sx,ix),idx,axis,table)[0]
                vv=extra.weights@z.reshape(-1,count)
            else:vv=np.zeros((len(extra.values),count))
            for nr,(s,data) in enumerate(zip(states,plans,strict=True)):
                y=s['y'];alive=np.flatnonzero(support(s,table,basis,idx));g=data['grid']
                rr=[];rv=[];kr=[];kv=[]
                for start in range(0,len(alive),order):
                    ii=alive[start:start+order]
                    dz,dy,raw_gram=variations(W,basis,part(s,ii),idx,axis,table,True)
                    clocks=np.asarray([g.L[ii,0,0],g.L[ii,1,1]]).T[:,:,None,None]
                    for kind,tang in enumerate((dz[:,1:3],raw_gram)):
                        cross=np.einsum('nic,njck->nijk',g.B[ii],tang/clocks)
                        rv.append((data['weights'][ii,None,None]*np.stack((2*cross[:,0,0],
                            np.sqrt(2.)*(cross[:,0,1]+cross[:,1,0]),2*cross[:,1,1]),axis=1)).reshape(-1,count))
                        rr.append((kind*3*len(y)+3*ii[:,None]+np.arange(3)).ravel())
                    for eig in (0,1):
                        mask=data['selected'][ii,eig];live=ii[mask]
                        if not live.size:continue
                        gg=tuple(v[live] for v in s['geometry'])
                        col=curvature_column(part(s,live),gg,dy[mask],eig)
                        kr.append(live*2+eig);kv.append(data['tau']*col)
                M.append(sparse_at(rr,rv,6*len(y),count))
                signed=sparse_at(kr,kv,2*len(y),count)[data['ids']]
                lam=s['geometry'][0].ravel()[data['ids']]
                K.append(signed+sp.csr_matrix((.03*lam)[:,None]*vv[nr]))
            for parts,item in zip(pieces,(sp.vstack(M),sp.vstack(K),sp.csr_matrix(vv[len(grids):])),strict=True):
                parts.append(item)
    mats=[sp.hstack(q,format='csr') for q in pieces]
    vec=[np.concatenate([np.tile(d['r'],2) for d in plans]),np.concatenate([d['curv'].ravel()[d['ids']] for d in plans]),
         extra.r[len(grids):]]
    return mats,vec,dict(diameter_pairs=extra.diameter_pairs,hold=extra.hold,contact=extra.contacts,
                         curved_nodes=[d['ids'].tolist() for d in plans],fixed_raw_angles=[s['theta'] for s in states],
                         weights=[d['weights'] for d in plans],raw_directions=[s['geometry'][1] for s in states],
                         curvature_products=np.concatenate([d['tau']*s['geometry'][0].ravel()[d['ids']]
                             for s,d in zip(states,plans,strict=True)]),
                         curvature_signs=np.concatenate([np.sign(s['geometry'][0].ravel()[d['ids']])
                             for s,d in zip(states,plans,strict=True)]))


def soft_projector_gauge(W,basis,angular_count):
    """Choose representatives for the ideal projector kernel. No coefficient is removed."""
    mid=(basis.breaks[:-1]+basis.breaks[1:])/2
    if W.settings.get('exact_flat'):
        from r935_actual_broad_shoulder_and_shared_closed_material import B
        mid=mid[mid<B]
    theta=np.arange(angular_count)*2*np.pi/angular_count
    y,p=np.broadcast_arrays(mid[:,None],theta[None,:])
    jets=W.parent.orbit(y,p,0.)['six']
    speed=np.linalg.norm(jets[...,2,:],axis=2)
    if not np.isfinite(speed).all() or np.any(speed<=0.):
        raise ArithmeticError('invalid ring speed for soft column conditioning')
    unit=jets[...,2,:]/speed[...,None]
    offset=jets[...,0,:]-W.tables['centroid'](mid)[:,None,:]
    coef=np.sum(unit*offset,axis=2)/speed
    normal=offset-coef[...,None]*jets[...,2,:]
    den=np.sum(speed*np.sum(normal*normal,axis=2),axis=1)
    if not np.isfinite(den).all() or np.any(den<=0.):
        raise ArithmeticError('no transverse dilatation norm for soft column conditioning')
    values=basis.matrices(y,p)[0]
    f=component_columns((values,),((unit/speed[...,None]).reshape(-1,3),))
    scale_at=component_columns((values,),((speed[...,None]*normal/den[:,None,None]).reshape(-1,3),))
    rows=np.repeat(np.arange(len(mid)),angular_count)
    aggregate=sp.csr_matrix((np.ones(len(rows)),(rows,np.arange(len(rows)))),shape=(len(mid),len(rows)))
    scale=aggregate@scale_at
    f=(f-sp.diags(coef.ravel())@scale[rows]).tocsr()
    # A uniform angular displacement, including its real action at theta=0, is left free.
    f=f-f[rows*angular_count]
    R=sp.vstack((W.scale*scale,W.angle*f/np.sqrt(angular_count)),format='csr')
    return R,dict(radial_samples=len(mid),angular_samples=angular_count,rows=R.shape[0],
                  minimum_transverse_norm=float(den.min()),preserves_constant_angular_shift=True)


def finite_directions(mats,res,basis,lv,W):
    # A radial/periodic smoothness cost balances angular dense projection rows with physical cuts.
    j=np.arange(basis.size).reshape(basis.radial_count,basis.count)
    I=sp.eye(basis.size,format='csr')
    angular=(I[np.roll(j,1,1).ravel()]-2*I+I[np.roll(j,-1,1).ravel()])*basis.count**2/(2*np.pi)**2
    rad=basis.radial(np.linspace(0,1,2*basis.radial_count+7),nu=2)
    bend=sp.vstack((angular,sp.kron(sp.csr_matrix(rad),sp.eye(basis.count,format='csr'))),format='csr')
    bend=sp.block_diag([bend]*3,format='csr')
    blocks=[*mats,bend];norms=[max(1.,np.sqrt(a.shape[0])) for a in blocks];result=[]
    settings=lv['soft_gauge']
    branches=[(w,0.) for w in lv['operator_weights']]
    try:
        S,summary=soft_projector_gauge(W,basis,settings['angles'])
    except (ArithmeticError,ValueError) as exc:
        S=None;summary=dict(error=str(exc))
    if S is not None:branches.append((lv['operator_weights'][0],settings['weight']))
    for w,weight in branches:
        A=sp.vstack([a*k/n for a,k,n in zip(blocks,w,norms,strict=True)],format='csr')
        b=-np.concatenate([*[(k/n)*v for k,n,v in zip(w[:3],norms[:3],res,strict=True)],np.zeros(bend.shape[0])])
        if weight:
            A=sp.vstack((A,S*weight/np.sqrt(summary['radial_samples'])),format='csr')
            b=np.r_[b,np.zeros(S.shape[0])]
        inv=1/np.maximum(np.sqrt(A.multiply(A).sum(axis=0)).A1,lv['column_floor'])
        ans=lsmr(A.multiply(inv),b,atol=lv['linear_tol'],btol=lv['linear_tol'],damp=lv['ridge'],maxiter=lv['lsmr_steps'])
        co=(inv*ans[0]).reshape(3,basis.size).T
        co*=min(1.,lv['trust']/max(1e-13,np.max(np.linalg.norm(co,axis=1))))
        result.append((co,dict(weights=w,rows=list(A.shape),iterations=int(ans[2]),residual=float(ans[3]),
                               conditioning_weight=weight,soft_gauge=summary)))
    return result
