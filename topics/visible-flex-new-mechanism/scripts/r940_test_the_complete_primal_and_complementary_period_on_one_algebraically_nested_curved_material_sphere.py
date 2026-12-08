"""Nested material functions and a common composite quadrature for a true whole-sphere Green and complementary flux pair."""
import json
import sys
from pathlib import Path
import numpy as np
from arclength_eighteenth import ArcAtlas, Windows
from complete_frozen_world import CompoundedCarrier,read
from curved_material_quadratic import ReciprocalDerivatives,angular_mesh,radial_mesh,make_rows,parts,fields,basis
from joined_material import member
from open_orbit_green import OrbitFields


def nodes(e):
    u=np.empty(2*len(e)-1)
    u[::2]=e;u[1::2]=.5*(e[:-1]+e[1:]);return u


def evaluation(old,pts,closed):
    j=np.clip(np.searchsorted(old,pts,side='right')-1,0,len(old)-2)
    x=(pts-old[j])/(old[j+1]-old[j])
    ids=2*j[:,None]+np.arange(3);n=2*(len(old)-1)
    if closed:ids%=n
    return ids,basis(x)[0]


def prolong(raw,x0,r0,x1,r1):
    nx=2*(len(x0)-1);old=np.vstack((raw[:-1].reshape(-1,nx),np.full((1,nx),raw[-1])))
    ids,coef=evaluation(x0,nodes(x1)[:-1],True)
    angular=np.einsum('rij,ij->ri',old[:,ids],coef)
    values=[];p=0
    for (k,ts),(kk,refined) in zip(r0,r1):
        if k!=kk:raise ArithmeticError('patch order changed')
        ids,w=evaluation(ts,nodes(refined)[:-1],False)
        values.append(np.einsum('ij,ijk->ik',w,angular[p+ids]))
        p+=2*(len(ts)-1)
    if p!=len(old)-1:raise ArithmeticError('missing polar row')
    return np.r_[np.concatenate(values).ravel(),raw[-1]]


def enriched_angles_and_radii(oldx,oldr,stats):
    hits=stats['largest_angular_cells'];ex=np.diff(oldx);N=len(ex)
    # Every other cell and the largest residual cells plus their two neighbouring cells. All old edges survive.
    angular=set(np.where(ex>.72*(2*np.pi/96))[0][::2])
    biggest=max(stats['per_chart'],key=lambda k:stats['per_chart'][k][0])
    for _,_,x,_ in hits:
        for y in (x,(-x)%(2*np.pi),(np.pi-x)%(2*np.pi),(np.pi+x)%(2*np.pi)):
            ii=np.searchsorted(oldx,y,side='right')-1
            angular.update((ii+h)%N for h in range(-2,3))
    xa=np.unique(np.r_[oldx,[.5*(oldx[i]+oldx[i+1]) for i in angular]])
    radial=[]
    for kind,edges in oldr:
        sel=set(range(0,len(edges)-1,1 if kind==biggest else 2))
        for _,k,_,t in hits:
            if k!=kind:continue
            j=np.searchsorted(edges,t,side='right')-1
            sel.update(i for i in range(j-2,j+3) if 0<=i<len(edges)-1)
        ee=np.unique(np.r_[edges,[.5*(edges[i]+edges[i+1]) for i in sel]])
        radial.append((kind,ee))
    return xa,radial


