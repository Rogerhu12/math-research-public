"""Reprice the fixed embedded comparison tensor with true registered terminal anchors and positive precomposed material shears."""
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.sparse import hstack,csr_matrix
from affine_conformal_rows import rational_jets,Basis,points,SH,DEN,mix,time_row,coordinates
from one_embedded_registered_section_as_reference import ordered_shear
from end_fixed_conformal import receiver
from successive_anisotropic_world import context
from real_quadratic_world_trial import parent
from constant_area_parallel_repair import report
SIZE=(11,13);CDEN=2**30

class FixedMarks:
    def __init__(self,proof):
        labels=sorted({int(i) for r in proof['signed'] for i in r['labels']})
        self.q=points((25,29))[labels];self.labels=labels
        dist=self.q[:,None]-self.q[None,:];dist-=np.rint(dist)
        sep=np.linalg.norm(dist,axis=2);sep[np.diag_indices(len(sep))]=np.inf
        self.radius=min(.028,.44*np.min(sep))
        if self.radius<=0:raise ValueError('marked separation')
    def mask(self,z,t):
        gap=z[:,None]-self.q;gap-=np.rint(gap)
        r2=self.radius**2;d2=np.sum(gap*gap,axis=2);k=np.argmin(d2,axis=1)
        d=gap[np.arange(len(z)),k]
        w=np.maximum(0.,1-np.sum(d*d,axis=1)/r2)
        strength=max(0.,1-min(t,1-t)/.10)
        a=1-strength*w**3;b=strength*6*(w*w/r2)[:,None]*d
        dd=strength*(6*(w*w/r2)[:,None,None]*np.eye(2)-24*(w/r2**2)[:,None,None]*d[:,:,None]*d[:,None,:])
        return a,b,dd,k

def layer(z,J,U,control,marks,t):
    for k in range(2):
        s=Basis(z,*SIZE,2).jets(control[:,:,k:k+1])[:,:,0];f=s[:,0];df=s[:,1:3];h=s[:,[3,4,4,5]].reshape(-1,2,2)
        a,b,dd,nearest=marks.mask(z,t)
        anchored=Basis(marks.q,*SIZE,0).jets(control[:,:,k:k+1])[:,0,0][nearest]
        # Subtract the value at each anchor; its actual differential is free.
        v=f-(1-a)*anchored;g=df+b*anchored[:,None]
        second=h+dd*anchored[:,None,None]
        jj=(J@g[...,None])[...,0];hh=J@second@J.swapaxes(-1,-2)+np.einsum('pija,pa->pij',U,g)
        z[:,k]+=v;J[:,:,k]+=jj;U[:,:,:,k]+=hh

def regs(t,K,ts,gs,q,layers,marks,order=1):
    z=q.copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy();U=np.zeros((len(q),2,2,2))
    for nodes,coef in layers:
        j,a=time_row(nodes,t);c=np.tensordot(a,coef[j:j+2],axes=1)/CDEN;layer(z,J,U,c,marks,t)
    for c in gs['chart']['layers']:ordered_shear(z,J,U,mix(gs['chart']['nodes'],t,c)/gs['chart']['denominator'])
    C=gs['c'];ordered_shear(z,J,U,mix(C['time'],t,C['chart'][gs['ix']])/int(C['chart_denominator']))
    z+=mix(gs['f']['shift_time'],t,gs['f']['registered_shift'])
    P=mix(ts,t,K)/DEN;pa=gs['BA'].jets(P);origin=gs['maps'];j,a=time_row(origin['knots'],t)
    b=a@(origin['centers'][j:j+2]/int(origin['denominator']));w,_=coordinates(b,pa[:,0])
    scale=np.sqrt(gs['astar']/np.mean(np.linalg.norm(np.cross(pa[:,1],pa[:,2]),axis=1)/w**2))
    W=scale*rational_jets(Basis(z,*SH,order).jets(P),b);T=J@W[:,1:3];G=T@T.swapaxes(-1,-2)
    if order<2:return G
    A=np.einsum('pia,pabk,pjb->pijk',J,W[:,[3,4,4,5]].reshape(-1,2,2,3),J)+np.einsum('pija,pak->pijk',U,W[:,1:3])
    dG=np.einsum('piak,pjk->paij',A,T)
    return G,dG+dG.swapaxes(-1,-2)

def actual_error(G,L):
    ew=np.linalg.eigvalsh(L@G@L.swapaxes(-1,-2))
    return np.column_stack((1-ew[:,0],ew[:,1]-1))

def propose(t,K,ts,gs,q,layers,marks,trust):
    G,dG=regs(t,K,ts,gs,q,layers,marks,2);L=gs['Hinv']
    e,w=np.linalg.eigh(L@G@L.swapaxes(-1,-2));vectors=L.swapaxes(-1,-2)@w
    B=Basis(q,*SIZE,1);eta,grad,_,closest=marks.mask(q,t)
    anchor=Basis(marks.q,*SIZE,0).b[0].tocsr()[closest]
    value=(B.b[0]-anchor.multiply((1-eta)[:,None])).tocsr()
    derivative=[(B.b[i+1]+anchor.multiply(grad[:,i,None])).tocsr() for i in range(2)]
    rows=[];bounds=[];n=SIZE[0]*SIZE[1]
    for i,sg in ((0,-1),(1,1)):
        v=vectors[:,:,i];sp=sg*(e[:,i]-1);ids=np.argsort(-sp)[:325]
        dv=derivative[0].multiply(v[:,0,None])+derivative[1].multiply(v[:,1,None]);u=(G@v[:,:,None])[:,:,0]
        transport=np.einsum('pi,paij,pj->pa',v,dG,v)
        A=[(value.multiply(transport[:,j,None])+dv.multiply(2*u[:,j,None])).tocsr()[ids] for j in range(2)]
        rows.append(hstack([sg*A[0],sg*A[1],-np.ones((len(ids),1))],format='csr'))
        bounds.extend(-sp[ids])
    from scipy.sparse import vstack
    ans=linprog(np.r_[np.zeros(2*n),1.],A_ub=vstack(rows,format='csr'),b_ub=bounds,
            bounds=[(-trust,trust)]*(2*n)+[(0,None)],method='highs')
    if not ans.success:raise ArithmeticError(ans.message)
    return ans.x[:2*n].reshape(2,*SIZE).transpose(1,2,0)

