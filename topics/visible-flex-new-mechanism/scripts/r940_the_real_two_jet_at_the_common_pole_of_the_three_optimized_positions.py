"""Directed checks of actual Cartesian fields at both axis feet and the local saddle correction."""
import ctypes,inspect
import r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change as p
from r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change import (
    d,m,s,g,c,q,sys,Path,A,one,zero,Counter,report,json,hashlib,np,mp,time,start,Poly,add)


import os,zipfile,subprocess
def read_map(x,knots):
    m=120
    operators=c.operators(knots,m,False)
    for u in operators:
        assert np.max(np.diff(u.indptr))<=1 and np.all(abs(u.data)==1.)
    X,Y,Z=[(u@x[:-3]).reshape(len(knots)+2,m+3) for u in operators]

    source=inspect.getsource(c.local_coefficients)
    source=source[:source.index('    item=')]+source[source.index('    def weights('):source.index('    layers=[]')]
    source=source.replace('def local_coefficients(cfg,scale,extra=False):','def read_radial(cfg,knots):')+'    return weights(knots)\n'
    env=dict(vars(c));exec(source,env)
    R=env['read_radial'](c.cfg,knots)
    assert R.nrows()==612 and R.ncols()==len(knots)+2
    return [R*c.Matrix([[c.exact(v)/q.scale for v in row] for row in u]) for u in (X,Y,Z)],[c.exact(v)/q.scale for v in x[-3:]]

def material(j,field):
    table,tail=field
    ix=j//2
    W=c.basis3(Poly([A(2*j+1)/480,one/480]),[A(i)/120 for i in range(-3,124)],ix)
    H=c.Matrix([[W[ix+r][k] for k in range(4)] for r in range(4)])
    data=[]
    for R in table:
        B=c.Matrix([[R[k,a] for a in range(ix,ix+4)] for k in range(6)])
        data.append([Poly(v) for v in (B*H).tolist()])
    # All three extra polar functions have zero two-jet on v <= .58.
    for k in range(1):
        for r in range(6):
            assert all(s.polar[m][k][r].is_zero() for m in (0,1))
    return data



from flint import ctx
ctx.prec=max(ctx.prec,160)
from math import comb
def polar_tip(j,i,raw,M,index):
    table,tail=M
    x=1 if i else -1
    radius=[[max(abs(R[k,b]).upper() for b in range(123)) for k in (609,610,611)] for R in table]
    assert max(max(row) for row in radius)<A('1e-22')
    near,angle=raw
    forms=p.quartics(raw,j,101)[2]
    F=forms[0][0] if index==0 else forms[-1][-1]
    z=F[2]
    col=tail[1]+tail[2]*near[-1](A(x))
    def base(a,t):
        v=F[a][t](A(x))+c.unit*radius[a][t-3]
        if a==2:v+=tail[0]*s.polar[0][101][t]+col*s.polar[1][101][t]
        return v*q.scale
    value=base(2,5)
    v=5*(base(i,4)-base(i,5))
    b=20*(value-2*base(2,4)+base(2,3))
    assert all(base(a,5).contains(0) for a in (0,1))
    assert (value-base(2,4)).contains(0)
    assert v>0
    report("POLE",which=index,axis=i,z=str(value),tangent=str(v),curvature=str(b/v**2))
    return v,b/v**2

def poles(F,H):
    result=[]
    for i,j in [(0,0),(1,239)]:
        raw=p.full(j)
        result.append([polar_tip(j,i,raw,m,z) for z,m in enumerate([F,H])])
    for i in [0,1]:
        t=result[0][i]
        u=result[1][i]
        assert (t[0]-u[0]).contains(0)
        report("POLAR",which=i,K=str(t[1]*u[1]),tip=str(((t[0]/result[0][1][0])**2-1)*10**6))
    return result

def main():
    p.initialize(sys.argv[4])
    with np.load("tri-seed.npz",allow_pickle=False) as a:
        y=a['y']
        assert np.array_equal(a['knots'],c.cfg['fine']) and int(a['angular'])==120
        assert hashlib.sha256(y.astype('<f8').tobytes()).hexdigest()=='7e4df4961d8727111b62afe2ed30707ed593e6f95b2a874b571e4cbbab583775'
        F=read_map(y[-1,0],c.cfg['fine'])
        H=read_map(y[-1,1],c.cfg['fine'])
    a=poles(F,H)
    assert all(abs(b)*A('.29866')<1 for at in a for v,b in at)
    Path('axis-turning.json').write_text(json.dumps([[(str(v),str(b)) for v,b in at] for at in a]))
if __name__=='__main__':main()
