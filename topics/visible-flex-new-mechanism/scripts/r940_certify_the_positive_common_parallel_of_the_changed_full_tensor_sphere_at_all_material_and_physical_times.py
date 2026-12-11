"""Certify the independently repaired physical family, its marked sphere map and its endpoints."""
import json,sys
from pathlib import Path

import numpy as np
from flint import arb,ctx

import r940_enclose_the_joint_time_and_angle_jacobian_of_the_spherical_movie_with_its_two_certified_marked_ends as chart
parent=chart.parent
bridge=parent.bridge
initial=parent.initial
angular=parent.angular
mass=parent.mass
dy=mass.dy


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    ctx.prec=192
    def get(name):return np.load(next(root.rglob(name)))
    st=get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')
    if cfg.get('balanced_physical_parent') or cfg.get('quartic_physical_parent'):
        member=('physical-and-registered-sphere-with-independent-odd-and-even-interior-time-modes.npz'
                if cfg.get('quartic_physical_parent') else 'further-actual-shapes-and-material-maps-from-balanced-frame-loads.npz')
        last=get(cfg.get('physical_member',member))
        assert np.array_equal(st['axes'],last['axes']) and np.array_equal(st['field'],last['field']) and float(st['offset'])==float(last['offset'])
        terminal=last['field'][1].copy()
        terminal[:len(last['material'][0])]+=last['material'][0]
        st=dict(physical=last['physical'],extra=last['material'],field=last['field'],offset=last['offset'],axes=last['axes'],angular=terminal,marked=st['marked'],weights=st['weights'])
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    axes=st['axes'];physical=st['physical'];ca,cb,cc=physical[:3];extra=st['extra']
    assert len(physical) in (3,5) and len(extra)==len(physical)-1
    samples=mass.build_samples(axes,np.vstack((physical,old['coeff'][[0]])))
    Fa,Fb,Fc=[samples[:,:,j] for j in range(3)];Fref=samples[:,:,-1]
    quartic=None
    if len(physical)==5:
        quartic=parent.quartic_controls(Fa,Fb,Fc,samples[:,:,3],samples[:,:,4])
    (a0,m0),_,_=initial.price.true_moments(Fref);eref=m0*m0-4*arb.pi()*a0
    off=dy(float(bal['offset']))+dy(float(st['offset']))
    ends=[];diam=[];vol=[]
    for F in (Fa,Fb):
        (A,M),_,_=initial.price.true_moments(F)
        s=(eref/(M*M-4*arb.pi()*A)).sqrt();d=off+(m0-s*M)/(4*arb.pi())
        size,_=initial.price.raw_diam(F,cfg['diameter_grid'])
        ends.append((s,d));diam.append(s*size+2*d);vol.append(parent.volume(F,s,d,A,M))
    radius=diam[0].upper()/10+arb('1e-7')
    assert all(abs(d)<radius for s,d in ends)
    print('TWO ACTUAL OFFSET DIAMETERS, VOLUMES, AND REQUESTED RADIUS',[str(q) for q in diam],[str(q) for q in vol],str(radius),flush=True)
    fields=st['field'].copy()
    fields[1,:len(extra[0])]+=extra[0]
    fields[2,:len(extra[1])]+=4*extra[1]
    if quartic is not None:
        fields[2,:len(extra[3])]+=2*extra[3]
        fields[3,:len(extra[2])]+=4*extra[2]
        fields[4,:len(extra[3])]-=2*extra[3]
    # These rounded, saved coefficients define one new polynomial on the entire sphere.
    # The endpoint tests below use these same coefficients with interval arithmetic.
    np.savez_compressed(out/'frozen-full-tensor-parallel-physical-and-material-movie.npz',physical=st['physical'],axes=axes,field=fields,offset=st['offset'],marked=st['marked'],weights=st['weights'])
    assert np.array_equal(fields[1],st['angular'])
    L=int(np.sqrt(fields.shape[1]))-1
    co,ks,delta,ms=chart.all_frequencies(fields,L)
    chartchecks=[]
    for nt,n in cfg['chart_grids']:
        c=chart.certify(co,ks,delta,ms,nt,n);chartchecks.append(c)
        if c[4]>0:break
    assert chartchecks[-1][4]>0
    print('TRUE ALL-MATERIAL-TIME JACOBIAN LOWER',chartchecks[-1],flush=True)
    bank=angular.polynomials(L);ac=[[dy(f) for f in q] for q in fields[1]]
    rays=[initial.e.unit([dy(f) for f in v]) for v in st['marked']]
    axis=[[dy(z) for z in row] for row in axes]
    xx=[angular.exact_position(v,[dy(f) for f in ca],axis,*ends[0]) for v in rays]
    yy=[angular.exact_position(angular.mapped(v,ac,bank),[dy(f) for f in cb],axis,*ends[1]) for v in rays]
    signed=[initial.price.signed(xx,yy,w,k) for w,k in zip(st['weights'],(1,-1))]
    print('TWO MARKED ENDPOINT SIGNS AGAINST TEN PERCENT DIAMETER',[str(z) for z in signed],str(3*diam[0].upper()/10),flush=True)
    ep=dict(diameter=[str(z) for z in diam],volumes=[str(z) for z in vol],signed=[str(z) for z in signed],radius=str(radius),chart=chartchecks)
    (out/'directed-two-ends-and-the-positive-polynomial-material-map.json').write_text(json.dumps(ep))
    physical_cells(Fa,Fb,Fc,quartic,eref,off,m0,radius,cfg,out,[bool(v>3*diam[0].upper()/10) for v in signed])


