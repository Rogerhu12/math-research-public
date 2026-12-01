"""Grow the three certified signed-ratio seeds on their three frozen binary metrics, from an exact reference endpoint."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from math import comb
from pathlib import Path
from time import monotonic_ns

import numpy as np
from scipy.linalg import solve
from r935_missing_regular_harmonics_at_the_certified_double_octic import inputs
from r935_the_complete_two_legged_binary_octic_for_the_simultaneous_meridians import (
    Geometry, End, add_fields, real_modes, cheb_range)
from r935_the_bounded_high_order_response_of_the_two_actual_secondary_bodies import read, Piece, displacement
from r935_directed_endpoints_of_the_two_affine_reproducing_spherical_paths import both_ends
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F, I, prange, ceiling_sqrt
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native


def reference_diameter(model, axis, tiles):
    a,b,d = [F(model[k]) for k in ('a','b','d')]
    U = [b,1-b+a-d,-a+3*d,-2*d]
    scale = max(F(axis[0])**2, F(axis[1])**2)
    poly = [scale*x for x in U]+[Q(0)]
    for i,c in enumerate(U):
        poly[i+1] -= scale*c
    poly[1] += F(axis[2])**2
    cells = [(Q(i,tiles),Q(i+1,tiles)) for i in range(tiles)]
    umin = min(prange(U,l,r).a for l,r in cells)
    if umin<=0:
        raise ValueError('the reference radial factor did not verify positive')
    hi = max(prange(poly,l,r).b for l,r in cells)
    return 2*ceiling_sqrt(hi), umin



def third_moment(model, axis, V, tile_counts):
    # Divide the real circular-coordinate harmonic moment derivative by pi*det(L).
    # The subsequent fixed pi rotation only reverses its sign.
    a,b,d=[F(model[k]) for k in ('a','b','d')]
    coeff=[b,0,1-b+a-d,0,-a+3*d,0,-2*d]
    deriv=[i*c for i,c in enumerate(coeff) if i]
    trig={(j,k,t):list(map(F,p)) for j,row in enumerate(V) for k,t,p in row if k in (2,3,4)}
    keys=[(0,2,0),(0,4,0),(1,2,1),(1,4,1),(2,3,0)]
    if any(k not in trig for k in keys):raise ValueError('missing cubic moment harmonic')
    px,py,pz=[1/F(ax)**2 for ax in axis]
    bounds=[]
    for tiles in tile_counts:
        total=I(0)
        for i in range(tiles):
            l=Q(2*i,tiles)-1;r=l+Q(2,tiles)
            z=I(l,r);S=1-z.sq();U=prange(coeff,l,r)
            if U.a<=0:raise ArithmeticError('nonpositive cell radius in the cubic moment')
            Up=prange(deriv,l,r)
            X2,X4,Y2,Y4,H=[cheb_range(trig[key],l,r) for key in keys]
            horiz=S*((px*X2-py*Y2)+S*(px*X4+py*Y4))
            vert=S*S*S*U*U.sqrt()*(-2*z*U+S*Up)*pz*H
            total+=(r-l)*((S*U).sq()*horiz-vert)*Q(1,2)
        bounds.append(dict(tiles=tiles,integral=[str(total.a),str(total.b)],strict=bool(total.a>0 or total.b<0)))
        if bounds[-1]['strict']:break
    return bounds


def time_hull(chart,p,corr,splits):
    # Whole native time, finitely many held labels, floating arithmetic.
    n=len(p)-1
    powers=[chart.L@(displacement(chart,v)[:,1:3]+displacement(chart,w)[:,1:3]) for v,w in zip(p,corr,strict=True)]
    powers[0] += chart.L@chart.X[:,1:3]
    bern=[sum(comb(i,j)/comb(n,j)*powers[j] for j in range(i+1)) for i in range(n+1)]
    gram=[]
    for k in range(2*n+1):
        q=sum(comb(n,i)*comb(n,k-i)/comb(2*n,k)*(bern[i]@bern[k-i].swapaxes(1,2))
              for i in range(max(0,k-n),min(k,n)+1))
        gram.append((q+q.swapaxes(1,2))/2)
    cells=[np.array(gram)]
    for _ in range(splits):
        children=[]
        for q in cells:
            l=[q[0]];r=[q[-1]]
            while len(q)>1:
                q=(q[1:]+q[:-1])/2
                l.append(q[0]);r.append(q[-1])
            children.extend((np.array(l),np.array(r[::-1])))
        cells=children
    lo,hi=1.,1.
    for q in cells:
        ev=np.linalg.eigvalsh(q)
        lo=min(lo,float(ev.min()));hi=max(hi,float(ev.max()))
    return dict(lower=lo,upper=hi,native_time_cells=len(cells),spatial_labels=len(chart.labels),directed=False)


def sparse_end(geo,powers,side):
    e=End(geo,powers,side)
    e.rad={k:v for k,v in e.rad.items() if any(v)}
    e.maxk=max([1]+[k for _,k,_ in e.rad])
    return e


def run(cfg,old,out,ray):
    start=monotonic_ns()
    excluded=0
    cost={}
    doc=dict(identity=cfg['identity'],task='physical ray',static=cfg['static'],ray=ray,rungs=[],qualified=False)
    def io(fn):
        nonlocal excluded
        t=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-t
    def pay(tag,fn):
        t=monotonic_ns();ex=excluded
        try:return fn()
        finally:
            row=cost.setdefault(tag,[0,0]);row[0]+=1;row[1]+=monotonic_ns()-t-(excluded-ex)
    def save():
        fee=monotonic_ns()-start-excluded
        doc.update(exclusive_science_ns=fee,costs={**cost,'other active work':[1,fee-sum(r[1] for r in cost.values())]})
        def write():
            p=out/'summary.tmp';p.write_text(json.dumps(doc,default=native,separators=(',',':'),allow_nan=False)+'\n')
            p.replace(out/'summary.json')
        io(write)
    def log(*v):io(lambda:print(*v,flush=True))
    io(lambda:out.mkdir(exist_ok=True,parents=True))
    try:
        opt=cfg['physical']
        lo,hi,sl,su=inputs(old,cfg)[ray]
        x=float((lo+hi)/2);q=float(np.sqrt(float((sl+su)/2)))
        sigma=float(Q(old['sigma']))
        axis=[1/np.sqrt(sigma+q),1/np.sqrt(sigma-q),1.]
        b,d=map(Q,old['binary_input']['center'])
        model=dict(a=float(Q(old['profile_a'])),b=float(b),d=float(d),modes=old['binary_input']['binary_modes'],
                   radial_degree=opt['field_degree'])
        data=dict(profile_a=model['a'],profile_b=model['b'],profile_d=model['d'],axis=axis,
                  definition='U=b+(1-b)x+a*x*(1-x)+d*x*(1-x)*(2*x-1); X=(ax R nx, ay R ny, nz)')
        digest=hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        D,umin=pay('exact binary reference occupancy and diameter bound',
                   lambda:reference_diameter(model,axis,opt['diameter_tiles']))
        V=pay('binary mixed first field from this actual ratio',lambda:real_modes(model,x))
        W,used=pay('combine the six actual polarized second fields at this ratio and q',lambda:add_fields(old,x,q))
        if len(used)!=6:raise ValueError('one or more polarized quadratic fields missing')
        moment=pay('directed first variation of the actual binary enclosed centered third moment',
                   lambda:third_moment(model,axis,V,opt['moment_tiles']))
        modes=[(j,k,s) for j in range(opt['free_radial']) for k in opt['free_angular'] for s in range(1+int(k>0))]
        geo=Geometry(model,V,W,axis,modes)
        grids=[pay('two-jets of the physical reference metric and moving analytic material fields',
                   lambda r=r:geo.grid(r)) for r in opt['grids']]
        # The physical initial chart is exactly X at every auxiliary load.
        # The moving leg is represented in the material frame rotated by pi, as in both_ends.
        for C,B,R in grids:
            C.V.fill(0);C.P.fill(0)
        nv=len(modes)+3;dim=1+6*nv;spec=dict(cut=2,d=0.,lam=0.)
        vmax=max(np.linalg.norm(grids[1][1].V[:,0],axis=1))
        if not vmax>0:raise ValueError('empty moving first velocity')
        doc.update(binary_centered_third_moment=moment,model=model,descriptor=data,frozen_binary_metric=digest,mixed_ratio=x,q=q,
                   certified_ray=old['mixed_roots'][ray],first=V,second=W,modes=modes,minimum_U=str(umin),
                   diameter_upper=str(D),max_train_velocity=vmax,
                   physical_clock='F(t,n)=R Y(t,R n), t in [0,1], R=diag(-1,-1,1); auxiliary leg zero is X at every t',
                   middle_center=old['binary_input']['center'],center_defects=old['binary_input']['gamma'])
        save()
        cor=np.zeros((5,dim));prev=0.
        def observe(p,y):
            return [read(g,p,y,spec,opt['train_loads'],opt,whole=D) for g in grids[:2]]
        def merit(obs):
            vals=[r['score'] for r in obs]
            return max(vals)+.17*np.mean(vals)
        for target in opt['displacements']:
            ell=target/vmax
            p=np.zeros_like(cor);p[1,0]=ell
            j=1+3*(nv+len(modes))
            p[2,j:j+9]=np.eye(3).ravel()*ell**2
            st=dict(displacement=target,ell=ell,accepted=0,trials=[],inherited_ell=prev,base=p)
            doc['rungs'].append(st);save()
            # Compare the previous higher coefficients with load-rescaled ones on this changed load,
            # retaining the actual lower-load accepted field even when the asymptotic predictor fails.
            proposals=[('retained',cor.copy())]
            if prev:
                pred=cor.copy()
                for order in (3,4):pred[order]*=(ell/prev)**order
                proposals.append(('scaled',pred))
            winner=None
            for name,y in proposals:
                try:
                    obs=pay('new-load physical prediction on both train grids',lambda:observe(p,y))
                    v=merit(obs)
                    if winner is None or v<winner[0]:winner=(v,name,y,obs)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                    st.setdefault('predictor_errors',{})[name]=repr(ex)
            if winner is None:
                st['status']='both physical predictions singular';save()
                continue
            best,name,cur,obs=winner
            st.update(predictor=name,start_metrics=[r['metrics'] for r in obs])
            for step,order in enumerate(opt['orders']):
                # Only the moving cubic/quartic Cartesian positions vary. Both initial metric and two-jet in load persist.
                ids=np.arange(nv)
                cols=nv+np.asarray(list(dict.fromkeys([nv-3,nv-2,nv-1,*np.roll(ids,-step*opt['stride']).tolist()]))[:opt['columns_per_step']])
                def normal():
                    rows=[read(g,p,cur,spec,opt['train_loads'],opt,order,cols,whole=D) for g in grids[:2]]
                    return sum(r[1] for r in rows),sum(r[2] for r in rows)
                H,rhs=pay('physical pullback, curvature, ordered contact and material rows',normal)
                sc=np.maximum(.015,np.sqrt(np.maximum(0,np.diag(H))))
                delta=solve(H/sc[:,None]/sc[None,:]+opt['ridge']**2*np.eye(len(sc)),rhs/sc,assume_a='pos')/sc
                trust=min(opt['trust'],opt['local_trust']*target**order)
                delta*=min(1.,trust/max(1.e-16,np.max(abs(delta))))
                ix=np.r_[0,(1+3*cols[:,None]+np.arange(3)).ravel()]
                best_trial=None
                for mul in opt['scales']:
                    y=cur.copy();y[order,ix]+=mul*delta
                    r=dict(order=order,scale=mul);st['trials'].append(r)
                    try:
                        val=pay('new true polynomial geometry after the complete proposed step',lambda:observe(p,y))
                        score=merit(val);r.update(score=score,metrics=[v['metrics'] for v in val])
                        if score<best:best_trial=(y,val,r);best=score
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:r['error']=repr(ex)
                if best_trial:
                    cur,obs,r=best_trial;r['accepted']=True;st['accepted']+=1
                st['free']=cur;save()
            prev,cor=ell,cur.copy()
            held=pay('separate held actual physical metric, curvature and ball observations',
                     lambda:read(grids[-1],p,cor,spec,opt['held_loads'],opt,whole=D))
            C,B,R=grids[-1]
            z0,z1=[Piece(c,p,cor,spec,1.,None,None) for c in (C,B)]
            cert=pay('entire fixed initial and moved terminal and both rigid components',
                     lambda:both_ends(sparse_end(geo,[np.zeros(dim)],0),sparse_end(geo,[*p,*cor],1),z0,z1,opt))
            Dold=Q(cert['diameter_upper']);Dnow=min(D,Dold)
            cert.update(diameter_upper=str(Dnow),lower_ratio=str(Q(cert['lower_ratio'])*Dold/Dnow),
                        image_gap=str(max(Q(0),(Q(cert['terminal_chord_lower'])-Dnow)/2)))
            hull=pay('finite-label entire native-time Bernstein Gram hull',lambda:time_hull(B,p,cor,opt['time_splits']))
            st.update(status='returned',free=cur,held=held,endpoint=cert,time_hull=hull,
                      short_load_image_witness=moment[-1]['strict'],
                      physical_initial=next(r for r in held['phases'] if r['leg']==0 and r['load']==0))
            save()
            log('TRUE_OCTIC_MIXED_RAY_RETURN',ray,digest,target,st['accepted'],held['metrics'],cert['lower_ratio'],cert['image_gap'])
        doc['status']='physical load ladder returned'
    except Exception as ex:
        doc.update(status='interrupted with all completed states retained',error=repr(ex));raise
    finally:
        save();log('TRUE_OCTIC_MIXED_RAY_EXCLUSIVE_NS',ray,doc['exclusive_science_ns'])


if __name__=='__main__':
    a=argparse.ArgumentParser()
    for k in ('config','static','out'):a.add_argument('--'+k,type=Path,required=True)
    a.add_argument('--ray',type=int,choices=range(3),required=True)
    v=a.parse_args()
    run(json.loads(v.config.read_text()),json.loads(v.static.read_text()),v.out,v.ray)
