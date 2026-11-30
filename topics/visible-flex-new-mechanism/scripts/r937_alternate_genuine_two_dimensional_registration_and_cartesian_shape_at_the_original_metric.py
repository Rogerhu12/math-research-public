"""Realize harmonic data by two positive material maps and correct the actual three Cartesian Gram entries."""
import argparse,io,json,time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.linalg import solve
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import Basis,Chart,Space,ExactSpace,Frozen,pack,pullback,actual_strain_witness,LEFT,RIGHT,SPAN
from r937_restore_the_true_limiting_radius_descent_return import restore
from r937_implicit_capacity_derivatives_on_the_original_fixed_eight_angle_metric import cells
from r937_twenty_eight_step_internal_rim_distance_and_physical_variations import fields
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import checked,member
from r937_correct_the_two_certified_curvature_peaks_by_spatial_neighbor_averages import anchors,gallery_map,CURVATURE
from r937_reversible_spatial_neighbor_averages_and_all_six_material_traces import Averages,DirectedAverage
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import Dense
from r937_release_the_two_cartesian_sides_in_material_arclength import TerminalObserver
from r937_repair_the_verified_ordered_pairs_on_the_actual_twenty_step_shape import pair_values
from r937_finite_normal_radius_descent_and_compensated_signed_pair_checks import sampled_limit
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import replay_curvature,replay_pair,TAU2
from r937_continue_real_contact_and_fold_with_time_eliminated import measure
from r937_repair_the_actual_bvp_contact_and_curvature import put,costs


CAPACITY='3c975ba5a15bd5647cc2b1dad8e96e0b19cba42121e077c9310d50426203fd54'


def space_jac(S,t,p,T):
    bt=S.columns(t,p,1);bp=S.columns(t,p,2)
    D=np.stack((bt,bp),axis=1)
    C=np.einsum('nik,njd->nijkd',D,T,optimize=True)
    return (C+C.swapaxes(1,2)).reshape(len(t),2,2,-1)


class DualTest:
    def __init__(self,path,digest):
        with checked(path,digest) as archive:
            r=json.loads(member(archive,'summary.json'))
            if r.get('source_steps')!=28 or not r.get('complete') or r.get('error'):
                raise ValueError('the original Thomson return is incomplete')
            with np.load(io.BytesIO(member(archive,'actual-degree-one-trial.npz')),allow_pickle=False) as a:
                self.t=np.array([float(Q(v)) for v in a['node'].astype(str)])
                self.v=a['periodic_values']
        self.B=float(Q(r['true_target_width']['lower']))
        if self.v.shape[0]!=len(self.t) or np.any(np.diff(self.t)<=0) or self.B<=0:
            raise ValueError('invalid complete degree-one trial or target width lower bound')
        self.old_strict=bool(r['strict_obstruction'])

    def slopes(self,t,p):
        n=self.v.shape[1];i=np.clip(np.searchsorted(self.t,t,side='right')-1,0,len(self.t)-2)
        y=(t-self.t[i])/(self.t[i+1]-self.t[i]);a=np.mod(p,2*np.pi)*n/(2*np.pi)
        j=np.floor(a).astype(int)%n;v=a-np.floor(a);k=(j+1)%n
        dt=((1-v)*(self.v[i+1,j]-self.v[i,j])+v*(self.v[i+1,k]-self.v[i,k]))/(self.t[i+1]-self.t[i])
        dp=1+((1-y)*(self.v[i,k]-self.v[i,j])+y*(self.v[i+1,k]-self.v[i+1,j]))*n/(2*np.pi)
        return dt,dp


def dual_row(g,T,need_gradient=False):
    dt,dp=g.slopes;Z=dp[:,None]*T[:,0]-dt[:,None]*T[:,1]
    z2=(Z*Z).sum(axis=1);rho=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
    w=SPAN*g.w/rho/g.dual.B
    mean=float(w@z2)
    if not need_gradient:return mean
    dual=np.linalg.solve(T@T.swapaxes(1,2),T)
    dz=dp[:,None]*g.columns[:,0]-dt[:,None]*g.columns[:,1]
    grad=2*np.einsum('n,nk,nd->kd',w,dz,Z,optimize=True)-np.einsum('n,nik,nid->kd',w*z2,g.columns,dual,optimize=True)
    return mean,grad.ravel()


