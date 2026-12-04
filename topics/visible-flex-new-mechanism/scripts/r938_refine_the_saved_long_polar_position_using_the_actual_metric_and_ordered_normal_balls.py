"""Optimize one restored polar position against its measured metric, curvature and ordered normal balls."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import (
    AxisTraces,Axes,Field,ORD,TAU,archive,axis_gate,measures,norm,recover_world,refine_small_endpoint_error)
from r938_fit_a_whole_regular_positive_core_and_free_transition_to_the_registered_relief_shoulder import (
    plain,sha,phase,both_sides)


def positive_spectra(X,p):
    W,T,U,acc,mix,uu=X
    p=p[:,None,None]
    tangent=np.stack((T,U/p),axis=-2);I=tangent@tangent.swapaxes(-2,-1)
    V=np.cross(U,T);ar=norm(V);N=V/np.maximum(ar,1e-16)[...,None]
    S=np.stack((acc,mix/p,uu/(p*p)),axis=-2);II=np.einsum('...dc,...c->...d',S,N)
    mat=np.stack((II[...,0],II[...,1],II[...,1],II[...,2]),axis=-1).reshape(I.shape)
    eig,P=np.linalg.eigh(I)
    if np.min(eig)<=1e-10:raise ValueError('The finite Cartesian field has a singular sampled tangent')
    inv=np.linalg.inv(np.linalg.cholesky(I))
    k,Z=np.linalg.eigh(inv@mat@inv.swapaxes(-2,-1))
    return dict(I=I,N=N,area=ar,k=k,eig=eig,P=P,V=inv.swapaxes(-2,-1)@Z,tangent=tangent,S=S)


def active_counts(v,count):
    v=np.asarray(v).ravel()
    if len(v)<=count:return np.arange(len(v))
    return np.argpartition(v,-count)[-count:]


class Layout:
    def __init__(self,field,r,u,cfg):
        self.f=field;self.g=field.g;self.r=np.asarray(r);self.u=np.asarray(u)
        self.p=self.g.geometry(self.r)[0];self.s=field.sh.s[-1]+self.g.arclength([1.])[0]-self.g.arclength(self.r)
        self.base=field.base(self.r,self.u);self.fac=field.factors(self.r,self.u)
        self.radius=cfg['tube_radius'];self.bound=cfg['origin_bound'];self.count=cfg['active_count']
        self.nr=len(r);self.nu=len(u);self.size=self.nr*self.nu
        self.dr=cfg['pair_radial_stride'];self.du=cfg['pair_angular_stride']
        self.pids=(np.arange(0,self.nr,self.dr)[:,None]*self.nu+np.arange(0,self.nu,self.du)[None]).ravel()
        sh=field.sh
        si=np.unique(np.r_[np.linspace(0,len(sh.s)-1,cfg['optimization_shoulder_rings'],dtype=int),len(sh.s)-1])
        a=self.u[::self.du];Z=sh.original_rings(si,a)
        sN=np.cross(Z[2],Z[1]);sN/=norm(sN)[...,None]
        self.fixed_X=Z[0].reshape(-1,3);self.fixed_N=sN.reshape(-1,3)
        self.fixed_s=np.repeat(sh.s[si],len(a));self.fixed_u=np.tile(a,len(si))
        self.pid=self.pids[self.r[self.pids//self.nu]<1.-1e-12]
        if min(self.r)<=0:raise ValueError('The polar center uses its Cartesian chart')

    def values(self,z):
        X=self.f.apply(self.base,self.fac,z)
        G=positive_spectra(X,self.p)
        spatial=(np.max(G['eig'],axis=-1)-1,1-np.min(G['eig'],axis=-1),
                 self.radius*G['k'][...,1]-1,-self.radius*G['k'][...,0]-1,
                 norm(X[0])/self.bound-1)
        return X,G,spatial

    def gradients(self,ids):
        ids=np.asarray(ids);ir,iu=ids//self.nu,ids%self.nu
        R,A=self.fac
        # Each coordinate uses only its own free coefficients. Store six scalar blocks, three coordinates.
        return [[(R[i][ir,:,None]*A[d][j][:,iu].T[:,None,:]).reshape(len(ids),-1)
                 for d in range(3)] for i,j in ORD]

    def row(self,ids,weights):
        J=self.gradients(ids)
        return np.concatenate([sum(weights[k,:,dim,None]*J[k][dim] for k in range(6))
                               for dim in range(3)],axis=1)

    def shape_row(self,kind,flat,X,G):
        ir,iu=flat//self.nu,flat%self.nu;p=self.p[ir,None]
        weights=np.zeros((6,len(flat),3))
        if kind==4:
            W=X[0,ir,iu];weights[0]=W/(self.bound*norm(W)[:,None])
            return self.row(flat,weights)
        is_gram=kind<2
        a=(G['P'] if is_gram else G['V'])[ir,iu,:,(1,0,1,0)[kind]]
        U=X[2,ir,iu];T=X[1,ir,iu];t=a[:,0,None];u=a[:,1,None]/p
        phys=t*T+u*U
        if is_gram:
            factor=2*(1 if kind==0 else -1)
            weights[1]=factor*t*phys;weights[2]=factor*u*phys
        else:
            k=G['k'][ir,iu,(1,0)[kind-2],None]
            N=G['N'][ir,iu]
            hw=t*t*X[3,ir,iu]+2*t*u*X[4,ir,iu]+u*u*X[5,ir,iu]
            V=(hw-(hw*N).sum(axis=1)[:,None]*N)/G['area'][ir,iu,None]
            # N=U cross T / |U cross T|. Generalized eigenvalue also varies through I.
            weights[1]=np.cross(V,U)-2*k*t*phys
            weights[2]=np.cross(T,V)-2*k*u*phys
            weights[3]=t*t*N;weights[4]=2*t*u*N;weights[5]=u*u*N
            weights*=self.radius*(1 if kind==2 else -1)
        return self.row(flat,weights)

    def cloud(self,X,G):
        id=self.pid;i,j=id//self.nu,id%self.nu
        x=np.concatenate((X[0,i,j],self.fixed_X,[[0,0,self.f.height]]))
        n=np.concatenate((G['N'][i,j],self.fixed_N,[[0,0,1]]))
        s=np.r_[self.s[i],self.fixed_s,self.f.sh.s[-1]+self.g.arclength([1.])[0]]
        u=np.r_[self.u[j],self.fixed_u,0.]
        xy=np.r_[id,np.full(len(x)-len(id),-1,int)]
        pos=s>0;flip=np.array([1.,1.,-1.])
        return (np.r_[x,x[pos]*flip],np.r_[n,n[pos]*flip],np.r_[s,-s[pos]],np.r_[u,u[pos]],
                np.r_[xy,xy[pos]],np.r_[np.ones_like(x),np.tile(flip,(pos.sum(),1))])

    def ball_rows(self,X,G,jac,fixed_pairs=None):
        P,N,s,u,ids,flip=self.cloud(X,G)
        tree=cKDTree(P);A=np.arange(len(P))
        hits=[]
        for center in (P,P+self.radius*N,P-self.radius*N):
            _,J=tree.query(center,k=min(8,len(P)),workers=1)
            ii=np.broadcast_to(A[:,None],J.shape).ravel();jj=J.ravel()
            hits.extend((np.column_stack((ii,jj)),np.column_stack((jj,ii))))
        pairs=np.unique(np.concatenate(hits),axis=0)
        pairs=pairs[(pairs[:,0]!=pairs[:,1])&np.any(ids[pairs]>=0,axis=1)]
        if fixed_pairs is not None:pairs=fixed_pairs
        i,j=pairs.T;D=P[j]-P[i];l2=np.sum(D*D,axis=1)
        dup=int(np.count_nonzero(l2<=1e-24));ok=l2>1e-24
        i,j,D,l2=i[ok],j[ok],D[ok],l2[ok]
        dot=np.sum(D*N[i],axis=1);ratio=2*self.radius*abs(dot)/l2
        if fixed_pairs is not None:return ratio-1
        hot=active_counts(ratio,self.count)
        top=int(np.argmax(ratio))
        read=dict(excess=ratio[top]-1,labels=[s[i[top]],u[i[top]],s[j[top]],u[j[top]]],
                  duplicate_distinct=dup,candidate_orders=len(i))
        if not jac:return read,None,None
        i=i[hot];j=j[hot];D=D[hot];l2=l2[hot,None];dot=dot[hot,None]
        a=2*self.radius*np.sign(dot)/l2
        chord=a*N[i]-(2*ratio[hot,None]/l2)*D
        weights=np.zeros((6,len(i),3));rows=np.zeros((len(i),self.f.n))
        for side,index in ((1,j),(-1,i)):
            ok=ids[index]>=0
            if not np.any(ok):continue
            idx=ids[index[ok]];sg=flip[index[ok]]
            weights.fill(0.);weights[0,ok]=side*chord[ok]*sg
            if side==-1:
                ir,iu=idx//self.nu,idx%self.nu;normal=G['N'][ir,iu]
                h=(a[ok]*D[ok])*sg
                h=(h-(h*normal).sum(axis=-1)[:,None]*normal)/G['area'][ir,iu,None]
                weights[1,ok]=np.cross(h,X[2,ir,iu]);weights[2,ok]=np.cross(X[1,ir,iu],h)
            rows[ok]+=self.row(idx,weights[:,ok])
        read['derivative_pairs']=np.column_stack((i,j)).tolist()
        return read,ratio[hot]-1,rows

    def assess(self,z,jac=False):
        X,G,v=self.values(z);rows=[];vs=[];read={}
        for i,key in enumerate(('metric_upper','metric_lower','positive_curvature','negative_curvature','enclosing_radius')):
            obs=v[i].ravel();j=int(np.argmax(obs))
            read[key]=dict(excess=obs[j],r=self.r[j//self.nu],u=self.u[j%self.nu])
            if jac:
                ix=active_counts(obs,self.count);vs.append(obs[ix]);rows.append(self.shape_row(i,ix,X,G))
        read['normal_balls'],b,A=self.ball_rows(X,G,jac)
        if jac:vs.append(b);rows.append(A)
        read['normal_balls'].pop('derivative_pairs',None)
        vals=np.maximum([q['excess'] for q in read.values()],0.)
        grade=float(max(vals)+.10*np.linalg.norm(vals))
        if read['normal_balls']['duplicate_distinct']:grade+=10.
        return grade,read,(np.concatenate(vs),np.vstack(rows)) if jac else None


def reports(field,z,cfg,out,name):
    w=field.w;ans=[]
    for k,(nr,nu) in enumerate(cfg['final_layouts']):
        r=np.unique(np.r_[np.linspace(.0006,1,nr),np.sqrt(w.g.cut),1-w.width,w.r[1::3],
                           .00012,.00032,.999,.9995,.9999])
        u=TAU*(np.arange(nu)+(.21,.47)[k])/nu
        p=w.g.geometry(r)[0];s=w.sh.s[-1]+w.g.arclength([1.])[0]-w.g.arclength(r)
        Z=field.jets(r,u,z);rep,G,N,ks=measures(Z,p,s,u)
        axis_u=np.array([0.,np.pi/2]);ax=field.jets(r,axis_u,z)
        axisrep=measures(ax,p,s,axis_u)[0]
        L=w.sh.left(u);tr=np.stack([L[i,j] for i,j in ORD])
        if field.traces is not None:
            axis=Axes(w.g,w.sh,cfg,cfg['axis_reference_nodes']+512)
            dat=axis.read(field.traces.closed_parameters);er=np.eye(3)[:2]
            def interp(tab):return np.stack([np.interp(r,axis.r,tab[:,j]) for j in range(2)],axis=-1)
            th=interp(dat['theta']);ar=interp(dat['radial']);zz=w.height-interp(dat['drop'])
            expx=ar[...,None]*er;expx[:,:,2]+=zz
            T=np.cos(th)[...,None]*er-np.sin(th)[...,None]*[0.,0.,1.]
            Nin=-np.sin(th)[...,None]*er-np.cos(th)[...,None]*[0.,0.,1.]
            nn=interp(dat['n']);ell=interp(dat['ell']);v=w.g.geometry(r)[1]
            e=np.array([[0.,1.,0.],[-1.,0.,0.]])
            # In the preexisting shoulder-to-pole material s, T is the negative of the pole-outward direction.
            expected=np.stack((expx,-T,np.broadcast_to(p[:,None,None]*e,T.shape),nn[...,None]*Nin,
                               -v[:,None,None]*e,-(p*v)[:,None,None]*T+p[:,None,None]**2*ell[...,None]*Nin))
            axisrep['six_vs_independent_registered_curves']=np.max(norm(ax-expected),axis=(1,2))
        rep.update(axes=axisrep,six_rim_error=np.max(norm(Z[:,-1]-tr),axis=-1),
                   phase=phase(G,u,s),world=archive(out,name+'-layout-'+str(k),r=r,u=u,s=s,xyz=Z[0],gram=G,principal=ks))
        ans.append(rep)
    rr=np.unique(np.r_[np.linspace(.015,1,cfg['pair_rings']),np.sqrt(w.g.cut),1-w.width])
    ap=TAU*np.arange(cfg['pair_angles'])/cfg['pair_angles']
    sr=np.unique(np.r_[np.linspace(0,len(w.sh.s)-1,cfg['shoulder_pair_rings'],dtype=int),len(w.sh.s)-1])
    X=np.concatenate((w.sh.original_rings(sr,ap),field.jets(rr[:-1],ap,z)),axis=1)
    pp=np.r_[w.sh.clock[sr,0],w.g.geometry(rr[:-1])[0]]
    ss=np.r_[w.sh.s[sr],w.sh.s[-1]+w.g.arclength([1.])[0]-w.g.arclength(rr[:-1])]
    _,GG,NN,_=measures(X,pp,ss,ap)
    balls=both_sides(X[0],NN,ss,ap,w.height,w.sh.s[-1]+w.g.arclength([1.])[0])
    rr0=field.base(np.array([0.]),np.array([0.,np.pi/4,np.pi/2]))
    # Here Xss (at 0) is the Cartesian radial second derivative in physical length.
    h=rr0[3,0,:,2];xy=h[1]-(h[0]+h[2])/2
    pole=dict(height=w.height,principal=np.linalg.eigvalsh([[h[0],xy],[xy,h[2]]]),
              duplicate_point_spread=np.max(norm(rr0[0,0]-[0,0,w.height])),
              actual_polar_Gauss=h[0]*h[2]-xy**2,reference_K=float(w.g.geometry(np.array([0.]))[2][0]))
    return dict(independent=ans,all_piece_ordered_balls=balls,all_piece_phase=phase(GG,ap,ss),pole=pole)


def solve_family(field,cfg,out,name,doc,save):
    grids=[]
    for i,(nr,nu) in enumerate(cfg['solve_layouts']):
        r=np.unique(np.r_[np.linspace(.0012,1,nr),np.sqrt(field.g.cut),1-field.w.width,.998,.9997])
        u=TAU*(np.arange(nu)+(0.,.39)[i])/nu;grids.append(Layout(field,r,u,cfg))
    z=np.zeros(field.n);rec=dict(steps=[],space_dimension=field.n)
    doc['families'][name]=rec
    if field.polar is not None:
        p=field.polar
        rec['compatible_pole_change']=dict(parent_Cartesian_height_Hessian=p.old,corrected=p.new,
             before_determinant=np.linalg.det(p.old),after_determinant=np.linalg.det(p.new),target_K=p.K,
             support_end=.36,exact_quadratic_to=.09,angular_coefficients=p.c)
    rec['initial_held']=reports(field,z,cfg,out,name+'-initial');save()
    accepted=0
    for i,trust in enumerate(cfg['trust_sequence']):
        scored=[g.assess(z,True) for g in grids]
        v=np.concatenate([c[2][0] for c in scored]);J=np.vstack([c[2][1] for c in scored])
        old=max(q[0] for q in scored)
        scale=np.maximum(np.max(abs(J),axis=0),1.)
        if i==0:
            direction=np.cos(np.arange(field.n)*.77)/scale;test=2e-7
            # Every derivative at fixed labels: two tangent rows, two principal rows and radius.
            X,G,arr=grids[0].values(z)
            vp=grids[0].values(z+test*direction)[2];vm=grids[0].values(z-test*direction)[2]
            checks=[]
            for h in range(5):
                ids=np.unique(np.linspace(0,grids[0].size-1,41,dtype=int))
                exact=grids[0].shape_row(h,ids,X,G)@direction
                fd=((vp[h]-vm[h])/(2*test)).ravel()[ids]
                checks.append(np.max(abs(fd-exact)))
            obs,fun,Jb=grids[0].ball_rows(X,G,True)
            pairids=np.asarray(obs['derivative_pairs'])
            xp,gp,_=grids[0].values(z+test*direction);xm,gm,_=grids[0].values(z-test*direction)
            fdp=(grids[0].ball_rows(xp,gp,False,pairids)-grids[0].ball_rows(xm,gm,False,pairids))/(2*test)
            checks.append(np.max(abs(fdp-Jb@direction)))
            rec['nonlinear_centered_derivative_max_errors']=checks
        # Normalize the column scales so one trust bound controls their maximum linear effect.
        n=len(z);nrows=len(v)
        A=np.c_[J/scale,-np.ones(nrows)]
        bounds=[(-min(trust*scale[j],cfg['maximum_linear_effect']),min(trust*scale[j],cfg['maximum_linear_effect'])) for j in range(n)]+[(0.,None)]
        lp=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=-v,bounds=bounds,method='highs')
        entry=dict(i=i,linear_success=bool(lp.success),rows=nrows,before=old,trial=[])
        rec['steps'].append(entry);save()
        if not lp.success:continue
        dz=lp.x[:-1]/scale;entry['linear_objective']=lp.fun
        best=(old,z,0.,[q[1] for q in scored])
        for t in cfg['amplitudes']:
            trial=z+t*dz
            try: vals=[g.assess(trial) for g in grids]
            except (ValueError,np.linalg.LinAlgError) as err:
                entry['trial'].append(dict(t=t,invalid=str(err)));continue
            merit=max(q[0] for q in vals)
            entry['trial'].append(dict(t=t,combined=merit,peaks=[[q['excess'] for q in a[1].values()] for a in vals]))
            if merit<best[0]-1e-8:best=(merit,trial,t,[q[1] for q in vals])
        score,z,step,read=best;entry.update(accepted=step,after=score,guards=read)
        if step:
            accepted+=1;entry['state']=archive(out,name+'-accepted-'+str(i),control=z,trust=trust,LP_direction=dz,
                                      metric=np.array([field.g.a,field.g.b,field.g.cut,field.g.bump]),height=field.height)
        save()
    rec['accepted']=accepted;rec['final_state']=archive(out,name+'-final-controls',control=z)
    rec['final_held']=reports(field,z,cfg,out,name+'-final');save()
    return z


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());parent,prior,out=map(Path,sys.argv[2:5]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_PDE=0,old_Hopf_GN=0,old_axis_search=0,families={})
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        for fn,(count,digest) in cfg['fixed_files'].items():
            a=prior/fn
            if a.stat().st_size!=count or sha(a)!=digest:raise ValueError('Changed archived fixed field '+fn)
        with np.load(prior/cfg['axis_file'],allow_pickle=False) as fp:
            data=dict(fp);w=recover_world(cfg,parent,prior,data,doc)
        save()
        A=Axes(w.g,w.sh,cfg,cfg['axis_reference_nodes'])
        y,actual,hist=refine_small_endpoint_error(w,A,data['parameters'])
        gates={str(B):axis_gate(A,actual,w.height,B) for B in (cfg['shape_cap'],5/w.height)}
        doc.update(fixed_height=w.height,unchanged_metric=data['metric'],endpoint_projection_history=hist,
                   change_in_saved_axis_parameters=max(abs(y-data['parameters'])),intermediate_latitudes=gates)
        A2=Axes(w.g,w.sh,cfg,cfg['axis_reference_nodes']+256);new=A2.read(y)
        doc['independent_axis_endpoint_error']=np.r_[new['res'][:4],new['h']-w.height]
        doc['axis_projection']=archive(out,'whole-radius-mirror-gate',r=A.r,y=y,t=actual['theta'],n=actual['n'],
                    ell=actual['ell'],R=actual['radial'],height=w.height-actual['drop'],fixed_reference=data['metric'])
        save()
        admissible=gates[str(5/w.height)]['max_excess']<cfg['latitude_gate_tolerance'] and hist[-1]<1e-9
        doc['finite_axis_admission']=bool(admissible);save()
        if admissible:
            tr=AxisTraces(w,A.r,actual);tr.closed_parameters=y;field=Field(w,cfg,tr)
            doc['axis_target_state']=archive(out,'full-two-mirror-traces',knots=tr.r,
                      x=tr.targets[0].c,y=tr.targets[1].c,z=tr.targets[2].c,
                      max_endpoint_reconciliation=np.max(tr.projection,axis=0))
            save()
            solve_family(field,cfg,out,'registered-two-mirrors',doc,save)
        # The second family leaves the meridians free with the same actual polar and rim data.
        # This is a direct physical comparison, independent of any signed auxiliary shape minimization.
        solve_family(Field(w,cfg,None),cfg,out,'released-mirrors',doc,save)
        doc['status']='complete_recorded_direct_cartesian_developments_on_one_unchanged_metric'
    finally:save()
    print('ACTUAL_DIRECT_CARTESIAN_DISK',json.dumps(plain(doc),allow_nan=False),flush=True)


if __name__=='__main__':main()
