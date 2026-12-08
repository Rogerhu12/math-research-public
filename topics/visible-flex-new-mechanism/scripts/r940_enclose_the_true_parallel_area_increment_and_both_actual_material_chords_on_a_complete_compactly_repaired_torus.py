"""Directed true endpoint areas and both displacement witnesses of the constant parallel."""
from fractions import Fraction as F
from pathlib import Path
import json,os,subprocess
import numpy as np
from flint import arb,ctx
import r940_certify_true_areas_the_displacement_witnesses_and_a_focal_contact_of_the_area_normalized_local_world_torus as previous
import r940_prove_the_complete_compact_world_field_has_an_embedded_regular_constant_parallel_torus_on_every_time_interval as fixed
first=previous.first
dom=previous.dom
A=previous.A
ff=previous.ff

def local_params(m,co):
    # Their exact definitions use the IEEE centers and normalized true directions.
    out=[]
    for p,n,z in zip(m.new['centers'][co],m.new['normals'][co],m.new['coef'][co].reshape(-1,2)):
        if np.any(z):
            out.append(([A(ff(x)) for x in p],first.unit([A(ff(x)) for x in n]),A(ff(z[0])),A(ff(z[1])),
                        1/A(ff(fixed.par.restore.VALUE_WIDTH))**2,1/A(ff(fixed.par.restore.CURVATURE_WIDTH))**2))
    return out

def marked_value(W,sites):
    Z=[list(W[i]) for i in range(3)]
    for p,n,k,h,iv,iq in sites:
        d=first.minus(W[0],p);a=first.dot(d,n);b=first.minus(d,first.scale(a,n));s=first.dot(d,d)
        for c,q,use in ((k,iv,False),(h,iq,True)):
            if c==0:continue
            v=1-q*s
            if v<0:continue
            if not v>0:raise ArithmeticError('unresolved compact-contact marked label')
            amp=first.dot(b,b)/2 if use else arb(1)
            Z[0]=first.plus(Z[0],first.scale(c*v**5*amp,n))
            for j in (1,2):
                da=first.dot(b,W[j]) if use else arb(0)
                dy=c*v**4*(v*da-10*q*first.dot(d,W[j])*amp)
                Z[j]=first.plus(Z[j],first.scale(dy,n))
    outward=first.scale(-1,first.unit(first.cross(Z[1],Z[2])))
    return first.plus(Z[0],first.scale(A(fixed.OFFSET),outward))

def prepare(include_marks=True,all_rows=False):
    ctx.prec=144;kt=int(os.environ['TRUE_STATE'])*16;part=int(os.environ['TRUE_PART']);t=F(kt,16)
    cfg=np.load(next(Path('new-physical').rglob('local-equal-area-world-torus-with-two-period-and-unfiltered-harmonic-moment-controls.npz')))
    w=fixed.par.ActualWorld();mp=dom.Map(w.world,w.repair['controls'],w.repair['labels'],t)
    co=first.blend(cfg['coef'],t)
    M=previous.matrix(co[:5],cfg['affine_basis']);iv=1/A(ff(cfg['width']))**2;gs=[]
    for label,k in zip(cfg['labels'],co[5:]):
        W=mp.true_six(tuple(ff(x) for x in label))
        gs.append((W[0],first.unit(first.cross(W[1],W[2])),k,iv))
    previous.store_maps(mp,M,gs);sites=local_params(w,kt)
    lines=[str(len(sites))]+[' '.join(previous.flat([a,n,k,h,iv,iq])) for a,n,k,h,iv,iq in sites]
    Path('compact-repair-sites.txt').write_text('\n'.join(lines)+'\n')
    if part==0 and include_marks:
        def at(uv):return marked_value(previous.six(mp.true_six(tuple(uv)),gs,M),sites)
        ep=previous.local.h.registered.ep
        old,mark=ep.marked(mp,kt//16,w.world)
        uv=[[F(v) for v in q] for q in mark['raw_centers']]
        # At the unshifted parent, the two points have these true world errors.
        # The two physical maps have Lipschitz product <2.14. The signed
        # normal adds at most the factor 1+d/.08 by the proved raw reach.
        # err encloses the total chord error of the two marked positions.
        rad=ff(mark['world_radius']);err=(A(rad)*(1+arb(1)/10**7)+arb(1)/10**18)*A(F(6))
        chord=dom.length(first.minus(*[at(q) for q in uv]))+arb(0,float(dom.upper(err,10**18))*1.0000001+1e-18)
        extra=w.marks[kt//16][2:];span=dom.length(first.minus(*[at([ff(v) for v in q]) for q in extra]))
        row=dict(t=kt,true_marked_chord=previous.floors(chord),diameter_witness=previous.floors(span),source_world_radius=str(rad))
        Path('true-constant-parallel-marked-witness-'+str(kt)+'.json').write_text(json.dumps(row))
        print('DIRECTED PARALLEL WITNESSES '+json.dumps(row,separators=(',',':')),flush=True)
    den=mp.under.denom;D=2**40
    with open('world-and-trial-patches.bin','wb') as f:
        for i in (range(96) if all_rows else range(24*part,24*(part+1))):
            for j in range(32):
                P=mp.under.data[i,j].astype(object);W=np.zeros((6,6,4),dtype='<i8');W[:,:,:3]=np.asarray((2*P*D+den)//(2*den),dtype=np.int64)
                if np.max(abs(W))>=2**52:raise OverflowError('world rounding')
                W.tofile(f)
    return kt,part

def main():
    kt,part=prepare()
    core=next(Path('scripts').glob('r940_enclose_material_subpatches_of_the_repaired_torus_under_all_three_world_derivatives_using_interval_bernstein_nets.cpp')).read_text()
    core=core[:core.index('inline double mid(')]
    a=core.index('inline I readI');b=core.index('inline V readV',a)
    core=core[:a]+'''inline I readI(istream&s){int64_t l,h;s>>l>>h;
 if(llabs(l)>=(1LL<<52)||llabs(h)>=(1LL<<52)||l>h)throw 9;
 if(l==h)return I(ldexp((double)l,-40));return box(ldexp((double)l,-40),ldexp((double)h,-40));}
'''+core[b:]
    Path('constant-offset-increment.cpp').write_text(core+Path(__file__).with_suffix('.cpp').read_text())
    subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off','constant-offset-increment.cpp','-o','integral'],check=True)
    subprocess.run(['./integral',str(kt),str(part),str(24*32)],check=True)
if __name__=='__main__':main()
