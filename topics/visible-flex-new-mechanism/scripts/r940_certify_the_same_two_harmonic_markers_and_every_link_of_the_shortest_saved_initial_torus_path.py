"""Validate every physical link of the saved initial two-mark path."""
from fractions import Fraction as F
from pathlib import Path
import json
from flint import arb,ctx
import r940_enclose_the_same_two_true_material_endpoints_in_the_positive_harmonic_charts_of_the_complete_parallel_torus as marks
A=marks.A
def main():
    ctx.prec=160;scene=marks.atlas.Scene();mp,M,gs,sites,_=marks.setup(scene,0)
    table=json.loads(next(Path('new-paths').rglob('two-literal-endpoint-harmonic-mark-paths-and-source-labels.json')).read_text())
    rec=json.loads(next(Path('enclosed-pins').rglob('directed-registered-harmonic-world-witness.json')).read_text())
    endpoints=sorted(rec['sources'][0][0],key=lambda p:p['material'])
    if [p['material'] for p in endpoints]!=[969,2249]:raise ArithmeticError('wrong fixed harmonic endpoints')
    def hull(pair):
        a,b=map(F,pair)
        if a>b:raise ArithmeticError('bad coordinate interval')
        return A((a+b)/2)+arb(0,A((b-a)/2))
    trueends=[[hull(d) for d in p['world_bounds']] for p in endpoints]
    path=table['paths']['actual-area-normalized-parallel-0-227'];z=path['source_labels']
    for a,p in zip(trueends,(path['xyz'][0],path['xyz'][-1])):
        if max(abs(float(x)-q) for x,q in zip(a,p))>.0002:raise ArithmeticError('source registration')
    X=[trueends[0]]
    for p in z[1:-1]:
        W=mp.true_six(tuple(F.from_float(v) for v in p))
        X.append(marks.paid.marked_value(marks.prev.six(W,gs,M),sites))
    X.append(trueends[1])
    R=A(F(95379,100000));total=arb(0);edges=[]
    for a,b in zip(X,X[1:]):
        d=marks.norm(marks.first.minus(a,b))
        if not (d<2*R):raise ArithmeticError('reach window')
        arc=2*R*(d/(2*R)).asin();total+=arc
        edges.append([str(marks.prev.dom.upper(d,10**12)),str(marks.prev.dom.upper(arc,10**12))])
    out=dict(mark_indices=[p['material'] for p in endpoints],stations=len(X),radius='95379/100000',
             certified_upper=str(marks.prev.dom.upper(total,10**11)),nominal_upper=path['scalar'])
    Path('directed-two-true-harmonic-mark-initial-distance-upper.json').write_text(json.dumps(dict(summary=out,source=z,edges=edges)))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