class Grid:
    def __init__(self,S,dual,n,m,offset):
        grid=cells(n,m,offset)
        self.t,self.p=grid[3].T
        self.w=grid[-1]/grid[-1].sum();self.dual=dual;self.slopes=dual.slopes(self.t,self.p)
        self.Y=fields(S.cap,self.t,self.p)
        self.columns=np.stack((S.columns(self.t,self.p,1),S.columns(self.t,self.p,2)),axis=1)

    def data(self,S,C,M,actual=False,part=None,derivative=False):
        idx=np.arange(len(self.t)) if part is None else np.asarray(part)
        scores=[];res=[];J=[]
        for first in range(0,len(idx),96):
            ii=idx[first:first+96];t,p=self.t[ii],self.p[ii]
            T=self.Y[ii,1:3]+self.columns[ii]@S.q
            h=T@T.swapaxes(1,2)
            P=pullback(C,M,t,p,derivative,actual)
            if not derivative:
                a,r=pack(h,P)
            else:
                P,JT=P
                a,r,mat=pack(h,P,np.concatenate((JT,-space_jac(S,t,p,T)),axis=-1))
                J.append(mat)
            scores.append(a);res.append(r)
        return np.concatenate(scores),np.concatenate(res),(np.concatenate(J) if J else None)


def stats(G,S,C,M,actual):
    ans=[]
    for g in G:
        eta,r,_=g.data(S,C,M,actual)
        i=int(np.argmax(eta))
        T=g.Y[:,1:3]+g.columns@S.q;rho=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
        rel_area=np.sqrt((1+r[:,0])*(1+r[:,2])-.5*r[:,1]**2)
        ans.append(dict(eta=float(eta[i]),rms=float(np.sqrt(g.w@(r*r).sum(axis=1))),
                        retained_trial_over_target_width_lower=dual_row(g,T),physical_to_fixed_area=float((g.w@rho)/M.mean_area_density),
                        chart_quadrature_to_fixed_area=float((g.w@(rho*rel_area))/M.mean_area_density),
                        location=[float(g.t[i]),float(g.p[i])],points=len(eta)))
    return ans


def merit(new,old):
    return all(a['eta']<=b['eta']*(1+1e-5)+1e-7 and a['rms']<=b['rms']*(1+1e-5)+1e-7 for a,b in zip(new,old,strict=True)) and (
        max(x['eta'] for x in new)<max(x['eta'] for x in old)-1e-5 or
        sum(x['rms'] for x in new)<sum(x['rms'] for x in old)-5e-5)


def initial(a,M,B):
    with checked(a.capacity,CAPACITY) as z:
        summary=json.loads(member(z,'summary.json'))
        if summary.get('actual_input_steps')!=28 or summary.get('chosen') is not None:raise ValueError('capacity parent changed')
        with np.load(io.BytesIO(member(z,'capacity-32-48.npz')),allow_pickle=False) as f:
            chi=f['chi'].reshape(-1,48);c=f['coords'][:,0].reshape(len(chi)-1,48,2)
        l=2*c.min(axis=(1,2))-c.max(axis=(1,2));h=2*c.max(axis=(1,2))-c.min(axis=(1,2))
        ts=np.r_[LEFT,(l[1:]+h[:-1])/2,RIGHT]
        p=(np.arange(48)+.19)*2*np.pi/48;t,p=np.broadcast_arrays(ts[:,None],p[None,:])
        U=B.columns((t.ravel()-LEFT)/SPAN,p.ravel())
        wanted=(M.from_harmonic(np.clip(chi.ravel(),0,1))-t.ravel())/SPAN
        return np.linalg.lstsq(U,wanted,rcond=1.e-8)[0]


