"""Compare the actual static initial curvature with its true diameter, then recover only its unresolved focal cells."""
import inspect
import json
import subprocess
from pathlib import Path

import numpy as np
from flint import ctx, arb
from scipy.optimize import minimize

import true_physical_subinterval_with_both_material_ports as window
import scale_the_actual_static_start_and_the_certified_physical_subpath as ramp
import three_true_anisotropic_slabs as slab
from selected_static_initial_torus_with_true_motion_marks import ID, ZIP

reg=window.reg
end=window.end
OUT='directed_true_diameter_and_focal_response_of_the_static_initial_torus_of_the_shortened_movie.json'


def six(P,q,b,order):
    vals=reg.Basis(np.atleast_2d(q)%1.,*reg.SH,order).jets(P/reg.DEN)
    return reg.rational_jets(vals,b)


def curv(Y):
    A=Y[:,1:3]
    N=np.cross(A[:,0],A[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    B=np.einsum('nai,ni->na',Y[:,[3,4,4,5]],N).reshape(-1,2,2)
    W=np.linalg.inv(np.linalg.cholesky(A@A.swapaxes(1,2)))
    lam,v=np.linalg.eigh(W@B@W.swapaxes(1,2))
    k=np.argmax(abs(lam),axis=1);ar=np.arange(len(k))
    return abs(lam[ar,k]),np.einsum('ni,nij->nj',v[ar,:,k],W)


def parity_point(P,b,q,v):
    x,u,w,uu,uw,ww=[np.array(end.at(P,q,reg.DEN,z),object) for z in
                        ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    v=np.array([arb(float(t)) for t in v],object);b=np.asarray(b,object)
    a=v[0]*u+v[1]*w;z=v[0]**2*uu+2*v[0]*v[1]*uw+v[1]**2*ww
    h=x@x;B=b@b;d=1-2*(b@x)+B*h;Y=(x-h*b)/d
    def first(e):
        hh=2*(x@e);dd=-2*(b@e)+B*hh
        return (e-hh*b-dd*Y)/d,dd
    p,_=first(u);q1,_=first(w);y,dd=first(a)
    hh=2*((a@a)+(x@z));dd2=-2*(b@z)+B*hh
    acc=(z-hh*b-dd2*Y-2*dd*y)/d
    n=np.array([p[(k+1)%3]*q1[(k+2)%3]-p[(k+2)%3]*q1[(k+1)%3] for k in range(3)],object)
    return (abs(n@acc)/((n@n).sqrt()*(y@y))).lower()


def main():
    ctx.prec=188;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    bind=read('bound_complete_physical_parent.json');r=read(ramp.OUT)
    if bind['run']!=ID or bind['sha256']!=ZIP or r['all_time_tube'] or r['static_tube']['focal_remaining']!=2277:
        raise ArithmeticError('different static focal question')
    model,_=window.curved.load(p/window.PRE);P=model.K[1];b,box=window.exact_pole(model.ts[1],model.g['maps'])
    bp=np.array([float(t.mid()) for t in b]);cells=np.loadtxt(p/'remaining-full-step-focal.txt',dtype=np.int64,ndmin=2)
    if cells.shape!=(2277,4) or np.any(cells[:,0]):raise ArithmeticError('missing exact static ancestors')
    data=read(window.OUT);prior=next(v for v in data['trials'] if [v['start'],v['stop']]==[1,332])
    grid=window.fit.points((211,237),.471)
    X=np.vstack([six(P,x,bp,1)[:,0] for x in np.array_split(grid,32)])
    aa,bb=window.chord(X)[1]
    def gap(x):
        U=six(P,x.reshape(2,2),bp,1)[:,0]
        return float(np.linalg.norm(U[1]-U[0]))
    pair=np.r_[grid[aa],grid[bb]];op=minimize(lambda y:-gap(y),pair,method='Nelder-Mead',
                                        options=dict(maxiter=260,xatol=1.e-12,fatol=1.e-13))
    if gap(op.x)>gap(pair):pair=op.x
    pair=np.rint((pair%1.)*2**34)/2**34
    a,c=[np.array(end.transformed(end.at(P,z,reg.DEN),b),object) for z in pair.reshape(2,2)]
    lo=((a-c)@(a-c)).sqrt().lower()
    K=np.concatenate([curv(six(P,x,bp,2))[0] for x in np.array_split(grid,32)])
    cand=list(grid[np.argsort(K)[-14:]])
    # Include the centers of the saved unresolved spatial boxes, even where a coarse grid misses the peak.
    n,m=reg.SH
    for _,tile,lev,code in cells:
        pos=np.array([tile//m,tile%m],float);width=np.ones(2)
        for j in range(int(lev)-1,-1,-1):
            k=(int(code)>>(3*j))&7;axis=k//2
            if axis<2:
                width[axis]*=.5;pos[axis]+=(k%2)*width[axis]
        cand.append((pos+.5*width)/[n,m])
    cand=np.unique(cand,axis=0);ks=curv(six(P,cand,bp,2))[0]
    S=dict(source=data['source'],initial_knot=1,parents=len(cells),diameter_raw_lower=str(lo),
           chord_material=pair.tolist(),tested=[],all_time_tube=False,retired=False)
    save=lambda:window.fit.report(o,OUT,S)
    for i in np.argsort(ks)[-8:][::-1]:
        opt=minimize(lambda x:-curv(six(P,x,bp,2))[0][0],cand[i],method='Nelder-Mead',
                     options=dict(maxiter=130,xatol=2.e-11,fatol=2.e-12))
        site=np.rint((opt.x%1.)*2**33)/2**33
        _,vec=curv(six(P,site,bp,2));v=np.rint(vec[0]/np.linalg.norm(vec[0])*2**25)/2**25
        kappa=parity_point(P,b,site,v);test=(lo*kappa/10).lower()
        S['tested'].append(dict(point=site.tolist(),direction=v.tolist(),raw_curvature=str(kappa),ratio=str(test)))
        if test>1:
            S['retired']=True;save()
            print('strict focal counterexample on the new static initial surface',S,flush=True);return
    # For a stationary section its exact area ratio to itself is one. Sharpen the cage once.
    cap,cage=slab.radius_of_cage(P,box,reg.DEN,prior['raw_cap'])
    rr=int(np.ceil(float(cap.upper())*2**42/10))+2
    if not arb(rr)/2**42>cap/10:raise ArithmeticError('rounded inward static radius')
    with np.load(p/'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz') as prior_inputs:
        n0,d0=map(int,prior_inputs['raw_cap']);lower=int(prior_inputs['lower'][0])
        if not arb(rr)/2**42 <= arb(n0)*2**32/(10*d0*lower):raise ArithmeticError('old focal coverage has a smaller radius')
    with np.load(p/ramp.PAR) as oparam:
        bl=oparam['static_pole_lower'];bh=oparam['static_pole_upper']
    B=np.r_[bl,bh];np.savetxt('subset-areas.txt',[[0,0,rr,*B]],fmt='%d')
    np.savetxt('open-old-addresses.txt',cells,fmt='%d')
    pre=slab.source().rsplit('int main(int argc,char**argv){',1)[0]
    pre=slab.edit(pre,'ofstream frem;','extern long long ancestor,part;extern int ancestor_level,part_depth;ofstream frem;')
    pre=slab.edit(pre,'if(level>=16||fuel>=3500)','if(level>=17||fuel>=11000)')
    pre=slab.edit(pre,'frem<<phase<<" "<<tile<<" "<<level<<" "<<addr','frem<<phase<<" "<<tile<<" "<<ancestor_level<<" "<<ancestor<<" "<<part_depth<<" "<<part<<" "<<level<<" "<<addr')
    core=slab.edit(slab.MAIN,'if(td<4)','if(false)')
    core=slab.edit(core,'ti>>(td-4)','0')
    Path('static-remaining.cpp').write_text(pre+core)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','static-remaining.cpp','-o','static-remaining'],check=True)
    mesh=np.stack([P,P]);net=o/'world-time-spline-sites.bin';(mesh.astype('<f8')/reg.DEN).tofile(net)
    try:subprocess.run(['./static-remaining'],check=True)
    finally:net.unlink(missing_ok=True)
    stats=np.loadtxt(o/'only-five-true-conformal-focal-slab-counts.txt',ndmin=2,dtype=np.int64)
    if stats.shape!=(1,6) or stats[0,1]!=len(cells):raise ArithmeticError('incomplete static refinement')
    S.update(focal_counts=stats.tolist(),static_radius=[rr,2**42],cage=cage)
    if stats[0,-1]==0:
        with np.load(p/'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz') as old:
            bank={k:old[k].copy() for k in ('lower','upper','wmin','b_boxes','raw_cap')}
        bank['raw_cap']=np.array([10*rr,2**42]);bank['lower'][:]=2**32;bank['upper'][:]=2**32
        text=inspect.getsource(slab.pair_cover)
        original="lo=(arb(int(tree['sq'])).sqrt()/2**24-2*arb(float(tree['rounding']))).lower()"
        text=slab.edit(text,original,"lo=arb(proof['static_lower'])")
        scope=dict(slab.__dict__);exec(compile(text,'true-static-chord-for-the-short-path-cover','exec'),scope)
        pairs=scope['pair_cover'](mesh,dict(diameter_tree={},static_lower=str(lo)),bank,[0],o)
        S['pair_counts']=pairs.tolist();S['all_time_tube']=bool(pairs[0,-1]==0)
    save();print('localized static certificate and full inherited moving subpath',S,flush=True)


if __name__=='__main__':main()
