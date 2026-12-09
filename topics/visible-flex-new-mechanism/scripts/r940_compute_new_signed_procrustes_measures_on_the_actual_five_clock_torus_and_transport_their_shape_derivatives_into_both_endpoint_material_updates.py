"""Refit actual positive signed measures and protect them in the next clocks.

The two endpoint clock corrections are separate functions of time. A
common measured lower-bound budget is split between their two true
shape derivatives. Each nonlinear candidate receives a new directed
endpoint reevaluation through all of its physical material shears.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from complete_geometric_coverage_of_the_frozen_metric_world import actual
from time_dependent_material_clocks_of_frozen_section import signed,range0
from one_embedded_registered_section_as_reference import reference,ordered_shear,SZ,Q,det_bound
from joint_true_area_material_torus import area_and_gradient
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from certify_complete_areas_and_material_motion import moments,gauss10
from constant_area_parallel_repair import report
from forward_bounds import I
def contact(x,y,w,sign,low,up):
    X=x-w@x;Y=y-w@y;M=Y.T@(w[:,None]*X);U,S,Vt=np.linalg.svd(M)
    orientation=np.sign(np.linalg.det(U@Vt))*sign;O=(U*np.array([1,1,orientation]))@Vt
    s=np.clip((S[0]+S[1]+orientation*S[2])/max(1.e-18,w@(Y*Y).sum(1)),low,up)
    R=X-s*Y@O;cost=(R*R).sum(1)
    return cost,float(w@cost),R,O,s
def measures(x,y,old,low,up):
    output=[];values=[]
    for sign,start in zip((1,-1),old):
        w=start/start.sum();uniform=np.ones(len(w))/len(w)
        stored=w.copy();best=-1.;cuts=[];n=len(w);gap=np.inf
        for j in range(85):
            cost,val,_,_,_=contact(x,y,w,sign,low,up)
            if val>best:best=val;stored=w.copy()
            cuts.append(cost)
            if j==0:w=uniform;continue
            lp=linprog(np.r_[np.zeros(n),-1.],A_ub=np.column_stack((-np.stack(cuts),np.ones(len(cuts)))),
                b_ub=np.zeros(len(cuts)),A_eq=np.r_[np.ones(n),0][None],b_eq=[1.],bounds=[(0,1)]*n+[(0,None)],method='highs')
            if not lp.success:break
            gap=lp.x[-1]-best
            if gap<2e-6:break
            v=lp.x[:-1];w=v if j%3 else .7*v+.3*stored
        output.append(stored);values.append([best,gap,len(cuts)])
    return np.array(output),values
def ends(K,f,c,ix,cs):
    q=points((25,29));out=[]
    for t in (0,-1):
        z=q.copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy();U=np.zeros((len(q),2,2,2))
        for x in [v[t]/Q for v in cs]+[c['chart'][ix,t]/int(c['chart_denominator'])]:ordered_shear(z,J,U,x)
        W=Basis(z+f['registered_shift'][t],*SH,1).jets(K[t]/DEN)
        out.append((W[:,0],J@W[:,1:3]))
    return q,out
def endpoint_rows(K,f,c,ix,cs,seed,sl,su,D):
    q,e=ends(K,f,c,ix,cs);B=Basis(q,*SZ,0).b[0];x,T=e[0];y,U=e[1]
    low=float(sl.lower());up=float(su.upper());w,trace=measures(x,y,seed,low,up);rows=[[],[]]
    for g,sg in zip(w,(1,-1)):
        _,real,R,O,s=contact(x,y,g,sg,low,up)
        charge=max(0.,real-(.314*float(D.mid()))**2)
        for pos,Y in enumerate((T,-s*(U@O))):
            derivative=2*g[:,None]*np.einsum('pki,pi->pk',Y,R)
            col=np.concatenate([B.T@derivative[:,k] for k in range(2)])
            rows[pos].append((-col,.38*charge))
    return w,rows,trace
def optimize(A,dA,H,q,B,extra):
    W=np.linalg.inv(np.linalg.cholesky(H));lam,v=np.linalg.eigh(W@A@W.swapaxes(1,2));v=W.swapaxes(1,2)@v
    J=[];rhs=[];n=np.prod(SZ)
    for j,sg in ((0,-1.),(1,1.)):
        V=v[:,:,j];d=np.einsum('pi,pkij,pj->pk',V,dA,V);z=(A@V[:,:,None])[:,:,0]
        db=B.b[1].multiply(V[:,0,None])+B.b[2].multiply(V[:,1,None])
        col=[(B.b[0].multiply(d[:,k,None])+db.multiply(2*z[:,k,None])).toarray() for k in range(2)]
        J.append(np.column_stack((sg*np.concatenate(col,1),-np.ones(len(q)))));rhs.append(-sg*(lam[:,j]-1))
    for row,bel in extra:J.append(np.r_[row,0.][None]);rhs.append(np.array([bel]))
    for k in (0,1):
        ii=np.arange(n).reshape(SZ)
        for d in (0,1):
            m=np.zeros((n,2*n+1));i=ii.ravel();m[i,k*n+i]=1;m[i,k*n+np.roll(ii,-1,axis=d).ravel()]=-1
            J.extend((m,-m));rhs.extend((np.full(n,.009),np.full(n,.009)))
    fo=linprog(np.r_[np.zeros(2*n),1.],A_ub=np.vstack(J),b_ub=np.concatenate(rhs),
             bounds=[(-.013,.013)]*(2*n)+[(0,None)],method='highs')
    if not fo.success:raise ArithmeticError('endpoint-preserving material cone '+fo.message)
    return fo.x[:-1].reshape(2,*SZ).transpose(1,2,0)
def main():
    ctx.prec=178;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);read=lambda n:np.load(p/n)
    f,K0,K,j=actual(read);c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    h=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    g=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    u=read('new_time_dependent_positive_material_clocks_of_the_frozen_embedded_metric_world.npz')
    old=read('whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    ix=int(h['shear_parent']);kt=c['time'];mc=c['chart'][ix]/int(c['chart_denominator']);nodes=u['nodes'];base=list(u['layers'])
    if int(u['denominator'])!=Q:raise ArithmeticError('different chart unit')
    tau=float(g['section']);star=g['layers']/int(g['denominator']);BA=Basis(points((79,89),.264),*SH,1)
    AR=area_and_gradient(K0[0]/DEN,BA);dn,dd=direct_diameter(K[0]);D=arb(int(dn))/int(dd)
    gs=gauss10();A=moments(I(K[0]/DEN),gs,2);B=moments(I(K[-1]/DEN),gs,2);sl=(A[0]/B[1]).sqrt().lower();su=(A[1]/B[0]).sqrt().upper()
    work=points((35,39),.327);held=points((47,53),.683);BW=Basis(work,*SZ,1)
    H=reference(K0,f,tau,kt,mc,work,star,AR,BA)[0];HH=reference(K0,f,tau,kt,mc,held,star,AR,BA)[0]
    times=np.unique(np.r_[nodes,u['checks'][::2],(np.arange(75)+.793)/75,1.])
    def score(cs,wt):
        vals=[]
        for t in times:
            now=[mix(nodes,t,n)/Q for n in cs];T=reference(K,f,t,kt,mc,held,now,AR,BA)[0];vals.append(range0(T,HH))
        v=np.array(vals);motion,idx=signed(K,f,c,ix,cs,sl,su,D,wt)
        eps=max(1-v[:,0].min(),v[:,1].max()-1);return dict(metric=eps,signed=motion,actual_witness=idx,
                                             merit=eps+55*max(0.,.308-min(motion))),v
    layers=base.copy();wt=old['motion_weights'];recs=[];logs=[];accepted_fields=[];strength=[]
    for epoch in range(5):
        weights,deriv,trace=endpoint_rows(K,f,c,ix,layers,wt,sl,su,D);parent,v=score(layers,weights)
        strength.append(trace);wt=weights
        if epoch==0:print('strengthened weighted witnesses on the existing exact five clocks',parent,flush=True)
        inc=[]
        for i,t in enumerate(nodes):
            cur=[mix(nodes,t,n)/Q for n in layers];a,da=reference(K,f,t,kt,mc,work,cur,AR,BA)
            ex=deriv[0] if i==0 else deriv[1] if i==len(nodes)-1 else []
            inc.append(optimize(a,da,H,work,BW,ex))
        best=None
        for hq in (256,128,64,32):
            d=np.rint(Q*np.array(inc)*hq/256).astype(np.int64);lower=np.min([det_bound(x/Q) for x in d],axis=0)
            if min(lower)<=.65:continue
            row,pv=score([d,*layers],weights);row.update(epoch=epoch+1,step=hq,determinant_factors=lower.tolist())
            logs.append(row)
            if row['merit']<parent['merit']-1.e-7 and (best is None or row['merit']<best[0]['merit']):best=(row,d,pv)
        if best is None:
            recs.append(parent);accepted_fields.append(v);break
        row,d,pv=best;layers.insert(0,d);recs.append(row);accepted_fields.append(pv)
        print('true two endpoint pressure material continuation',row,flush=True)
    wt,_,end=endpoint_rows(K,f,c,ix,layers,wt,sl,su,D);final,v=score(layers,wt)
    np.savez_compressed(o/'all_preserved_positive_material_clocks_and_actual_new_weighted_endpoint_witnesses.npz',layers=np.asarray(layers),denominator=Q,nodes=nodes,
        checks=times,prices=accepted_fields,weights=wt,final_prices=v,section=tau,initial_layer_count=len(base))
    report(o,'positive_world_material_continuation_subject_to_live_procrustes_shape_rows_at_both_ends.json',
           dict(first_weights=strength,final_weights=end,accepted=recs,final=final,trials=logs))
if __name__=='__main__':main()
