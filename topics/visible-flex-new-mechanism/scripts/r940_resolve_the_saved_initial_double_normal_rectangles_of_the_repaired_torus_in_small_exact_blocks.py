"""Resume just the 511808 original unresolved initial pair boxes."""
import json,pathlib,time
from fractions import Fraction
import numpy as np
import r940_exclude_remote_double_normal_chords_of_the_actual_repaired_torus_using_both_tangent_planes_and_stationary_squared_distance as rem
from r940_bound_the_bishop_rotation_of_the_moving_spine_in_a_single_regular_spherical_chart import NorthBoundary
fc=rem.fc;mark=fc.mark;A=fc.A
def descend(a,b,nx,nu):
    ca=rem.split(a,nx,nu);cb=rem.split(b,nx,nu)
    na=np.repeat(ca,4,axis=1).ravel();nb=np.tile(cb,(1,4)).ravel()
    take=np.repeat(a!=b,16)|(na<=nb)
    return np.minimum(na[take],nb[take]).astype(np.int32),np.maximum(na[take],nb[take]).astype(np.int32)
def volume(nx,nu,a,b):
    return Fraction(len(a)+int(np.count_nonzero(a!=b)),(8*nx*nu)**2)
def main():
    t0=time.monotonic()
    data=np.load(next(pathlib.Path('.').rglob('geometry-only-repaired-whole-torus.npz')))
    v=data['parent'];blend=mark.r(data['blend']);sc=[mark.r(x) for x in data['scale']]
    P=rem.pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([rem.pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    src=fc.Enclosure(0,0,1,8192,v,blend,sc,model,boundary_type=NorthBoundary)
    Lu=mark.proof.endpoints(src.b.L,rem.Q)
    cf=fc.geom.polynomial(model,v,A(0));ab=fc.geom.ambient([s*(1-blend) for s in cf[:39]])
    assert mark.r(src.scale.u)*A(ab[1][1])/mark.Q<A(3)/2
    old=np.load(next(pathlib.Path('.').rglob('repaired-torus-remote-chords-at-face-0.npz')))
    a,b=old['a'],old['b'];nx=int(old['nx']);nu=int(old['nu'])
    original=volume(nx,nu,a,b);assert len(a)==511808
    work=[];closed=Fraction();remaining=[];history=[]
    for ix in range(0,len(a),48000):
        aa,bb=descend(a[ix:ix+48000],b[ix:ix+48000],nx,nu)
        work.append((2*nx,2*nu,aa,bb))
    while work:
        x,u,a,b=work.pop();ids=np.unique(np.r_[a,b]);info=rem.cloud(src,ids,x,u)
        ia=np.searchsorted(ids,a);ib=np.searchsorted(ids,b);m=np.empty(len(a),dtype=bool)
        for j in range(0,len(a),48000):m[j:j+48000]=rem.tests(ia[j:j+48000],ib[j:j+48000],info,info,Lu)
        incoming=volume(x,u,a,b);count=len(a);a=a[m];b=b[m]
        history.append([x,u,count,len(a),len(ids)]);closed+=incoming-volume(x,u,a,b)
        if not len(a):continue
        if x>=1024 or time.monotonic()-t0>1100:remaining.append((x,u,a,b));continue
        for ix in range(0,len(a),48000):
            aa,bb=descend(a[ix:ix+48000],b[ix:ix+48000],x,u)
            work.append((2*x,2*u,aa,bb))
    pending=sum((volume(x,u,a,b) for x,u,a,b in remaining),Fraction())
    assert closed+pending==original
    tags=[];pairs=[];at=0
    for x,u,a,b in remaining:
        tags.append([x,u,at,len(a)]);pairs.append(np.column_stack((a,b)));at+=len(a)
    np.savez_compressed('initial-repaired-torus-remote-remaining.npz',metadata=np.asarray(tags,dtype=np.int64).reshape(-1,4),pairs=np.vstack(pairs) if pairs else np.empty((0,2),dtype=np.int32),history=history)
    report=dict(previous=str(original),entire_certified=str(1-pending),remaining=str(pending),boxes_remaining=at,tests=sum(r[2] for r in history),elapsed=time.monotonic()-t0)
    with open('initial-repaired-torus-remote-resumption.json','w') as fp:json.dump(report,fp)
    print('RESULT '+json.dumps(report,separators=(',',':')))
if __name__=='__main__':main()
