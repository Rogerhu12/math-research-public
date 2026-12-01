"""Continue a new binary double-meridian middle with independent whole Cartesian positions on both legs."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic_ns
import numpy as np
from scipy.linalg import solve
from scipy.spatial.distance import pdist
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import edges
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,prange
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_the_bounded_high_order_response_of_the_two_actual_secondary_bodies import read
from r935_the_complete_two_legged_binary_octic_for_the_simultaneous_meridians import (
    Geometry,add_fields,real_modes,directed)
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,static,out):
    clock=monotonic_ns();excluded=0;cost={}
    doc=dict(identity=cfg['identity'],status='restoring new double-meridian selection',
             branches=[],finite_qualification=False)
    def io(fn):
        nonlocal excluded
        s=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-s
    def paid(tag,fn):
        s=monotonic_ns();old=excluded
        try:return fn()
        finally:
            n,v=cost.get(tag,(0,0));cost[tag]=[n+1,v+monotonic_ns()-s-(excluded-old)]
    def save():
        fee=monotonic_ns()-clock-excluded
        doc.update(exclusive_science_ns=fee,costs={**cost,'other physical calculations':[1,fee-sum(v[1] for v in cost.values())]})
        def write():
            p=out/'summary.tmp';p.write_text(json.dumps(doc,default=native,separators=(',',':'),allow_nan=False)+'\n');p.replace(out/'summary.json')
        io(write)
    def say(*x):io(lambda:print(*x,flush=True))
    io(lambda:out.mkdir(exist_ok=True,parents=True));save()
    try:
        old=io(lambda:json.loads(static.read_text()))
        if old['identity']!=cfg['identity'] or old['source']!=cfg['source'] or old['operators']!=cfg['operators']:
            raise ValueError('new same-run meridian selection or authenticated ancestral jobs differ')
        opt=cfg['physical'];receipt=old.get('binary_input')
        doc.update(static_science_fee_not_added=old['exclusive_science_ns'],static_status=old['status'],
                   strict_new_root=bool(old.get('static_proof')),inherited_sources=old['inherited_exclusive_fees'])
        if receipt is None:
            doc['status']='the paired meridian coefficients were unavailable in the actual selection archive';return
        b,d=map(Q,receipt['center']);a=Q(old['profile_a']);sigma=Q(old['sigma'])
        qranges=old['original_strip']['cubic']['positive_q']
        q=float(sum(map(Q,qranges))/2);selected='old elliptic ratio used only as a shape initialization'
        ratio=float(opt['mixed_ratio_seeds'][0])
        if old.get('mixed_roots'):
            seed=old['mixed_roots'][0];ratio=float(sum(map(Q,seed['mixed_ratio']))/2)
            q=np.sqrt(float(sum(map(Q,seed['q_squared']))/2));selected='center of the new strict mixed projection brackets'
        if not 0<q<float(sigma):raise ValueError('elliptic ratio outside the physical range')
        axis=[1/np.sqrt(float(sigma)+q),1/np.sqrt(float(sigma)-q),1.]
        model=dict(b=float(b),d=float(d),a=float(a),modes=receipt['binary_modes'],radial_degree=opt['field_degree'])
        data=dict(profile_a=model['a'],profile_b=model['b'],profile_d=model['d'],axis=axis,
                  definition='U=b+(1-b)x+a*x*(1-x)+d*x*(1-x)*(2*x-1); X=(ax R nx, ay R ny, nz)')
        def minimum_radius_factor():
            A,B,D=map(F,(model['a'],model['b'],model['d']))
            polynomial=[B,1-B+A-D,-A+3*D,-2*D]
            return min(prange(polynomial,Q(i,32),Q(i+1,32)).a for i in range(32))
        lower=paid('directed positivity of the whole frozen binary meridian',minimum_radius_factor)
        if lower<=0:raise ValueError('the proposed binary closed middle lacks a verified positive profile factor')
        doc['minimum_U_lower']=str(lower)
        dsha=hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        modes=[(j,k,t) for j in range(opt['free_radial']) for k in opt['free_angular'] for t in range(1+int(k>0))]
        options=list(dict.fromkeys([ratio]+list(map(float,opt['mixed_ratio_seeds']))))
        doc.update(descriptor=data,frozen_binary_metric=dsha,model=model,original_static_center=receipt['center'],
                   circular_defects_at_center=receipt['gamma'],elliptic_initialization=selected,q=q,
                   modes=modes,physical_clock='first native leg 1-S5(2s), second S5(2s-1), S5(v)=10v^3-15v^4+6v^5',
                   second_leg_spatial_alignment=[[-1,0,0],[0,-1,0],[0,0,1]],
                   physical_path='F(s,n)=Y0(1-S5(2s),n) for s<=1/2; F(s,n)=R Y1(S5(2s-1),R n) for s>=1/2; R=diag(-1,-1,1). Both middle positions equal X(n) since X(R n)=R X(n). Native scalar tests and the two-handed endpoint infimum are invariant under this fixed proper rotation.')
        save()
        spec=dict(cut=2,d=0.,lam=0.)
        for ix0,x in enumerate(options):
            V=paid('finite Fourier-Chebyshev representation of the actual mixed first position',lambda:real_modes(model,x))
            W,records=paid('combine the saved physical second-order channels',lambda:add_fields(old,x,q))
            geo=Geometry(model,V,W,axis,modes)
            grids=[paid('actual whole-chart two-jets on both material conjugates',lambda rule=u:geo.grid(rule)) for u in opt['grids']]
            nv=len(modes)+3;dim=1+6*nv
            # Scale the first field by a physical size on the training grid. The scale and every seed are saved.
            vsize=max(np.linalg.norm(grids[0][0].V[:,0],axis=1).max(),1.e-8)
            for start in opt['target_displacements']:
                l=float(start/vsize);p=np.zeros((5,dim));p[1,0]=l
                for side in (0,1):
                    j=1+3*(side*nv+len(modes));p[2,j:j+9]=np.eye(3).ravel()*l*l
                control=np.zeros_like(p);st=dict(mixed_ratio=x,start_displacement=start,base=p.tolist(),free=control.tolist(),
                    first=V,second=W,available_second_interactions=records,accepted=0,trials=[])
                doc['branches'].append(st);save()
                def observe(c):
                    return [read(g,p,c,spec,opt['train_loads'],opt) for g in grids[:2]]
                def merit(obs):
                    vals=[r['score'] for r in obs]
                    return max(vals)+.17*sum(vals)/len(vals)
                try:
                    obs=paid('first physical seed on the two native grids',lambda:observe(control))
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                    st['status']='singular initial trial';st['error']=repr(e);save();continue
                best=merit(obs);st.update(start_metrics=[r['metrics'] for r in obs],status='physical continuation');save()
                for j,order in enumerate(opt['orders']):
                    base_ids=np.arange(nv)
                    scalar=np.r_[nv-3:nv,np.roll(base_ids,-j*7)]
                    scalar=list(dict.fromkeys(map(int,scalar)))[:opt['columns_per_leg']]
                    cols=np.array(scalar+[i+nv for i in scalar])
                    def assemble():
                        eq=[read(g,p,control,spec,opt['train_loads'],opt,order,cols) for g in grids[:2]]
                        return sum(r[1] for r in eq),sum(r[2] for r in eq)
                    h,rhs=paid('all material, two-fundamental-form and ordered contact derivatives',assemble)
                    sc=np.maximum(.01,np.sqrt(np.maximum(0.,np.diag(h))))
                    v=solve(h/sc[:,None]/sc[None,:]+opt['ridge']**2*np.eye(len(sc)),rhs/sc,assume_a='pos')/sc
                    v*=min(1.,opt['trust']/max(1.e-15,np.max(abs(v))))
                    indices=np.r_[0,(1+3*cols[:,None]+np.arange(3)).ravel()]
                    choice=None
                    for mult in opt['scales']:
                        trial=control.copy();trial[order,indices]+=mult*v;row=dict(order=order,scale=mult)
                        try:
                            rr=paid('two actual nonlinear endpoints, metrics and balls after a Cartesian trial',lambda:observe(trial))
                            score=merit(rr);row.update(score=score,metrics=[r['metrics'] for r in rr])
                            if score<best:choice=trial,rr;best=score;row['improved']=True
                        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:row['error']=repr(e)
                        st['trials'].append(row)
                    if choice is not None:
                        control,obs=choice;st.update(free=control.tolist(),accepted=st['accepted']+1)
                    save()
                # Keep the given polynomials separately. Building their exact dyadic sum from two rounded
                # arrays avoids silently replacing the actual endpoint with a different binary function.
                full=list(p)+list(control)
                C,B,R=grids[-1];coef=p.sum(axis=0)+control.sum(axis=0)
                reg=paid('actual held two-hand optimal weight proposals',lambda:registration(C.six(coef)[:,0],B.six(coef)[:,0],rounds=opt['rounds']))
                pair=paid('terminal diameter proposal on all held material labels',lambda:edges(int(np.argmax(pdist(B.six(coef)[:,0]))),len(C.labels)))
                cert=paid('entire occupied initial body, directed two-handed material witnesses and terminal extent',
                          lambda:directed(geo,full,C,reg,opt,pair))
                values=paid('held-out true two-jet and ball rows at the conservative whole initial diameter',
                            lambda:read(grids[-1],p,control,spec,opt['held_loads'],opt,whole=Q(cert['diameter_upper'])))
                st.update(status='returned',endpoint=cert,held=values,score=best,
                    sampled_moments_only=True,strict_unlabelled_image_gap=Q(cert['image_gap'])>0)
                save();say('TWO_MERIDIAN_PHYSICAL_RETURN',ix0,x,start,st['accepted'],values['metrics'],
                         cert['diameter_upper'],cert['lower_ratio'])
        doc['status']='actual new physical initializations and their complete saved updates returned'
    except Exception as ex:doc.update(status='interrupted with completed fields retained',reason=repr(ex));raise
    finally:save();say('TWO_MERIDIAN_PHYSICAL_EXCLUSIVE_NS',doc['exclusive_science_ns'])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','static','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.static,a.out)