def geometry(S,W,observers,labels,known,T,P,labs,K,exact):
    phases=np.linspace(0.,np.pi,11)
    obs,sw=measure(S,observers,phases)
    R=max(float(TAU2)**.5,max(z['tau'] for z in sw))
    y=fields(S,T,P);dense=Dense((T,P),y,gallery_map(T),R)
    gallery=Dense(labs.T,fields(S,*labs.T),gallery_map(labs[:,0]),R)
    lim,limstat=sampled_limit(dense)
    oldpair=pair_values(y,known,R)
    cert=[replay_curvature(exact,(u,v),d) for u,v,d in K]
    pairs=[replay_pair(exact,labels[i],labels[j],side) for i,j,side,sg,_ in known+lim[:3]]
    return dict(observation=costs(obs),swept=sw,dense=dense.stats,gallery=gallery.stats,
                fixed_curvature=cert,known_pairs=oldpair.tolist(),limiting=limstat,
                worst_value=lim[0][-1],exact_pairs=pairs,sampled_radius=R)


def geometric_step(a,b):
    if a['gallery']['curvature']>b['gallery']['curvature']+.00001:return False
    if a['dense']['curvature']>max(1.,b['dense']['curvature'])+.00001:return False
    if a['worst_value']>b['worst_value']+.00001 or max(a['known_pairs'])>max(b['known_pairs'])+.00001:return False
    if max(Q(z['tau2_kappa2'][1]) for z in a['fixed_curvature'])>max(Q(z['tau2_kappa2'][1]) for z in b['fixed_curvature'])+Q(1,100000):return False
    for z,w in zip(a['observation'],b['observation'],strict=True):
        if z['k']>max(1.,w['k'])+1e-6 or z['ball']<min(-1e-10,w['ball']) or z['held']<.3*z['D']:return False
    for z,w in zip(a['swept'],b['swept'],strict=True):
        if z['k']>max(1.,w['k'])+1e-6 or z['ball']<min(-1e-10,w['ball']):return False
    return True