def common_identity(rows,u,v):
    oldgap=0.;newgap=0.;energy=0.;volume=0.
    for ids,V,B,w,A,area in rows:
        def grad(data):
            return np.einsum('nqik,ni->nqk',B,data[ids]-data[ids][:,:1],optimize=True)
        def norm2(X):
            return float(np.einsum('nqi,nqij,nqj,nq->',X,A,X,w,optimize=True))
        def gap(data):
            g=grad(data[0]);h=grad(data[1]);h[:,:,0]+=1
            Ah=np.einsum('nqij,nqj->nqi',A,h,optimize=True)
            rot=np.stack((-Ah[:,:,1],Ah[:,:,0]),axis=2)
            return norm2(g-rot)
        oldgap+=gap(u);newgap+=gap(v);energy+=norm2(grad(u[0])-grad(v[0]))+norm2(grad(u[1])-grad(v[1]))
        volume+=w.size
    err=oldgap-newgap-energy
    if abs(err)>2e-7*max(oldgap,newgap,1.):raise ArithmeticError(('joint primal-dual Galerkin orthogonality',oldgap,newgap,energy,err))
    return dict(quadrature_stations=int(volume),parent_trial_gap_squared=float(oldgap),
                refined_solved_gap_squared=float(newgap),resolved_primal_plus_flux_energy=float(energy),
                identity_error=float(err))


