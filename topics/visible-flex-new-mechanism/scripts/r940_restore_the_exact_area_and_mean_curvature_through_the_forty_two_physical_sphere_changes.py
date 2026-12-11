"""Restore both Steiner invariants on each physical segment and certify the new reach by a parallel-surface transfer."""
import json
import sys
from pathlib import Path

import numpy as np
from flint import arb, ctx

import r940_select_a_specific_true_mass_root_section_and_two_world_diameter_marks_for_the_physical_continuation as initial
import r940_bound_both_signed_normal_radii_on_the_connected_596_station_spheres_with_their_two_exact_steiner_integrals as cheb

price = initial.price
m = price.m
mass = initial.mass
dy = mass.dy


def direct_path(rays, path, axes, coeff, scale, offset, radius):
    points = [initial.point(rays[k], coeff, axes, scale, offset) for k in path]
    chords = [sum((a-b)**2 for a, b in zip(x, y)).sqrt() for x, y in zip(points, points[1:])]
    assert all(c < 2*radius for c in chords)
    length = sum(2*radius*(c/(2*radius)).asin() for c in chords)
    final_chord = sum((a-b)**2 for a,b in zip(points[0],points[-1])).sqrt()
    return length, final_chord, max(c.upper() for c in chords)


def moment_series(X, T):
    # Each complex extension moves only one angle or the segment parameter at once.
    lo0, W0, A0 = m.limits(X,96)
    lo1, W1, A1 = m.limits(X+T,96)
    lo, W, A = min(lo0,lo1), max(W0,W1), max(A0,A1)
    _, V, B = m.limits(T,96)
    def price_bound(pert, imaginary, second):
        u = lo-pert
        v = u*u-imaginary*imaginary
        if u <= 0 or v <= .0001:
            return np.inf
        norm = W+pert+imaginary
        return max(norm/u**3,second*(2+norm*norm/v)/(2*u*u))*(1+1e-8)+1e-8
    time_choices = []
    for h in np.arange(.5,7,.125):
        bound = price_bound(V*(np.cosh(h)-1)/2,V*np.sinh(h)/2,A+B*(np.exp(h)-1)/2)
        if np.isfinite(bound):
            k = max(5,int(np.ceil(np.log(4*np.pi*4*bound/(1-np.exp(-h))/2e-8)/h)))
            time_choices.append((k,h,bound))
    k,h,bound=min(time_choices)
    theta_choices = []
    for z in np.arange(.005,.09,.0005):
        anglebound=price_bound(W*(np.cosh(6*z)-1),W*np.sinh(6*z),A*np.exp(6*z))
        if np.isfinite(anglebound):
            n=16*int(np.ceil(np.log(4*np.pi*8*anglebound/(1-np.exp(-z))/8e-8)/z/16))
            theta_choices.append((n,z,anglebound))
    n,z,anglebound = min(theta_choices)
    assert n <= 5200 and k <= 64
    # Recheck all continuous truncation bounds with directed scalar arithmetic.
    def arb_bound(pert, im, second):
        uu=dy(lo)-pert; v=uu*uu-im*im; assert uu>0 and v>0
        norm=dy(W)+pert+im
        return max(norm/uu**3,second*(2+norm*norm/v)/(2*uu*uu))
    hh,zz=dy(h),dy(z)
    bound=arb_bound(dy(V)*(hh.cosh()-1)/2,dy(V)*hh.sinh()/2,dy(A)+dy(B)*(hh.exp()-1)/2)
    anglebound=arb_bound(dy(W)*((6*zz).cosh()-1),dy(W)*(6*zz).sinh(),dy(A)*(6*zz).exp())
    lip=max(np.sqrt(3)/lo**3+3*W/lo**4,(2+W*W/lo**2)/lo**2+(2+W*W/lo**2)*A/lo**3+2*np.sqrt(3)*A*(W/lo**4+W**3/lo**6))
    rounderr=4*arb.pi()*(arb('3e-12')*dy(lip*(1+1e-8))+(arb('5e-15')*n+arb('1e-12'))*arb_bound(arb(0),arb(0),dy(A)))+arb('2e-8')
    er=4*arb.pi()*4*bound*(-k*hh).exp()/(1-(-hh).exp())+2*k*(4*arb.pi()*8*anglebound*(-n*zz).exp()/(1-(-zz).exp())+rounderr)+arb('4e-8')
    args=np.array([float(((1+(arb.pi()*(2*i+1)/(2*k)).cos())/2).mid()) for i in range(k)])
    G=m.fields(X,n);Vgrid=m.fields(T,n)
    v=m.integrate(G,Vgrid,Vgrid,args,np.array([0.]),m.fejer(n))[:,0]
    P=[[dy(c) for c in cheb.projection(p)] for p in v.T]
    def evaluate(t):
        return [initial.e.ceval(p,2*t-1)+arb(0,1)*er for p in P]
    return evaluate,k,n,float(er.upper())


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=176
    get=lambda name:np.load(next(root.rglob(name)))
    old=get('actual-physical-spherical-changes-and-linear-Steiner-clock.npz')
    init=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    chosen=json.loads(next(root.rglob('a-concrete-initial-mass-station-and-two-physical-macro-marks.json')).read_text())['chosen']
    balance=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    st=get('recentered-stokes-mass-levels-and-independent-orientation-crosschecks.npz')['stations']
    physical=np.load(root/'focus'/'dense-new-two-mark-world-with-true-projected-chord.npz')
    path=physical['path'].astype(int);assert {path[0],path[-1]}=={0,5} and chosen['station']==276
    c,s,d,axes=(old[k] for k in ('coeff','s','d','axes'))
    ax=[[dy(x) for x in row] for row in axes];C=[dy(x) for x in c[-1]];r0=arb('.808')
    edge, cterm, maxedge=direct_path(physical['rays'],path,ax,C,dy(s[-1]),dy(d[-1]),r0)
    cinit=arb(chosen['initial_chord']);eps=(cinit*cinit-edge*edge)/(cinit*cinit+edge*edge)
    print('CERTIFIED ORIGINAL FORTY-TWO-STEP MARKED SHORTCUT',len(path),str(edge),str(maxedge),str(eps),flush=True)
    (out/'directed-terminal-shortcut-at-the-certified-reach.json').write_text(json.dumps(dict(edges=len(path)-1,terminal_intrinsic_upper=str(edge.upper()),initial_chord_lower=str(cinit.lower()),epsilon_lower=str(eps.lower()),maxedge=str(maxedge))))
    X=mass.build_samples(axes,c);initialX=mass.build_samples(axes,np.vstack((init['coeff'],init['donor'])))
    _,ref,_,_,_,_,_=initial.e.endpoint(initialX,0,st[0,3:5],1536,32)
    offset=dy(float(balance['offset']));radius=arb(str(cfg['radius']));hist=[];windows=[];last=None
    low,high=cfg['beta'];mid=(low+high)/2
    # First move the old true root to the literal middle of its signed beta window,
    # then connect the raw midpoint to row zero. The earlier tube enclosed all these raw vertices.
    xbase=initialX[:,:,-2];xd=initialX[:,:,-1];center=xbase+mid*xd
    for j in range(-2,len(c)-1):
        if j==-2:
            B0=dy(low);B1=dy(high)
            win=initial.moment_window(xbase,xd,low-5e-12,high+5e-12)
            def fun(t):return win((1-t)*B0+t*B1)
            k,n,err=7,0,0.;ss=(arb('1.154'),)*2;ds=(arb('-.069'),)*2;rr=arb('.815286')
        elif j==-1:
            fun,k,n,err=moment_series(center,X[:,:,0]-center)
            ss=(arb('1.154'),dy(s[0]));ds=(arb('-.069'),dy(d[0]));rr=arb('.815286')
        else:
            fun,k,n,err=moment_series(X[:,:,j],X[:,:,j+1]-X[:,:,j])
            ss=(dy(s[j]),dy(s[j+1]));ds=(dy(d[j]),dy(d[j+1]));rr=r0
        def corrected(t):
            A,M=fun(t);E=M*M-4*arb.pi()*A;assert E>0
            sc=(ref[1]/E).sqrt();off=offset+(ref[0]-sc*M)/(4*arb.pi())
            return sc,off
        todo=[(i,16) for i in range(16)];bad=0;minimum=100.;count=0;maxchange=0.
        while todo:
            i,N=todo.pop();t=(arb(i)/N).union(arb(i+1)/N)
            sc,off=corrected(t);sl=ss[0]+t*(ss[1]-ss[0]);dl=ds[0]+t*(ds[1]-ds[0])
            ratio=sc/sl;shift=off-ratio*dl
            lower=ratio*rr-abs(shift)
            if not lower>radius and N<cfg['max_time_boxes']:
                todo.extend(((2*i,2*N),(2*i+1,2*N)));continue
            count+=1;minimum=min(minimum,float(lower.lower())-1e-12);maxchange=max(maxchange,float(abs(shift).upper())+1e-12)
            bad+=int(not lower>radius)
            windows.append([j,i,N,float(lower.lower())-1e-12,float(abs(shift).upper())+1e-12])
        last=corrected(arb(1))
        hist.append([j,k,n,err,count,bad,minimum,maxchange])
        print('TWO EXACT STEINER INTEGRALS AND A PARALLEL TUBE TRANSFER',hist[-1],flush=True)
        np.savez_compressed(out/'two-exact-moments-through-the-physical-continuation.npz',history=hist,time_windows=windows)
    sc,off=last
    diam,_=price.raw_diam(X[:,:,-1],cfg['diameter_grid']);diam=sc*diam+2*off
    newpath,newc,_=direct_path(physical['rays'],path,ax,C,sc,off,radius)
    signed=(cinit-newc)/2;Dmax=arb('8.07614');Dmin=arb('8.06722')
    print('CORRECTED TERMINAL METRIC, MACRO AND IMAGE',str(sc),str(off),str(newpath),str(newc),str(signed),str(signed-arb('.3')*Dmax),str(diam),str((Dmin-diam)/2),flush=True)
    (out/'true-steiner-corrected-terminal-geometry.json').write_text(json.dumps(dict(s=str(sc),d=str(off),chord=str(newc),signed=str(signed),delta_image=str((Dmin-diam)/2),diameter=str(diam),conditional_path_at_requested_radius=str(newpath),open_leaves=sum(int(h[5]) for h in hist))))
if __name__=='__main__':
    main()