def matrices(G,S,C,M,kind,out):
    nc=C.q.size;ns=S.q.size
    keep=np.arange(nc) if kind=='chart' else np.arange(nc,nc+ns) if kind=='space' else np.arange(nc+ns)
    A=np.zeros((len(keep),len(keep)));b=np.zeros(len(keep))
    for g in G[:2]:
        eta,_,_=g.data(S,C,M)
        residual_scale=max(.02,np.quantile(eta,.9))
        w=(.55*g.w+.45/len(eta))*np.minimum(20.,1+(eta/residual_scale)**3)
        for i in range(0,len(eta),96):
            idx=np.arange(i,min(i+96,len(eta)));_,r,J=g.data(S,C,M,part=idx,derivative=True)
            Z=np.sqrt(w[idx])[:,None,None]*J[:,:,keep];u=np.sqrt(w[idx])[:,None]*r
            mat=Z.reshape(-1,len(keep));A+=mat.T@mat;b+=mat.T@u.ravel()
        # The target area is independent of every boundary-preserving registration.
        # Differentiate the current physical area with its actual first jets.
        T=g.Y[:,1:3]+g.columns@S.q;h=T@T.swapaxes(1,2);rho=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
        dual=np.linalg.solve(h,T)
        grad=np.einsum('n,nik,nid->kd',g.w*rho/M.mean_area_density,g.columns,dual,optimize=True).ravel()
        row=np.r_[np.zeros(nc),grad][keep]
        area_res=(g.w@rho)/M.mean_area_density-1
        A+=np.outer(row,row);b+=row*area_res
        # A fixed degree-one dual field gives a genuine necessary one-sided inequality.
        # This row has exactly zero material registration variation.
        score,grad=dual_row(g,T,True)
        if score<1:
            row=np.r_[np.zeros(nc),grad][keep];A+=np.outer(row,row);b+=row*(score-1)
    # These are Gauss--Newton columns of P-h with physical whitening fixed at the centre.
    # Verify signed directions in exactly that residual, independently of the normal equations.
    rng=np.random.default_rng(251);fd=[]
    g=G[0];ids=np.linspace(0,len(g.t)-1,31,dtype=int);t,p=g.t[ids],g.p[ids]
    T=g.Y[ids,1:3]+g.columns[ids]@S.q
    P,J=pullback(C,M,t,p,True,True)
    J=np.concatenate((J,-space_jac(S,t,p,T)),axis=-1)
    for _ in range(2):
        v=np.zeros(nc+ns);v[keep]=rng.normal(size=len(keep));v/=np.linalg.norm(v)
        ans=[]
        for scale in (-1.e-6,1.e-6):
            c=Chart(C.b,C.q+scale*v[:nc].reshape(C.q.shape));s=S.q+scale*v[nc:].reshape(S.q.shape)
            tnow=g.Y[ids,1:3]+g.columns[ids]@s
            ans.append(pullback(c,M,t,p,False,True)-tnow@tnow.swapaxes(1,2))
        fdiff=(ans[1]-ans[0])/2.e-6;ev=J@v
        fd.append(float(np.linalg.norm(fdiff-ev)/max(1.,np.linalg.norm(ev))))
        _,sur=pullback(C,M,t,p,True,False)
        sur=np.concatenate((sur,-space_jac(S,t,p,T)),axis=-1)@v
        cols=[]
        for scale in (-1.e-6,1.e-6):
            c=Chart(C.b,C.q+scale*v[:nc].reshape(C.q.shape));sq=S.q+scale*v[nc:].reshape(S.q.shape)
            tnow=g.Y[ids,1:3]+g.columns[ids]@sq
            cols.append(pullback(c,M,t,p)-tnow@tnow.swapaxes(1,2))
        ds=(cols[1]-cols[0])/2.e-6
        fd.append(float(np.linalg.norm(ds-sur)/max(1.,np.linalg.norm(sur))))
    trueT=g.Y[:,1:3]+g.columns@S.q
    base_score,ds=dual_row(g,trueT,True)
    rho=np.linalg.norm(np.cross(trueT[:,0],trueT[:,1]),axis=1);inverse=np.linalg.solve(trueT@trueT.swapaxes(1,2),trueT)
    da=np.einsum('n,nik,nid->kd',g.w*rho/M.mean_area_density,g.columns,inverse,optimize=True).ravel()
    moments=[]
    for _ in range(2):
        v=rng.normal(size=ns);v/=np.linalg.norm(v);D=g.columns@v.reshape(S.q.shape)
        a0=trueT-1.e-6*D;a1=trueT+1.e-6*D
        av=lambda tt:(g.w@np.linalg.norm(np.cross(tt[:,0],tt[:,1]),axis=1))/M.mean_area_density
        ax=(av(a1)-av(a0))/2.e-6
        tx=(dual_row(g,a1)-dual_row(g,a0))/2.e-6
        moments.append([float(abs(ax-da@v)/max(1.,abs(ax))),float(abs(tx-ds@v)/max(1.,abs(tx)))])
    out['signed_area_and_retained_dual']=moments
    if not np.isfinite(moments).all() or np.max(moments)>3.e-4:return []
    out['signed_order']='true, surrogate, true, surrogate';out['signed']=fd
    if not np.isfinite(fd).all() or max(fd)>3.e-4:return []
    scales=np.maximum(np.sqrt(np.maximum(0.,A.diagonal())),1.e-8);A=A/scales[:,None]/scales[None,:]
    eig=np.linalg.eigvalsh(A);out['spectrum']=eig.tolist()
    proposals=[]
    for damping in (.0005,.015,.12):
        u=np.zeros(nc+ns);u[keep]=-solve(A+damping*np.eye(len(A)),b/scales,assume_a='pos')/scales
        proposals.append((damping,u))
    return proposals


