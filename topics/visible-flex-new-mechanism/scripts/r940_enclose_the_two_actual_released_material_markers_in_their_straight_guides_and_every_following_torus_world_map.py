"""Certify the current two marked chords, initial diameter and terminal image span."""
from fractions import Fraction as F
from math import comb, floor, ceil
from pathlib import Path
import json, os, subprocess, tarfile
import numpy as np
from flint import arb, ctx
import r940_enclose_the_two_actual_world_focal_operators_and_the_initial_diameter_after_releasing_and_physically_moving_both_torus_markers as base
import r940_bound_every_continuous_ambient_world_map_after_the_signed_parallel_on_the_three_step_released_torus as jets

chain=base.chain
old=chain.old
A=chain.ep.A
Q=2**40


def interval(lo,hi):
    return str(floor(lo*Q))+' '+str(ceil(hi*Q))


def coords(center,error):
    bounds=[]
    for q,m in zip(center,(96,32)):
        a=m*(q-error);b=m*(q+error)
        # At an exact node only its right-hand patch is needed by C2 continuity.
        bounds.append([(i%m,max(a-i,F(0)),min(b-i,F(1))) for i in range(floor(a),floor(b)+1)])
    pieces=[f'{i} {j} '+interval(x,y)+' '+interval(u,v) for i,x,y in bounds[0] for j,u,v in bounds[1]]
    return [str(len(pieces)),*pieces]


def spline_at(center,error):
    axes=[]
    for c,m in zip(center,(192,96)):
        a=(c-error)*m;b=(c+error)*m
        terms=[]
        for i in range(floor(a)-2,floor(b)+4):
            lo=F(0);hi=F(0)
            for j in range(7):
                n=(-1)**j*comb(6,j)
                x=max(F(0),a-i+3-j)**5
                y=max(F(0),b-i+3-j)**5
                lo+=n*(x if n>0 else y);hi+=n*(y if n>0 else x)
            terms.append((i%m,max(F(0),lo/120),min(F(1),hi/120)))
        axes.append(terms)
    terms=[(i,j,w1*w2,t1*t2) for i,w1,t1 in axes[0] for j,w2,t2 in axes[1]]
    out=[str(len(terms))]
    for i,j,w,v in terms:
        if v<w:raise ValueError('invalid positive cardinal interval')
        out.append(interval(w,v));out+=coords((F(i,192),F(j,96)),F(0))
    return out


def true_transport(z,t,Qm,f,g):
    z=list(map(A,map(jets.exact,z)))
    U=[sum(int(c)*v for c,v in zip(row,z)) for row in Qm]
    for j,co in ((0,f),(1,g)):
        c0,c1,c2=map(A,map(jets.exact,co));angle=2*arb.pi()*U[1-j]
        U[j]+=int(t)*(c0+c1*angle.cos()+c2*angle.sin())
    a,b,c,d=map(int,Qm.ravel())
    if a*d-b*c!=1:raise ValueError('incorrect inverse unimodular chart')
    return [d*U[0]-b*U[1],a*U[1]-c*U[0]]


def inverse(co,target,inv):
    zz=np.array([[float(q)%1 for q in target]])
    p,_,_=old.atlas.invert(co.reshape(-1,2)/old.Q,zz)
    center=[F(round(float(x)*2**48),2**48) for x in p[0]]
    U=old.single(co,center)
    residual=[A(q)-v-round(float(A(q)-v)) for q,v in zip(U,target)]
    e=chain.ep.dom.upper(sum(abs(q) for q in residual),10**15)*inv
    if e>F(1,1000000):raise ValueError(('inverse width',e))
    return center,e


