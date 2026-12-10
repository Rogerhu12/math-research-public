"""Finite physical metric cones on the returned registered torus and its frozen first metric."""
from pathlib import Path
import json
import numpy as np
from flint import arb, ctx
from scipy.optimize import linprog
from affine_conformal_rows import Periods
from actual_integrable_bent_cylinder_torus_step import points, unique_rows, sample_disks, distances, report
from finite_cylindrical_world_cones import spectrum, shape
from protect_tensor_peaks_and_move_actual_marked_periods import (
    DEN, curve, install, jets, signed_rows, harmonic, contraction, terminal_budget)
from joint_true_first_metric import R as old_radius, CENTERS as old_centers, gram, material_tangents
from true_fixed_tensor_on_compact_contact_material_charts import required_marks, d2
from fractions import Fraction


def pullback_six(Y, chart):
    jac = np.eye(2)[None] + chart[:, 1:3]
    second = Y[:, [3, 4, 4, 5]].reshape(-1, 2, 2, 3)
    h = np.einsum('pia,pjb,pabk->pijk', jac, jac, second, optimize=True)
    return np.concatenate((Y[:, :1], jac @ Y[:, 1:3],
                           h[:, [0, 0, 1], [0, 1, 1]] + chart[:, 3:] @ Y[:, 1:3]), axis=1)


def inherited(p):
    B, _, saved, broad, cache_error = install(p)
    record = json.loads((p/'whole_physical_and_true_material_step_toward_the_single_frozen_first_surface_metric.json').read_text())
    bank = np.load(p/'joint_normal_and_positive_material_chart_against_the_true_initial_gram.npz')
    if (B.bound['run'] != 48488461370 or broad['physically_selected'] != 11 or record['physical_parent'] != 11
            or int(bank['broad_parent']) != 11 or int(bank['denominator']) != DEN
            or float(bank['radius']) != old_radius or not np.array_equal(bank['centers'], old_centers)):
        raise ArithmeticError('frozen first metric or preceding physical registration')
    world, material = bank['world'], bank['material']
    if world[0].any() or material[0].any():
        raise ArithmeticError('first surface changed')
    i = record['selected']; gain = record['gains'][i]
    tangent_error = 0.; second_error = 0.
    if i:
        raw = B.jets
        def registered(t, q):
            w = gain*curve(world, t, bank['clock'])
            chart = jets(q, old_centers, old_radius) @ (gain*curve(material, t, bank['clock']))
            moved = (q + chart[:, 0]) % 1
            Y = raw(t, moved) + jets(moved, old_centers, old_radius) @ w
            return pullback_six(Y, chart)
        # Check the two complete first jets against the previous program's separate chain.
        q = points((9, 11), .137)
        t = .713
        before = material_tangents(B, t, q, jets(q, old_centers, old_radius),
                                   gain*curve(world, t, bank['clock']), gain*curve(material, t, bank['clock']))
        after = registered(t, q)
        tangent_error = float(np.max(abs(before-after[:,1:3])))
        if tangent_error > 2e-10:
            raise ArithmeticError('registered continuation tangent mismatch')
        def audit(eps):
            h = [(registered(t,(q+eps*v)%1)[:,1:3]-registered(t,(q-eps*v)%1)[:,1:3])/(2*eps) for v in np.eye(2)]
            aim = after[:,[3,4,4,5]]
            return float(np.max(abs(np.stack(h,axis=1).reshape(-1,4,3)-aim))/(1+np.max(abs(aim))))
        second_error = min(audit(4e-6),audit(8e-7))
        if second_error > 5e-4:raise ArithmeticError(('registered second-jet audit',second_error))
        B.jets = registered
    B.endpoint = dict(B.endpoint, image=record['terminal_image'][i])
    return B, saved, record, i, [cache_error,tangent_error,second_error]


def cone_values(U, D, v, sign):
    a = np.einsum('pi,pij->pj', v, U)
    d = np.einsum('pi,pij->pj', v, D)
    upper = sign == 1
    f = np.where(upper, np.sum((a+d)**2,axis=1)-1, 1-np.sum(a*a+2*a*d,axis=1))
    return f, np.where(upper[:,None], a+d, -a)


def eigen_cones(U, D):
    A = U+D
    upper = gram(A)
    lower = gram(U) + U@D.swapaxes(-1,-2) + D@U.swapaxes(-1,-2)
    l,V = np.linalg.eigh(lower);u,W = np.linalg.eigh(upper)
    return np.stack((1-l[:,0],u[:,1]-1),axis=1), np.stack((V[:,:,0],W[:,:,1]),axis=1)


