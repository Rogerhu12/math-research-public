"""Change the polar clipping width of one fixed complete carrier and solve whole-domain prices on the resulting shapes."""
import json
import sys
from pathlib import Path

import numpy as np

import strong_polar_source as polar
import complete_geometry_proposal as old
from complete_frozen_world import CompoundedCarrier, read
from curved_material_quadratic import ReciprocalDerivatives, make_rows, radial_mesh
from curved_green_stress import new_price
from curved_pressure_exchange import Capture, sample_metrics, window, transform
from joined_material import member
from open_orbit_green import OrbitFields
from whole_round_green import closed_test


def bank(q):
    return OrbitFields(q['centers'],q['radii'],q['components']),q['c']


def hidden_height(r,theta):
    """True unclipped inner height on the constant-radial-coefficient part."""
    k=.0875
    u,v=np.cos(theta),np.sin(theta)
    U,V=polar.Uvalues(r*u,r*v)
    X,Z=polar.Uvalues(k*u,k*v)
    dx,dz=U-X,V-Z
    a,R=polar.A,polar.R
    return (-.003+a*k*k*(u*u-v*v)+2*R*a*a*k*k/(1+a*a*k*k)
            +2*a*k*(u*dx-v*dz)/(1-a*a*k*k)+.16*(dx*dx+dz*dz))


def material_feet(theta,target):
    theta,target=np.broadcast_arrays(theta,target)
    lo=np.full(theta.shape,.0951);hi=np.full(theta.shape,.58)
    if np.any(hidden_height(lo,theta)>=target) or np.any(hidden_height(hi,theta)<=target):
        raise ArithmeticError('polar transition is not bracketed')
    for _ in range(50):
        mid=(lo+hi)/2
        left=hidden_height(mid,theta)<target
        lo=np.where(left,mid,lo);hi=np.where(left,hi,mid)
    r=(lo+hi)/2
    if np.max(abs(hidden_height(r,theta)-target))>5.e-16:
        raise ArithmeticError('polar transition reconstruction')
    return np.column_stack((r.ravel()*np.cos(theta).ravel(),r.ravel()*np.sin(theta).ravel()))


def lower_support(L):
    v=L-.04
    return .339*(.530*(.04**2/7+.04*v/2+v*v/2)+v**4/50)


def moved_polar(model,xy):
    parts=[]
    for i in range(0,len(xy),4000):
        x,z=xy[i:i+4000].T
        parts.append(model.move(model.base.polar_patch(x,z)))
    return np.concatenate(parts)