def clique_bound(items):
    # A support set at any point is a clique of this exact intersection graph.
    n=len(items);adj=[0]*n
    for i,(p,r,w) in enumerate(items):
        for j,(q,s,v) in enumerate(items[:i]):
            if sum((x-y)**2 for x,y in zip(p,q))<=(r+s)**2:
                adj[i]|=1<<j;adj[j]|=1<<i
    best=F(0)
    def visit(mask, selected, upper):
        nonlocal best
        if selected>best:best=selected
        while mask and selected+upper>best:
            index=(mask&-mask).bit_length()-1;mask^=1<<index
            upper-=items[index][2]
            remainder=mask&adj[index]
            value=sum(items[i][2] for i in range(n) if (remainder>>i)&1)
            visit(remainder,selected+items[index][2],value)
    visit((1<<n)-1,F(0),sum(w for p,r,w in items))
    return best


def prepare_groups(t,model,raw,one,two,three):
    Fq=jets.exact;k=8*t;sets=[]
    def row(degree,c,e,n,v,r):
        return str(degree)+' '+' '.join(base.dyadic(y) for y in [*map(Fq,c),*map(Fq,e),*map(Fq,n),v,r])
    def term(deg,c,e,n,w,r):
        size=(F(1) if deg==0 else F(19,100)*r*jets.upper_norm(e) if deg==1
              else r*r*jets.upper_norm(e)**2*F(5**5,2*6**6))
        return row(deg,c,e,n,w,r),(list(map(Fq,c)),r,abs(w)*jets.upper_norm(n)*size)
    x0=zip(*[raw[name+str(t)] for name in ('centers','tangents','normals','coeff')])
    sets.append([term(2,c,e,n,Fq(v)*Fq(model['physical_steps'][t]),Fq(raw['width'])) for c,e,n,v in x0])
    n=len(one[f'world_fields_{k}_0']);v=one['raw_world_delta'].reshape(9,n)[k]
    for obj,key,vals,pins in [(one,'world_fields_',v*float(one['accepted_step']),None),
                              (two,'stage_world_',two['physical_coeff'][k],two['pins'][k]),
                              (three,'field_',three['world_controls'][k],three['world_centers'][k])]:
        rows=list(zip(*[obj[f'{key}{k}_{j}'] for j in range(4)]));n=len(rows)
        out=[term(2 if s else 1,c,e,b,Fq(x),Fq(1.13)) for (c,e,b,s),x in zip(rows,vals[:n])]
        if pins is not None:
            for j,c in enumerate(pins):
                for i,b in enumerate(np.eye(3)):
                    out.append(term(0,c,[0,0,0],b,Fq(vals[n+3*j+i]),Fq(1.40)))
        sets.append(out)
    Path('new-groups.txt').write_text('\n'.join(y for s in sets for y in [str(len(s)),*[x for x,_ in s]])+'\n')
    return [clique_bound([v for _,v in s]) for s in sets]


def compile_kernel():
    from inspect import getsource
    # Reuse the D1/D2/D3 enclosures and exact dyadic reader from the endpoint test.
    code=getsource(base.write_cpp).split("    Path('prove-new-endpoint-pair.cpp')")[0]
    code=code.replace('def write_cpp():','def common():')+'    return core+cc+geom\n'
    globals_src={'chain':chain,'Path':Path,'__file__':base.__file__}
    exec(code,globals_src)
    older=Path(base.__file__).with_suffix('.cpp').read_text()
    prefix=older[:older.index('J actual(')].replace('groups[3]','groups[4]')
    text=globals_src['common']()+prefix+Path(__file__).with_suffix('.cpp').read_text()
    Path('current-true-marks.cpp').write_text(text)
    subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off','current-true-marks.cpp','-o','marks'],check=True)