def solve_knot(B,t,centers,radius,blocked,q,b,H,hq,hb,hgrid,H0,A0,gq,gb):
    n=len(centers); nvar=3*n
    if t==0:return np.zeros((n,3)),[0.,0.,0,0,0.]
    Y=B.jets(t,q); L=np.linalg.inv(np.linalg.cholesky(H)); U=L@Y[:,1:3]; E=L@b[:,1:3]
    axes=np.tile(np.eye(3),(n,1))
    P,area,J=harmonic(B.jets(t,hq),np.repeat(hb,3,axis=2),axes,hgrid)
    target=np.r_[contraction(P,H0),np.log(A0/area)]
    geom,G=signed_rows(B.jets(t,gq),np.repeat(gb,3,axis=2),axes,B.g['fun'],float(B.cap)/10,120)
    scales=np.full(nvar,.005)
    if t==1:scales[np.repeat(blocked,3)]=0.
    baselines, _ = eigen_cones(U, np.zeros_like(U)); orig=baselines.max()
    # q = physical control, rho = upper bound for both spectral defects, z = common fraction of the H and area step.
    shape_rows=np.column_stack((G*scales,np.zeros((len(G),2))))
    eq=np.column_stack((J*scales,np.zeros(3),-target))
    rhs=np.maximum(.9994, geom+2e-8)-geom
    rows=[shape_rows];bounds=[rhs];x=np.zeros(nvar);pred=orig;best=(orig,0.,x.copy(),0);loops=0
    bound=[(-1.,1.)]*nvar+[(0.,orig+1e-7),(0.,.8)]
    for loops in range(7):
        c=(x*scales).reshape(n,3);D=E@c
        values,vec=eigen_cones(U,D)
        ids=np.argsort(values.ravel())[-72:];p,sg=np.unravel_index(ids,values.shape)
        v=vec[p,sg]
        f,k=cone_values(U[p],D[p],v,sg)
        j=(2*np.einsum('pi,pij->pj',v,E[p])[:,:,None]*k[:,None,:]).reshape(len(p),-1)*scales
        rows.append(np.column_stack((j,-np.ones(len(j)),np.zeros(len(j)))))
        bounds.append(j@x-f)
        lp=linprog(np.r_[np.zeros(nvar),1.,-.009],A_ub=np.vstack(rows),b_ub=np.concatenate(bounds),
                   A_eq=eq,b_eq=np.zeros(3),bounds=bound,method='highs')
        if not lp.success:break
        x=lp.x[:nvar];pred=lp.x[-2];progress=lp.x[-1]
        measured=eigen_cones(U,E@(x*scales).reshape(n,3))[0].max()
        if measured-.009*progress < best[0]-.009*best[1]:
            best=(measured,progress,x.copy(),loops+1)
        if measured<=pred+1e-6:break
    return (best[2]*scales).reshape(n,3),[orig,best[0],best[1],loops+1,best[3]]

def prices(B,points_,times,centers,radius,clock,wi,gains):
    phi=jets(points_,centers,radius)
    H=gram(B.jets(0.,points_)[:,1:3]);old=B.oldref.at(points_)
    peaks=np.zeros((len(gains),2));other=np.zeros_like(peaks);where=np.zeros((len(gains),2,3))
    for t in times:
        base=B.jets(t,points_)[:,1:3];delta=phi[:,1:3]@curve(wi,t,clock)
        for a,g in enumerate(gains):
            T=base+g*delta; z=spectrum(T,H)[0];other[a]=np.maximum(other[a],spectrum(T,old)[0].max(axis=0))
            for k in range(2):
                i=int(z[:,k].argmax())
                if z[i,k]>peaks[a,k]:peaks[a,k]=z[i,k];where[a,k]=[t,*points_[i]]
    return peaks,other,where