def side_extrema(model,root,cfg,added,d,out):
    """Find actual interior critical contacts on the declared smooth side; lower/upper bounds here are sampled."""
    from curved_pressure_exchange import sample_metrics, transform
    L=float(model.base.L);P=model.base.waist.period
    with np.load(member(root/str(cfg['restore'][0]['artifact_id']),'single-frozen-fourteenth-carrier-material-coordinates-and-physical-jets-1.npz')) as f:
        coord=f['material_two_coordinates'];sh=f['strip_shape'];side=f['side_shape'];beg=int(sh[0])*int(sh[1]);end=beg+int(side[0])*int(side[1])
    raw=read(root,cfg['end_archive'],'single-frozen-sphere-most-recent-closed-state-1.npz',['W6'])['W6'][beg:end]
    if added is not None:raw=transform(raw,added[0],L,added[1])
    world=abs(raw[:,0]);params=coord[beg:end].copy();params[:,0]/=P
    def scores(W):
        nn,kk,a,b,diam=sample_metrics(W)
        return np.column_stack((kk,diam,-10*(a-.005)/b))
    val=scores(raw)
    indices=[];keys=[]
    for k in range(3):
        picked=[]
        for i in np.argsort(-val[:,k])[:20000]:
            if picked and np.min(np.linalg.norm(world[picked]-world[i],axis=1))<.14:continue
            picked.append(int(i))
            if len(picked)>=12:break
        indices.extend(picked);keys.extend([k]*len(picked))
    center=params[indices]; keys=np.array(keys)
    initial=val[indices,keys].copy();history=[];records=[]
    ns=0
    for step in range(9):
        # The first region covers many fine raw cells. Later iterations halve the localization width.
        du=.0026*(.5**step);dt=.0038*(.5**step)
        dxy=np.stack(np.meshgrid(np.arange(-2,3)*du,np.arange(-2,3)*dt,indexing='ij'),axis=-1).reshape(-1,2)
        uv=(center[:,None,:]+dxy[None,:,:]).reshape(-1,2);uv[:,0]%=1.
        uv[:,1]=np.clip(uv[:,1],0.,1.)
        pair,index=np.unique(uv,axis=0,return_inverse=True)
        W=model.move(model.base.side_patch(P*pair[:,0],pair[:,1]));ns+=len(pair)
        allscore=scores(W)[index].reshape(len(keys),len(dxy),3)
        selected=np.argmax(allscore[np.arange(len(keys)),:,keys],axis=1)
        rid=np.arange(len(keys))*len(dxy)+selected
        center=uv[rid]
        current=allscore[np.arange(len(keys)),selected,keys]
        if step and np.any(current+2e-8<initial):raise ArithmeticError('actual extremum decreased on a grid containing its previous center')
        initial=current
        if step==8:records=W[index[rid]]
        history.append([float(max(current[keys==k])) for k in range(3)])
    best=history[-1];rupper=1/best[0]
    np.savez_compressed(out/'refined-interior-side-world-and-normal-contacts-of-the-current-physical-sphere.npz',
                        st=center*np.array([P,1.]),kind=keys,W6=records,attained=current,d=d,
                        upper_d_from_curvature=10*rupper,lower_d_from_radius=best[1],upper_d_from_support=-best[2])
    print('OFF_GRID_ACTUAL_SMOOTH_SIDE_EXTREMA',len(keys),ns,history[0],best,
          'FOCAL_MARGIN',10/d-best[0],'SAMPLED_DIAMETER_INTERVAL',best[1],min(10*rupper,-best[2]),flush=True)
    return dict(seeds=len(keys),probes=ns,stages=history,focal_margin=10/d-best[0],
                sampled_d_interval=[best[1],min(10*rupper,-best[2])])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root,cfg['parent_member'])) as f:base={k:f[k] for k in f.files}
    model=CompoundedCarrier(base,base);model.base.waist.inverse_k=ReciprocalDerivatives(model.base.waist)
    for j in range(1,5):
        q=read(root,cfg['end_archive'],f'accepted-single-model-three-screen-step-{j:02d}.npz')
        model.orbits.append((OrbitFields(q['centers'],q['radii'],q['components']),q['c']))
    actual=18;added=None
    if cfg.get('added_map'):
        q=read(root,cfg['stress_archive'],cfg['added_map'])
        model.orbits.append((OrbitFields(q['centers'],q['radii'],q['components']),q['c']));actual=19;added=model.orbits[-1]
    d=float(q['d'])
    offline=side_extrema(model,root,cfg,added,d,out)
    quality=json.loads(member(root/str(cfg['stress_archive']),'eighteenth-independent-primal-and-flux-cell-errors-1.json').read_text())
    data=read(root,cfg['chart_archive'],'eighteenth-arclength-complete-curved-sphere-fields-1.npz')
    x0=data['angles'];r0=radial_mesh(True)
    if any(not np.array_equal(rr,data[key]) for key,rr in r0):raise ArithmeticError('base material changed')
    x1,r1=enriched_angles_and_radii(x0,r0,quality)
    U0=tuple(prolong(data[key],x0,r0,x1,r1) for key in ('green','theta','stream','test'))
    win=Windows();atlas=ArcAtlas(model,cfg['speed_coefficients'],win)
    rows,n,waist,tail,summ=make_rows(atlas,x1,r1,3)
    if len(U0[0])!=n:raise ArithmeticError('nested material dimensions')
    U1=fields(rows,n,waist,tail)
    report=dict(off_grid_geometry=offline,physical_state=actual,n=int(n),coarse_fields_from_world_state=18,geometry=win.report(d),
                identical_material_coordinate_in_both_trial_spaces=True,
                parent_trial=parts(rows,*U0),refined_trial=parts(rows,*U1),identity=common_identity(rows,U0,U1))
    np.savez_compressed(out/'jointly-enriched-and-compactly-registered-Q2-world-Green-and-complementary-field.npz',
                        angles=x1,green=U1[0],theta=U1[1],stream=U1[2],test=U1[3],d=d,actual=actual,**dict(r1))
    path=out/'single-material-curved-hierarchical-Green-flux-verification.json'
    path.write_text(json.dumps(report,indent=2))
    print('ONE_PHYSICAL_CHART_NESTED_GALERKIN',json.dumps(report),flush=True)
    del rows
    win=Windows();atlas.window=win
    hold,nn,_,tt,_=make_rows(atlas,x1,r1,4)
    if tt!=tail or nn!=n:raise ArithmeticError('blind cubature changed finite functions')
    report.update(blind_geometry=win.report(d),blind_parent=parts(hold,*U0),blind_refined=parts(hold,*U1))
    path.write_text(json.dumps(report,indent=2))
    print('BLIND_NESTED_CURVED_FLUX',json.dumps({k:report[k] for k in ('blind_parent','blind_refined','blind_geometry')}),flush=True)


if __name__=='__main__':
    main()