def main():
    ctx.prec=160
    read=base.read
    art=read('positive-marked-material-lifts-and-the-complete-unfiltered-area-on-the-parallel-torus.npz')
    model=read('whole-continuous-shear-and-genuine-shape-six-jets-on-released-torus-markers.npz')
    raw=read('released-endpoint-parabolic-shape-controls.npz')
    saved=read('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')
    one=read('joint-released-marker-torus-world-and-positive-metric-step.npz')
    two=read('joint-material-two-moving-marker-neighborhoods-and-common-metric.npz')
    three=read('world-material-and-all-actual-rolling-pairs-on-the-selected-torus-registration.npz')
    prm=read('actual-complete-torus-registered-with-one-physical-origin-and-one-smooth-tensor.npz')
    if float(prm['shear_amplitude'])!=1 or np.any(prm['translation']):raise ValueError('unreleased material chart')
    if float(one['accepted_step'])!=.5:raise ValueError('unexpected first displacement multiplier')
    lo,den=old.atlas.exact_orientation(art['coefficients'])
    if F(lo,den)!=old.DET:raise ValueError('old diffeomorphism proof mismatch')
    compile_kernel()
    with tarfile.open(next(Path('original-directed-scales').rglob('terminal-gradient-oracle.tgz'))) as archive:
        Path('all-terminal-scale-factors.txt').write_bytes(archive.extractfile('all-terminal-scale-factors.txt').read())
    geom=[];Ds=[];allpoints=[]
    for t in range(2):
        os.environ.update(TRUE_STATE=str(t),TRUE_PART='0')
        chain.ep.prepare(include_marks=False,all_rows=True)
        chain.add_fields(saved,t)
        co=art['coefficients'][t*24].reshape(old.atlas.NX,old.atlas.NY,2)
        inv=(F(4)+4*(old.atlas.NX+old.atlas.NY)*F(int(np.max(abs(co))),old.Q))/old.DET
        origin=list(map(A,map(jets.exact,art['origins'][t*24])))
        # The current third map fixes both literal markers; its anchor-corrected
        # analytic sine columns vanish at each marker. The two old shears cancel.
        targets=[[A(jets.exact(y))+o for y,o in zip(z,origin)] for z in prm['macro_material']]
        for z in model['source_harmonic']:
            y=true_transport(z,t,model['unimodular_chart'],model['shear_first'],model['shear_second'])
            targets.append([v+o for v,o in zip(y,origin)])
        points=[inverse(co,z,inv) for z in targets];allpoints.append([[list(map(str,x)),str(e)] for x,e in points])
        rows=[]
        for c,e in points:rows+=coords(c,e)+spline_at(c,e)
        for c,e in points[:2]:
            for x,r in points[2:]:
                delta=[A(u-v)+arb(0,2*float(e+r)+1e-18) for u,v in zip(c,x)]
                sq=sum(4*(arb.pi()*v).sin()**2 for v in delta)
                rows.append('0' if sq>A(F(1,16)) else '1')
        Path('four-harmonic-points-and-their-true-local-normal-averages.txt').write_text('\n'.join(rows)+'\n')
        Ds.append(prepare_groups(t,model,raw,one,two,three))
        subprocess.run(['./marks',str(t)],check=True)
        geom.append([list(map(int,x.split())) for x in Path('same-two-material-mark-endpoint-bounds.txt').read_text().splitlines()])
    D0=F(95379,10000)+2*sum(Ds[0])
    a,b=[F(geom[0][8][1],Q),F(geom[1][8][0],Q)]
    diameter_last=F(geom[1][10][0],Q);motion=(b-a)/2;unmarked=(diameter_last-D0)/2
    out=dict(registered_marks=prm['macro_material'].tolist(),phase_parameters=allpoints,dyadic_endpoints=geom,
             raw_grid_denominator=Q,clique_displacements=[list(map(str,x)) for x in Ds],
             D0_upper=str(D0),initial_chord_upper=str(a),terminal_chord_lower=str(b),
             terminal_diameter_lower=str(diameter_last),delta_mat_lower=str(motion),delta_E_lower=str(unmarked),
             both_strict=motion>F(3,10)*D0 and unmarked>0,
             summary=[float(x) for x in (D0,a,b,diameter_last,motion,unmarked)])
    Path('true-actual-two-mark-and-unmarked-motion-of-the-third-released-torus.json').write_text(json.dumps(out,indent=2))
    print('RESULT '+json.dumps(dict(both_strict=out['both_strict'],summary=out['summary'])),flush=True)


if __name__=='__main__':
    main()
