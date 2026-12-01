"""Select a real endpoint pair and reopen weak singular directions on the saved material history."""
import numpy as np
from scipy.spatial.distance import pdist
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import edges
from r935_all_returned_octic_curvatures_and_ordered_partners_at_their_original_material_times import historical_grid
from r935_affine_reproduction_and_normalized_spherical_controls_for_the_returned_octic_paths import singular_rows


def retained_grid(w,parent,held,stride):
    # Only the full-diameter return held these latest independent phase labels; the training evidence is separately archived.
    adapted=dict(parent,branches=[])
    for b in parent['branches']:
        full=b['whole'];blank=dict(anchor=full['anchor'],phases=[])
        adapted['branches'].append(dict(held=blank,at_whole_D=full))
    g,req=historical_grid(w,adapted,held,stride)
    n=len(parent['historical_requests'])
    req[:n]=[dict(r) for r in parent['historical_requests']]
    for r in req[n:]:r['origin']='paired_open_full_D'
    return g,req


def chord_seed(path,grid,controls,keep,fraction):
    a,b=grid[:2];z=[path.piece(c,None,controls,keep,1.,None,None).X[:,0] for c in (a,b)]
    old,new=map(pdist,z);D=max(old);sides=[(old,new,0,1),(new,old,1,0)]
    # Extension at the terminal end leaves the sampled initial diameter unchanged.
    # In the reverse ordering we extend the initial end; remeasure its entire diameter on that proposal.
    trials=[]
    for ref,mv,refside,side in sides:
        ij=edges(np.argmax(mv-ref),len(z[0]));i,j=ij
        d=z[side][i]-z[side][j];size=np.linalg.norm(d)
        if size<=1.e-10:continue
        target=np.linalg.norm(z[refside][i]-z[refside][j])+2*fraction*D
        deficit=max(0.,target-size)
        P=path.design(grid[side]);w=P[i,0]-P[j,0];norm=w@w
        if norm<=1.e-16:continue
        u=controls.copy();u[side,-1]+=deficit/norm*w[:,None]*(d/size)
        trials.append((deficit/np.sqrt(norm),u,dict(extended_leg=side,deficit=deficit,
            supplied_labels=grid[0].labels[ij].tolist(),sampled_initial_D=D,original_chord=size,requested_chord=target)))
    if not trials:return controls.copy(),dict(reason='no usable oriented chord')
    _,q,row=min(trials,key=lambda t:t[0]);return q,row


def reopen(path,grid,named,requests,controls,keep,order,ix,cfg):
    total=None;rhs=None
    def add(c,t):
        nonlocal total,rhs
        state=path.piece(c,None,controls,keep,t,order,ix)
        A,b=singular_rows(state,cfg['thin_weight'],cfg['thin_count'])
        if total is None:total=A;rhs=b
        else:total+=A;rhs+=b
    for side,c in enumerate(grid[:2]):
        for t in cfg['train_loads']:
            if t>0:add(c,t)
    # Each historical label chart includes all earlier sources and targets. Give the worst stretches
    # on that entire chart their own equations at their actual times, on both native legs.
    for side,t in sorted({(r['side'],r['load']) for r in requests if r['load']>0}):add(named[side],t)
    return total,rhs
