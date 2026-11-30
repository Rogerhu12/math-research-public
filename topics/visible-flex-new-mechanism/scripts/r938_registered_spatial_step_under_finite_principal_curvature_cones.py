"""Compute finite curvature-reducing steps in the same postregistered physical Cartesian directions."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack,eye
from r938_actual_registered_convex_upper_and_polar_lower_tensor_cuts import changed,primal_measure,row_for
from r938_actual_four_grid_curvatures_and_ordered_ball_pairs_at_retained_marks import six_columns
from r938_postregistered_cartesian_fields_on_both_complete_bridges import SIZE
from r938_finite_curvature_and_ordered_ball_polynomials_for_registered_Cartesian_steps import square_envelope,pieces


def physical_frames(port,observations,tau):
    frames=[];seen=set()
    for row in observations:
        for mark in row['curvatures']:
            if mark['piece']!=1:continue
            t,p=mark['material_time'],mark['material_phi']
            addr=t.hex(),p.hex()
            if addr in seen:continue
            seen.add(addr)
            C=six_columns(port,t,p)
            if not np.any(C):continue
            Y=np.asarray(mark['raw_six']);f=square_envelope(Y,C)
            scale=max(1.,tau*np.max(abs(f['k'])))
            frames.append(dict(source=mark,envelope=f,scale=float(scale),coefficients=C))
    return frames


def evaluate(data,frames,x,tau):
    out=[]
    for f in frames:
        lower,_,size,_=pieces(f['envelope'],x)
        six=np.asarray(f['source']['raw_six'])+f['coefficients']@x
        _,t,p,tt,tp,pp=six
        A=np.column_stack((t,p));Q,S,Vh=np.linalg.svd(A,full_matrices=False)
        n=np.cross(t,p);ar=np.linalg.norm(n)
        if ar<=1.e-13 or S[-1]<=0:
            return dict(regular=False)
        n/=ar
        W=Vh.T/S[None,:];II=np.array([[n@tt,n@tp],[n@tp,n@pp]])
        k=np.linalg.eigvalsh(W.T@II@W)
        out.append(dict(t=f['source']['material_time'],p=f['source']['material_phi'],
                        curvature=tau*float(np.max(abs(k))),signed=k.tolist(),reference_floor=lower,
                        square_upper=(tau*max(size)/lower**2 if lower>0 else None),scale=f['scale']))
    strains=[primal_measure(g,changed(g,x)) for g in data]
    return dict(regular=True,frames=out,strains=strains,
                max_ratio=max([v['curvature']/v['scale'] for v in out]+[0.]),
                max_absolute=max([v['curvature'] for v in out]+[0.]),max_strain=max(v['peak'] for v in strains))


def cuts(data,frames,guards,current,cfg,tau,rho):
    n=SIZE;x=np.zeros(n);omega=1/rho**2;peak=0.;rows=[];rhs=[];reports=[];whole=csr_matrix((1,n//2))
    def insert(row,b,ds=0.,dk=0.):
        rows.append(hstack((csr_matrix(row),csr_matrix([[ds,dk]])),format='csr'));rhs.append(float(b))
    # A separate variable is reserved for the upper symmetric stretch loss.
    # Curvature uses a fixed independently specified relative tangent floor.
    for tag,v in guards:
        mag=np.linalg.norm(v)
        if mag>1.e-12:insert((-v/mag).reshape(1,-1),0.)
    polars=[];initial=[]
    for g in data:
        U,S,Vt=np.linalg.svd(g['A'],full_matrices=False);polars.append(U@Vt)
        initial.append(S[:,1].min())
    base=evaluate(data,frames,x,tau);candidate=x.copy();best=(base['max_ratio'],base['max_strain'])
    for it in range(cfg['finite_cut_rounds']):
        count=0
        for j,(g,Q) in enumerate(zip(data,polars,strict=True)):
            a=changed(g,x);U,S,Vh=np.linalg.svd(a,full_matrices=False)
            H=Q.transpose(0,2,1)@a;ell,O=np.linalg.eigh((H+H.transpose(0,2,1))/2)
            floor=min(1.,initial[j])*.985
            for mode,res in ((0,S[:,0]-1.-peak),(1,floor-ell[:,0])):
                for i in np.argsort(-res,kind='stable')[:cfg['finite_cuts_per_grid']]:
                    if it and res[i]<=cfg['finite_tolerance']:break
                    i=int(i)
                    if mode==0:
                        lead,v=U[i,:,0],Vh[i,0];bound=1.;dpeak=-1.
                    else:
                        v=O[i,:,0];lead=-Q[i]@v;bound=-floor;dpeak=0.
                    block=row_for(g,i,lead,v);row=hstack((whole,block) if g['arm'] else (block,whole))
                    insert(row,bound-lead@g['A'][i]@v,dpeak,0.);count+=1
        for f in frames:
            rec=f['envelope'];scale=f['scale'];ell,dell,norm,J=pieces(rec,x)
            if it==0 or ell<rho-cfg['finite_tolerance']:
                insert((-dell).reshape(1,-1),ell-dell@x-rho);count+=1
            for value,jac in zip(norm,J,strict=True):
                if it and tau*value<=scale*rho*rho*omega+cfg['finite_tolerance']:continue
                # At x, norm(a+Jd) has this global support; its intercept is recomputed here.
                insert((tau*jac).reshape(1,-1),tau*(jac@x-value),0.,-scale*rho*rho);count+=1
        reports.append(dict(iteration=it,added=count))
        if not count:break
        mat=vstack(rows,format='csr');nz=csr_matrix((mat.shape[0],n));eq=eye(n,format='csr');sl=csr_matrix((n,2))
        A=vstack((hstack((mat,nz)),hstack((eq,sl,-eq)),hstack((-eq,sl,-eq))),format='csr')
        trust=cfg['trust'];amp=cfg['coefficient_box']
        upper=np.sqrt(1.+base['max_strain']*1.002)-1.
        bounds=[(max(-trust,-amp-c),min(trust,amp-c)) for c in current]+[(0.,upper),(0.,None)]+[(0.,trust)]*n
        cost=np.r_[np.zeros(n),cfg['finite_metric_weight'],1.,np.full(n,cfg['l1_regularization'])]
        lp=linprog(cost,A_ub=A,b_ub=np.r_[rhs,np.zeros(2*n)],bounds=bounds,method='highs')
        reports[-1].update(status=int(lp.status),message=lp.message)
        if not lp.success:break
        x=lp.x[:n];peak=float(lp.x[n]);omega=float(lp.x[n+1])
        reports[-1].update(stretch_slack=peak,curvature_factor=omega)
        for b in range(8):
            y=2.**-b*x;measured=evaluate(data,frames,y,tau)
            if not measured['regular'] or measured['max_strain']>base['max_strain']*1.002:continue
            if any(s['min_singular']<.98*old for s,old in zip(measured['strains'],initial,strict=True)):continue
            if any(v['reference_floor']<rho-1.e-7 for v in measured['frames']):continue
            score=measured['max_ratio'],measured['max_strain']
            if score<best:best=score;candidate=y.copy()
    return dict(direction=candidate,finite_envelope_reports=reports,relative_floor=rho,
                actual_at_selected=evaluate(data,frames,candidate,tau),original=base)