def replay_at_phases(S,C,M):
    records=[]
    for n,m in ((17,37),(23,47)):
        y=np.linspace(LEFT,RIGHT,n);angles=np.arange(m)*2*np.pi/m
        t,p=np.broadcast_arrays(y[:,None],angles[None,:]);t=t.ravel();p=p.ravel()
        G,_=M.matrix(t,True);L=np.linalg.inv(np.linalg.cholesky(G))
        for beta in np.linspace(0.,np.pi,7):
            u,v=C.inverse(t,p+beta);uv,J=C.field(u,v)
            e=max(float(np.max(abs(uv[:,0]-t))),float(np.max(abs(uv[:,1]-p-beta))))
            if not np.isfinite(e) or e>1e-9:raise ArithmeticError('inverse registration missed a material point')
            Y=fields(S,u,v)[:,1:3]
            rt=np.linalg.inv(J).swapaxes(1,2)@Y
            eig=np.linalg.eigvalsh(L@(rt@rt.swapaxes(1,2))@L.swapaxes(1,2))
            i,j=np.unravel_index(np.argmax(abs(eig-1)),eig.shape)
            records.append(dict(mesh=[n,m],beta=float(beta),eta=float(abs(eig[i,j]-1)),material=[t[i],p[i]],inverse_residual=e))
    return records