def main():
    ctx.prec=173;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    B,saved,previous,incoming,cache_error=inherited(p)
    active=np.asarray(previous['active']).reshape(-1,3)
    centers=unique_rows(np.vstack((old_centers,np.rint(128*active[:,1:]).astype(np.int64)%128/128)))
    radius=3/16;marks=required_marks(B)
    blocked=np.asarray([any(d2(tuple(map(Fraction,c)),m)<=Fraction(3,16)**2 for m in marks) for c in centers])
    q=unique_rows(np.vstack((points((43,49),.451),saved['material_sites'][::5],active[:,1:],sample_disks(B.patches,19))))
    gq=unique_rows(np.vstack((points((41,47),.239),B.g['q'][::4],sample_disks(B.patches,25))))
    hgrid=(35,39);hq=points(hgrid)
    b,hb,gb=[jets(x,centers,radius) for x in (q,hq,gq)]
    H=gram(B.jets(0.,q)[:,1:3]);P0=Periods(B.jets(0.,hq)[:,1:3].reshape(*hgrid,2,3))
    c0=sorted(set(B.ts[::9])|set(active[:,0])|set(B.ts[[0,1,2,3,23,77,139,140,144,164,168,191,192,193,194,195,291,327,-1]]))
    clock=np.unique(np.r_[c0,(np.arange(29)+.751)/29])
    wire=[];stats=[]
    for t in clock:
        v,diagnosis=solve_knot(B,t,centers,radius,blocked,q,b,H,hq,hb,hgrid,P0.H,P0.density.mean(),gq,gb)
        wire.append(np.rint(DEN*v).astype(np.int64));stats.append(diagnosis)
    wi=np.asarray(wire)
    if wi[0].any() or wi[-1,blocked].any():
        raise ArithmeticError('initial tensor or endpoint labels moved')
    np.savez_compressed(o/'finite_world_cone_controls_relative_to_the_fixed_first_metric.npz',clock=clock,ticks=wi,centers=centers,
                        radius=radius,denominator=DEN,registered_prefix=incoming,blocked=blocked)
    gains=[0.,1.,.5,.25,.125,.0625];working_times=np.unique(np.r_[clock,B.ts[::4],(np.arange(77)+.241)/77])
    work,work_old,where=prices(B,q,working_times,centers,radius,clock,wi,gains)
    possible=[0]+[i for i in range(1,len(gains)) if work[i].max()<work[0].max()-1e-8]
    ht=np.unique(np.r_[saved['period_times'],clock,(np.arange(47)+.327)/47])
    g=(47,53);hq=points(g);hb=jets(hq,centers,radius);P0=Periods(B.jets(0.,hq)[:,1:3].reshape(*g,2,3))
    HH=[];area=[]
    for t in ht:
        F=B.jets(t,hq)[:,1:3];d=hb[:,1:3]@curve(wi,t,clock)
        pset=[Periods((F+gains[i]*d).reshape(*g,2,3)) for i in possible]
        HH.append([u.H for u in pset]);area.append([u.density.mean() for u in pset])
    HH=np.asarray(HH);area=np.asarray(area)
    harmonics={str(i):[float(distances(HH[:,j],P0.H).max()),float(np.abs(np.log(area[:,j]/P0.density.mean())).max())] for j,i in enumerate(possible)}
    eligible=[i for i in possible if harmonics[str(i)][0]<=harmonics['0'][0]+2e-8]
    qq=unique_rows(np.vstack((q,saved['material_sites'],points((61,67),.371))))
    tt=np.unique(np.r_[saved['reference_times'],clock,(np.arange(97)+.853)/97])
    peaks,old,at=prices(B,qq,tt,centers,radius,clock,wi,[gains[i] for i in eligible])
    ids=[i for j,i in enumerate(eligible) if i and peaks[j].max()<peaks[0].max()-1e-8]
    geo=unique_rows(np.vstack((gq,points((57,65),.391),sample_disks(B.patches,43))));bg=jets(geo,centers,radius)
    gs=np.unique(np.r_[B.ts,ht,(np.arange(79)+.352)/79])
    costs={i:np.zeros(4) for i in [0,*ids]};failed={};worst={i:np.zeros((4,3)) for i in costs}
    if ids:
        for t in gs:
            F=B.jets(t,geo);d=bg@curve(wi,t,clock)
            for i in costs:
                if i in failed:continue
                try:
                    vals=shape(F+gains[i]*d,B.g['fun'],float(B.cap)/10)[0]
                except (ArithmeticError,np.linalg.LinAlgError) as exc:
                    failed[i]=[t,str(exc)];continue
                if not np.isfinite(vals).all():raise ArithmeticError('nonfinite physical screen')
                for k in range(4):
                    j=int(vals[:,k].argmax())
                    if vals[j,k]>costs[i][k]:costs[i][k]=vals[j,k];worst[i][k]=[t,*geo[j]]
                if costs[i].max()>=1:failed[i]=[float(t),float(costs[i].max())]
    terminal=terminal_budget(wi[-1],centers,radius)
    image=[str((arb(B.endpoint['image'])-g*terminal).lower()) for g in gains]
    final=[i for i in ids if i not in failed and costs[i].max()<1 and arb(image[i])>0]
    selected=min(final,key=lambda i:peaks[eligible.index(i)].max()) if final else 0
    answer=dict(origin=B.bound,initial_world=11,incoming_registration=incoming,old_product=B.oldref.sha,
        unchanged_Dcap=str(B.cap),unchanged_signed=B.endpoint['signed'],world_image_bounds=image,cache_audit=cache_error,
        control_shape=list(wi.shape),contacts_per_exchange=72,exchange_knot_diagnostics=stats,working=[len(working_times),len(q)],
        gains=gains,working_peaks=work.tolist(),working_old_product=work_old.tolist(),period_times=len(ht),period_and_area=harmonics,
        independently_measured=eligible,independent_grid=[len(tt),len(qq)],fixed_initial_metric_peak=peaks.tolist(),
        old_product_peak=old.tolist(),active=at.tolist(),passed_held_metrics=ids,geometry_grid=[len(gs),len(geo)] if ids else [0,0],
        geometry={str(k):v.tolist() for k,v in costs.items()} if ids else {},geometry_locations={str(k):v.tolist() for k,v in worst.items()} if ids else {},
        failures=failed,physically_eligible=final,selected=selected)
    report(o,'finite_world_cone_exchange_on_the_registered_return_and_its_immutable_first_metric.json',answer)
    print('finite cone exchange against the same physical first metric',answer,flush=True)


if __name__=='__main__':main()
