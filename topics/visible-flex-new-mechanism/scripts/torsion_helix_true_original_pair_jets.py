"""Certify the entire original continuous ribbon's two-sided rolling-ball jets."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import subprocess
import tempfile
import time
import numpy as np
from flint import arb,ctx
from torsion_helix_certified_closed_frenet_ribbon import fold,TrueCurve,Integrator,exact,ball
from torsion_helix_true_continuous_support import restore,integer_cloud,curve_bounds
from torsion_helix_true_band_minimax import ScientificCheckpoint,json_safe


def below(x):
    return int((x*10**12).lower().floor().fmpz())*Q(1,10**12)


def runhelper(path,c,p,lo,ns,nu,bound):
    if bound<0 or bound>2**63-1:raise ArithmeticError('Unsafe integer sphere threshold')
    with tempfile.TemporaryDirectory(prefix='sheetpairs_') as d:
        fn=Path(d)/'grid.dat'
        with fn.open('wb') as f:
            np.array([len(c),ns,nu,bound],dtype='<i8').tofile(f)
            np.asarray(lo,dtype='<i8').tofile(f)
            np.asarray(c,dtype='<i8').tofile(f);np.asarray(p,dtype='<i8').tofile(f)
        r=subprocess.run([str(Path(path).resolve()),str(fn)],text=True,capture_output=True)
        if r.returncode:raise RuntimeError(r.stderr[-1800:])
        return json.loads(r.stdout)


def control(helper):
    # Layer coordinates are exact integers; compare every ordered pair directly.
    ns,nu=13,5
    idx=np.arange(ns*nu);vals=np.vstack((2*(idx//nu),3*(idx%nu),(idx*7)%9)).T
    target=vals+np.array([1,2,7]);r2=113
    allowed=np.array([3,1,0,-1,-1,-1,-1],dtype=int)
    ans=runhelper(helper,vals,target,allowed,ns,nu,r2)
    near=far=0;worst=None
    for i,p in enumerate(target):
        for j,q in enumerate(vals):
            z=p-q;d=int(z@z)
            if d>r2:continue
            s=abs(i//nu-j//nu);s=min(s,ns-s)
            if abs(i%nu-j%nu)<=allowed[s]:near+=1
            else:far+=1;worst=d if worst is None else min(d,worst)
    if (ans['near_diagonal_node_pairs']!=near or ans['unresolved_far_node_pairs']!=far or ans['worst_squared']!=worst):
        raise ArithmeticError('Independent all-pair integer control failed')
    return ans


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--hermite-spec',required=True);ap.add_argument('--certified-core-return',required=True)
    ap.add_argument('--pair-helper',required=True);ap.add_argument('--ns',type=int,default=4096)
    ap.add_argument('--nu',type=int,default=17);ap.add_argument('--grid-bits',type=int,default=27)
    ap.add_argument('--order',type=int,default=25);ap.add_argument('--precision',type=int,default=144)
    ap.add_argument('--checkpoint-file',default='true_pair_rolling.jsonl')
    o=ap.parse_args();start=time.perf_counter_ns();cp=ScientificCheckpoint(o.checkpoint_file)
    try:
        ctx.prec=o.precision
        if o.ns<40 or o.nu<3 or not 14<=o.grid_bits<=28:raise ValueError('Invalid rigorous grid')
        cc=control(o.pair_helper);cp.save('independent_integer_tree_all_pair_control',cc)
        ret=json.loads(Path(o.certified_core_return).read_text())
        data,ids,box=restore(o.hermite_spec,ret)
        wQ=Q(3,200);rQ=Q.from_float(.27872);r=exact(rQ);w=exact(wQ)
        b=curve_bounds(data,ids,box,r,w)
        # Bound the shape operator everywhere on the transversely extended ruled sheet.
        KP=(b['K']+(b['K']**2+4).sqrt())/2
        best=None
        for j in range(25,125):
            a=arb(j)/1000
            W=w+a;extent=(1+W*W).sqrt()
            H=b['K']*extent+W
            A=(H+(H*H+4).sqrt())/2
            N=KP*extent
            jac=(A+(A*A+4*N*N).sqrt())/2
            ambient=a*(1-jac*a)
            cutoff=ambient/(1+w*w).sqrt()
            if bool(a*KP<1) and bool(ambient>0) and (best is None or cutoff>best[0]):
                best=(cutoff,a,ambient,A,N,jac)
        if best is None or not r*KP<1:raise ArithmeticError('Available curvature does not validate the positive diagonal')
        cutoff,a,ambient,A,N,jac=best
        dsQ=4*data.h/o.ns;duQ=2*wQ/(o.nu-1)
        ds=exact(dsQ);du=exact(duQ)
        corner=below(cutoff-2*(ds*ds+du*du).sqrt())
        if corner<=0:raise ArithmeticError('Nodes cannot separate the verified local diagonal region')
        cp.save('all_label_local_normal_graph_jet_theorem',dict(curvature_all_extension=ball(KP),
             local_graph_parameter_radius=ball(a),ambient_convex_ball=ball(ambient),Hessian_P=ball(A),
             derivative_N=ball(N),local_inverse_DE_constant=ball(jac),near_label_radius=ball(cutoff),
             far_required_corner_threshold=str(corner),positive_gap_coefficient=ball(1-r*KP)))
        it=Integrator(data,o.order);query={fold(Q(4*i,o.ns))[1] for i in range(o.ns)}
        end,_,mapping,_=it.run(box,ids,False,query);curve=TrueCurve(end,mapping)
        S=1<<o.grid_bits
        c,n,ec,en=integer_cloud(curve,o.ns,o.nu,wQ,r,S)
        # Exact rational rounding of 2r times the integer normal, coordinatewise.
        rn,rd=rQ.numerator,rQ.denominator
        adjust=np.asarray([[(4*rn*int(v)+rd)//(2*rd) for v in row] for row in n],dtype=np.int64)
        p=c+adjust;ep=ec+2*r*en+arb(3).sqrt()/(2*S)
        # On a product cell containing a violating pair the cross-sheet
        # separation anywhere in the cell is at most this number by the mean value bound.
        dmax=2*r+2*(b['Cs']*ds+b['Cu']*du)
        tail=((b['Cs']**2+dmax*b['Css'])*ds**2+(b['Cu']**2+dmax*b['Cuu'])*du**2)/2
        threshold=(4*r*r+tail).sqrt()+ec+ep
        sq=int(((threshold*S)**2).upper().ceil().fmpz())
        # Table indexed by absolute circular arclength grid index. Entries
        # give the largest transverse index difference certainly inside the local theorem.
        allowed=[]
        for i in range(o.ns//2+1):
            j=o.nu-1
            while j>=0 and (i*dsQ)**2+(j*duQ)**2>=corner*corner:j-=1
            allowed.append(j)
        ans=runhelper(o.pair_helper,c,p,allowed,o.ns,o.nu,sq)
        verdict=(ans['unresolved_far_node_pairs']==0)
        witness=None
        if not verdict:
            def site(i):
                s,u=divmod(i,o.nu)
                return curve.point_normal(Q(4*s,o.ns),-wQ+2*wQ*u/(o.nu-1))
            p1,n1=site(ans['source']);p0,n0=site(ans['target'])
            vec=[p1[j]+r*n1[j]-p0[j]+r*n0[j] for j in range(3)]
            slack=sum(a*a for a in vec)-4*r*r
            witness=dict(source=ans['source'],target=ans['target'],true_squared_ball_gap=ball(slack),
                         negative_proved=bool(slack<0))
        out=dict(all_continuous_original_rolling_jets_proved=verdict,exact_integer_pair_search=ans,
             candidate_witness=witness,potential_bad_cell_second_derivative_tail=ball(tail),
             integer_filter_squared=sq,grid_bits=o.grid_bits,ns=o.ns,nu=o.nu,
             near_radius=ball(cutoff),corner_threshold=str(corner),source_r=str(rQ),
             source_hashes={str(k):hashlib.sha256(Path(k).read_bytes()).hexdigest() for k in
                            [o.hermite_spec,o.certified_core_return,o.pair_helper]},
             scope='This concerns all original-to-original contact jets on the exact closed ribbon. Auxiliary weights, full continuous envelope reach and a closed isometric flow remain separate.',
             science_ns=time.perf_counter_ns()-start)
        cp.save('continuous_original_to_original_complete_test',out)
        print(json.dumps(json_safe(out),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close();print('CONTINUOUS_ORIGINAL_PAIR_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