def physical_cells(Fa,Fb,Fc,quartic,eref,off,m0,radius,cfg,out,signed_pass):
    (out/'continuous-physical-leaves.jsonl').touch()
    N=cfg['pieces'];K=cfg['boxes'];rules={};done=[];unresolved=[]
    def field(t):return (1-t)*Fa+t*Fb+4*t*(1-t)*Fc
    for j in range(N):
        lo=j/N;hi=(j+1)/N
        if quartic is None:
            v0=field(lo);v1=field(hi);v2=(v0+v1)/2+2*(hi-lo)**2*Fc
            window,meta=parent.time_moments(v0,v1,v2)
        else:
            window,meta=parent.quartic_moments(parent.restrict_bezier(quartic,lo,hi))
        def check(a,b,depth):
            l=(j+a)/N;h=(j+b)/N;M,E=window(a,b);assert E.is_finite() and E>0 and M.is_finite()
            scale=(eref/E).sqrt()
            L=float(((off+m0/(4*arb.pi())-radius)/scale-M/(4*arb.pi())).lower())-2e-8
            H=float(((off+m0/(4*arb.pi())+radius)/scale-M/(4*arb.pi())).upper())+2e-8
            assert np.isfinite([L,H]).all() and L<=H
            if quartic is None:
                v0=field(l);v1=field(h);vm=(v0+v1)/2+2*(h-l)**2*Fc
                region=[v0,vm,v1]
            else:region=parent.restrict_bezier(quartic,l,h)
            rates,cells,n=bridge.certify_region(region,L,H,cfg['spatial'],cfg['cap'],rules)
            assert all(np.isfinite(row).all() for row in rates)
            if len(cells) and depth<cfg['depth']:
                mid=(a+b)/2;check(a,mid,depth+1);check(mid,b,depth+1);return
            item=[l,h,L,H,n,len(cells),depth];done.append(item)
            if len(cells):
                cs=np.sort(cells);starts=np.r_[0,np.flatnonzero(np.diff(cs)!=1)+1];ends0=np.r_[starts[1:],len(cs)]
                unresolved.extend([l,h,n,int(cs[i]),int(k-i)] for i,k in zip(starts,ends0))
            with (out/'continuous-physical-leaves.jsonl').open('a') as f:f.write(json.dumps(item)+'\n')
        for k in range(K):check(k/K,(k+1)/K,0)
        np.savez_compressed(out/'physical-complete-angle-and-time-subdivision.npz',history=done,remaining=unresolved)
        print('DIRECTED ADAPTIVE PHYSICAL FRACTION',j+1,N,len(done),len(unresolved),meta,flush=True)
    assert done[0][0]==0 and done[-1][1]==1 and all(a[1]==b[0] for a,b in zip(done,done[1:]))
    print('SUM OF ALL TRUE ENDPOINT CHART AND TUBE TESTS',len(done),sum(x[5] for x in done),signed_pass,flush=True)


if __name__=='__main__':main()