def main():
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four',
              'radius_run','radius_sha','true_peaks','capacity','spatial_parent','spatial_sha','thomson_parent','thomson_sha','out'):
        ap.add_argument(k,type=str if k.endswith('sha') else Path)
    a=ap.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    st=dict(complete=False,shape_updates=0,chart_updates=0,continuous_metric=False,continuous_reach=False,
            models=[],trials=[],accepted=[],finite_only=True)
    save=lambda:put(a.out/'summary.json',st)
    try:
        W=restore(a,a.radius_sha);base=W.registered;exact=W;B=Basis(15,3);Z=Basis(13,2);M=Frozen()
        with checked(a.true_peaks,CURVATURE) as z:verified=json.loads(member(z,'summary.json'))
        with checked(a.spatial_parent,a.spatial_sha) as z:
            previous=json.loads(member(z,'summary.json'))
            if previous.get('actual_input')!=28 or not previous['complete'] or previous.get('error'):raise ValueError('wrong spatial parent')
            if (previous['accepted'] or {}).get('model')!='lp-1.0' or previous['accepted'].get('line')!=.5:
                raise ValueError('the actual twenty-ninth spatial update is missing')
            if previous['accepted'] is not None:
                with np.load(io.BytesIO(member(z,'actual-smoothed-physical-shape.npz')),allow_pickle=False) as f:
                    src=[tuple([*(Q(v) for v in row[:-1]),int(row[-1])]) for row in f['sources']]
                    F=Averages(base,src).with_q(f['q'])
                exact=DirectedAverage(W,F);base=F
            st['spatial_parent']=dict(sha=a.spatial_sha,accepted=(previous['accepted'] or {}).get('model'),original_steps=28)
        st['material']='same original eight-angle R937';st['two_global_maps']=True
        C=Chart(B,np.zeros((2,B.size)));S=Space(base,Z);dual=DualTest(a.thomson_parent,a.thomson_sha)
        st['dual_test']=dict(digest=a.thomson_sha,strict_on_original_28_only=dual.old_strict)
        G=[Grid(S,dual,*v) for v in ((16,29,.13),(22,37,.51),(29,43,.83))]
        # Use the registered sampling labels from the original Field.survey without
        # evaluating the previous twenty-eight-step world merely to obtain indices.
        radial=[];last=None;edges=W.parent.base.edges
        for j,(lo,hi) in enumerate(zip(edges[:-1],edges[1:],strict=True)):
            points=[lo+(hi-lo)*Q(k,12) for k in range(12)]+([hi] if j==len(edges)-2 else [])
            for v in points:
                if last is None or float(v)>last+1.e-13:radial.append(v);last=float(v)
        labels=[(v,Q(2*j+1,256)) for v in radial for j in range(128)]
        t=np.array([float(v[0]) for v in labels]);p=2*np.pi*np.array([float(v[1]) for v in labels])
        index={l:i for i,l in enumerate(labels)}
        st['actual_input_steps']=29
        known=[]
        for r in W.radius_already_tested:
            if r['reject']:
                i,j=[index[tuple(map(Q,r[k]))] for k in ('source','target')]
                known.append((i,j,r['reflected'],r['sign'],0.))
        # Use the two located bands of the actual source; every candidate is remeasured.
        field=Averages(base,[]);labs,_,K=anchors(verified,field)
        observers=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)]
        buildgeom=lambda s:geometry(s,W,observers,labels,known,t,p,labs,K,ExactSpace(exact,s))
        old_geometry=buildgeom(S);old=stats(G,S,C,M,True)
        st.update(initial_grams=old,initial_geometry=old_geometry);save()
        warm=initial(a,M,B);start=time.monotonic()
        for iteration,kind in enumerate(('warm','chart','space','joint','chart','space','joint','chart')):
            report=dict(step=iteration,kind=kind);st['models'].append(report);save()
            if kind=='warm':
                d=np.zeros(C.q.size+S.q.size);d[:B.size]=warm;dx=[('harmonic radial coordinate',d)]
            else:dx=matrices(G,S,C,M,kind,report)
            save();options=[];old_fast=stats(G,S,C,M,False)
            for name,d in dx:
                ns=C.q.size
                for line in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
                    try:nc=Chart(B,C.q+line*d[:ns].reshape(C.q.shape))
                    except ArithmeticError:continue
                    new=Space(base,Z,S.q+line*d[ns:].reshape(S.q.shape))
                    if min(nc.floors)<Q(1,100):continue
                    try:obs=stats(G,new,nc,M,False)
                    except (ArithmeticError,np.linalg.LinAlgError):continue
                    if not merit(obs,old_fast):continue
                    options.append((max(v['eta'] for v in obs),sum(v['rms'] for v in obs),name,line,nc,new))
                    # All retained proposals have passed both work nets and the independent shape net.
            accepted=False
            for _,__,name,line,nc,new in sorted(options,key=lambda r:r[:2])[:5]:
                try:actual=stats(G,new,nc,M,True)
                except (ArithmeticError,np.linalg.LinAlgError):continue
                record=dict(step=iteration,proposal=name,line=line,actual=actual,
                            exact_positivity=[str(x) for x in nc.floors],accepted=False)
                st['trials'].append(record);save()
                if not merit(actual,old):continue
                if not np.array_equal(S.q,new.q):
                    gnew=buildgeom(new)
                    record['geometry']=gnew
                    if not geometric_step(gnew,old_geometry):
                        save();continue
                    old_geometry=gnew;st['shape_updates']+=1
                if not np.array_equal(C.q,nc.q):st['chart_updates']+=1
                C,S,old=nc,new,actual;accepted=True;record['accepted']=True
                st['accepted'].append(dict(step=iteration,kind=kind,proposal=name,line=line,actual=actual,
                    radial_and_angular=C.q.tolist(),cartesian_coefficients=S.q.tolist()))
                np.savez(a.out/'actual-fixed-material-chart-and-shape.npz',chart=C.q,spatial=S.q,chart_knots=B.x,space_knots=Z.x)
                save();break
            report.update(admissible_surrogates=len(options),accepted=accepted);save()
            print('finite fixed material and physical iterate',iteration,kind,accepted,[v['eta'] for v in old],flush=True)
            if time.monotonic()-start>2300:
                st['bounded_schedule_stop_at_iteration']=iteration;break
        witnesses=[]
        for v in old:
            try:witnesses.append(actual_strain_witness(S,ExactSpace(exact,S),C,M,*v['location']))
            except ArithmeticError as e:witnesses.append(dict(unresolved=str(e)))
        st['actual_directional_witnesses']=witnesses
        st.update(final_actual=old,actual_phases=replay_at_phases(S,C,M),final_geometry=old_geometry,complete=True)
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save()
        print(json.dumps(dict(complete=st['complete'],error=st.get('error'),chart_updates=st['chart_updates'],
            shape_updates=st['shape_updates'],final_actual=st.get('final_actual'),models=[(r['kind'],r.get('signed'),r.get('accepted')) for r in st['models']]),
            separators=(',',':')),flush=True)


if __name__=='__main__':main()