def det_margin(coef,R):
    # The cutoffs have disjoint support; |grad eta| <= 96/(25 sqrt(5) R).
    # Round this factor upward to 1.72/R and use one-sided scalar shear bounds.
    Rlo=np.nextafter(float(R),0.);b=[]
    for k in range(2):
        C=coef[:,:,:,k]
        numerator=SIZE[k]*int(np.max(abs(np.roll(C,-1,axis=k+1)-C)))
        amp=int(np.max(abs(C)))
        from fractions import Fraction as F
        margin=1-F(numerator,CDEN)-F(43,25)*F(amp,CDEN)/F(Rlo)
        b.append(float(margin))
        if margin<=0:raise ArithmeticError('nonpositive continuous material chart margin')
    return b

def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,ts,origin,proof,cache,number=parent()
    from spatial_quadratic_world import apply_movie
    quad=json.loads((p/'actual_spatially_quadratic_world_with_true_markers_tube_and_complete_period_spectrum.json').read_text())
    quad_data=np.load(p/'complete_quadratic_world_step_and_all_real_harmonic_matrices.npz')
    which=quad['selected'] if quad['accepted'] else quad['physically_qualified']
    if which is not None:
        tag='selected_coefficients' if quad['accepted'] else 'qualified_coefficients'
        K=apply_movie(K,quad_data[tag])
        proof=quad['endpoint_proof'] if quad['accepted'] else quad['qualified_endpoints']
    read=lambda n:np.load(p/n)
    f,source,_,_,_,_=receiver(read)
    u=read('feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')
    a=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    reference=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    g=context(source,f,origin,u,a,c,reference,proof,cache['sites_from_true_pending_cells'])
    q=g['q'];marks=FixedMarks(proof);layers=[];fields={}
    # Integer central marks are the independently certified parent's exact material labels.
    # The computation of the rational mask radius only needs to certify disjoint support.
    from fractions import Fraction as F
    for i,z in enumerate(marks.q):
        for y in marks.q[:i]:
            d=[F(float(x))-F(float(v)) for x,v in zip(z,y)]
            d=[a-round(a) for a in d]
            if sum(a*a for a in d)<=4*F(float(marks.radius))**2:raise ArithmeticError('disjoint directional cutoff disks')
    for t in (0.,1.):
        if np.any(marks.mask(marks.q,t)[0]):raise ArithmeticError('marked cutoff zero')
    original=cache['times'];pr=cache[f'prices_{number-1}'] if number else cache['initial_prices']
    active=original[np.unique(np.r_[np.argsort(-pr[:,0])[:12],np.argsort(-pr[:,1])[:12]])]
    tn=np.unique(np.r_[np.linspace(0,1,27),active,ts[[0,1,2,24,139,140,150,-1]]])
    held=np.unique(np.r_[original,tn,(np.arange(61)+.397)/61])
    def values(ls):
        return np.asarray([actual_error(regs(t,K,ts,g,q,ls,marks),g['Hinv']).max(0) for t in held])
    before=values([]);hist=[];cur=before
    for it in range(3):
        dirs=np.stack([propose(t,K,ts,g,q,layers,marks,.0027) for t in tn])
        sel=None;trials=[]
        for h in (1.,.5,.25,.125):
            coef=np.rint(h*CDEN*dirs).astype(np.int64);mar=det_margin(coef,marks.radius)
            rr=values([(tn,coef)]+layers);val=rr.max();merit=val+.08*rr.max(1).mean()
            trials.append([h,val,rr.max(1).mean(),*mar])
            if val<cur.max()-1e-6 and merit<cur.max()+.08*cur.max(1).mean()-1e-6:
                sel=(tn,coef);cur=rr;break
        hist.append(dict(before=float(before.max()) if it==0 else hist[-1]['after'],after=float(cur.max()),trials=trials,accepted=sel is not None))
        if sel is None:break
        layers.insert(0,sel);fields[f'knots_{it}']=tn;fields[f'coefficients_{it}']=sel[1]
        tn=np.unique(np.r_[tn,held[np.argsort(-cur.max(1))[:7]]])
    print('positive material registration on the actual continued world',number,before.max(),cur.max(),hist,flush=True)
    np.savez_compressed(o/'positive_anchored_material_layers_on_the_actual_returned_torus.npz',
        **fields,held=held,before=before,after=cur,labels=marks.labels,mask_radius=marks.radius,denominator=CDEN)
    report(o,'positive_time_dependent_shears_preserving_all_signed_motion_witnesses_on_the_actual_continued_world.json',
        dict(parent_steps=number,quadratic_world=which,held=len(held),mask_radius=marks.radius,labels=marks.labels,physical_endpoint_proof=proof,
             history=hist,before=float(before.max()),after=float(cur.max())))
if __name__=='__main__':main()