def compare_transition(model,e,base_d):
    polar.DEL=e
    # Vary both material directions through the physical layer and keep its outer endpoints.
    tt,zz=np.meshgrid(np.linspace(0,np.pi/2,145),np.linspace(-1.08,1.08,111),indexing='ij')
    xy=material_feet(tt,e*zz)
    r=np.linalg.norm(xy,axis=1)
    enclosure=r*(1+2*polar.R*polar.A)+polar.C*r**3
    # A ray in the U chart also admits the smaller coordinatewise estimate below. Its
    # squared radius has positive radial derivative here, checked using the explicit Jacobian.
    u,v=xy.T/r
    U,V=polar.Uvalues(*xy.T)
    bound_x=r*abs(u)*(1+2*polar.R*polar.A+3*polar.C*r*r)
    bound_z=r*abs(v)*(1-2*polar.R*polar.A/(1+polar.A**2*r*r)+3*polar.C*r*r)
    enclosure=np.minimum(enclosure,np.hypot(bound_x,bound_z))
    good=enclosure<lower_support(float(model.base.L))-1e-6
    if np.count_nonzero(good)<.96*len(r):
        raise ArithmeticError(('uncertified polar domain',float(enclosure.max()),float(good.mean())))
    xy=xy[good];thetas=tt.ravel()[good];normalized=zz.ravel()[good]
    W=moved_polar(model,xy)
    g=sample_metrics(W)
    lo,hi=window([g])
    win=int(np.argmax(g[1]))
    curv=float(g[1][win])
    data=dict(width=e,material_count=len(W),admitted_fraction=float(good.mean()),d_low=lo,d_high=hi,
              max_curvature=curv,worst_xy=xy[win].tolist(),worst_beta=float(thetas[win]),
              worst_b_over_e=float(normalized[win]),base_d=base_d)
    return data,xy[win],W[win]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root,cfg['parent_member'])) as f:base={k:f[k] for k in f.files}
    model=CompoundedCarrier(base,base)
    model.base.waist.inverse_k=ReciprocalDerivatives(model.base.waist)
    for j in range(1,5):
        model.orbits.append(bank(read(root,cfg['end_archive'],f'accepted-single-model-three-screen-step-{j:02d}.npz')))
    q19=read(root,cfg['nineteenth_archive'],'accepted-recovered-Riesz-five-price-nineteenth-world-map.npz')
    last=bank(q19);model.orbits.append(last)
    d=float(q19['d']);J=q19['newJ']
    if abs(float(J[-1])-.039988186585844104)>1e-13:raise ArithmeticError('wrong physical parent')
    meshes=[]
    for j in range(2):
        z=read(root,cfg['end_archive'],f'single-frozen-sphere-most-recent-closed-state-{j}.npz')
        z['W6']=transform(z['W6'],last[0],float(model.base.L),last[1]);z['V']=z['W6'][:,0]
        coords=read(root,cfg['fourteen_archive'],f'single-frozen-fourteenth-carrier-material-coordinates-and-physical-jets-{j}.npz',['material_two_coordinates'])['material_two_coordinates']
        # Mesh shapes are stored with the six-jet and ambient dimensions on the source archives.
        offset=int(np.prod(z['strip_shape'][:2])+np.prod(z['side_shape'][:2]))
        xy=coords[offset:];rr=np.linalg.norm(xy,axis=1)
        active=rr>.0951
        bb=np.full(len(xy),-1.)
        bb[active]=hidden_height(rr[active],np.arctan2(xy[active,1],xy[active,0]))
        ids=np.flatnonzero(active&(abs(bb)<=max(cfg['widths'])*1.01))
        if len(ids)<1:raise ArithmeticError(('no polar labels',j,offset,z['cap_shape'],coords.shape))
        polar.DEL=.00012
        check=moved_polar(model,xy[ids])
        errs=np.max(abs(check-z['W6'][offset+ids]),axis=(0,2))
        if max(errs[:3])>5e-9 or max(errs)>8e-7:raise ArithmeticError(('registered parent',j,errs))
        meshes.append((z,offset+ids,xy[ids]))
    history=[];xs=[];ws=[]
    def save():
        (out/'actual-polar-width-and-whole-prices.json').write_text(json.dumps(history,indent=2))
        if xs:np.savez_compressed(out/'actual-transition-witnesses-at-every-physical-width.npz',xy=xs,W6=ws,widths=cfg['widths'][:len(xs)])
    for e in cfg['widths']:
        item,xy,W=compare_transition(model,e,d)
        xs.append(xy);ws.append(W);history.append(item);save()
        if e==.00012:item['closed']=J[:2].tolist()
        else:
            vals=[]
            for j,(z,idx,mxy) in enumerate(meshes):
                trial=z['W6'].copy();trial[idx]=moved_polar(model,mxy)
                inputs=old.new_objectives(z,trial)
                val,*_=closed_test(dict(z,**inputs),cfg['rows'][j],8.,cfg['aliases'][j],True)
                vals.append(float(val))
            item['closed']=vals
        save();print('REAL_REGISTERED_POLAR_WIDTH_AND_TWO_CLOSED_PRICES',json.dumps(item),flush=True)
    # Select one large, nonidentical physical input even if a monotone step was not obtained.
    positive=[m for m in history[1:] if m['d_high']>d+1e-5]
    chosen=min(positive,key=lambda m:max(np.array(m['closed'])/J[:2])) if positive else max(history[1:],key=lambda m:m['d_high'])
    polar.DEL=chosen['width']
    grid=read(root,cfg['extrema_archive'],'jointly-enriched-and-compactly-registered-Q2-world-Green-and-complementary-field.npz')
    radial=[(k,grid[k]) for k,_ in radial_mesh(True)]
    atlas=Capture(model,cfg['speed_coefficients'])
    rows,n,waist,tail,report=make_rows(atlas,grid['angles'],radial,3)
    actual=new_price(rows,n,waist,tail)
    blocks=[q[-2] for q in atlas.rows]
    ranges=[sample_metrics(np.concatenate(blocks[k:k+180])) for k in range(0,len(blocks),180)]
    low,up=window(ranges)
    chosen.update(enriched_J=float(actual),enriched_n=n,enriched_geometry_window=[low,up],
                  enriched_ratio=float(actual/J[-1]),parent_enriched_J=float(J[-1]))
    save()
    np.savez_compressed(out/'selected-nonidentical-polar-material-and-reproducible-parent.npz',
                        width=polar.DEL,parent_archive=cfg['nineteenth_archive'],closed=chosen['closed'],enriched=actual,
                        transition_xy=chosen['worst_xy'],window=[low,up],n=n)
    print('REPRICED_ENRICHED_WHOLE_CURVED_WORLD_AT_A_NEW_POLAR_WIDTH',json.dumps(chosen),flush=True)


if __name__=='__main__':
    main()
