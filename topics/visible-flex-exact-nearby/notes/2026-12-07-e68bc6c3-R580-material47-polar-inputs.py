"""Build the new 47-mode design ports and enclose physical moments 25..46."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile

notes = Path(__file__).resolve().parent
area = Path(sys.argv[1]).resolve()

def run(source, *args):
    with tempfile.NamedTemporaryFile(suffix=".mjs", mode="w", dir=notes) as script:
        script.write(source)
        script.flush()
        return subprocess.check_output(["node", "--max-old-space-size=6000", script.name, *args], text=True)

def once(text, old, new):
    if text.count(old) != 1:
        raise ValueError("source convention changed: " + old)
    return text.replace(old, new)

moment = (notes / "2026-12-07-e68bc6c3-R570-verified-polar-meridian.mjs").read_text()
moment = once(moment, "for(let j=1;j<=24;j++)intervals.push", "for(let j=25;j<=46;j++)intervals.push")
reader = "import {readBalancedMeridianInput} from './2026-12-07-e68bc6c3-R580-balanced-meridian-input.mjs';\n"
moment = moment[:moment.index("if(process.argv[1]&&import.meta.url===")] + """
const source = readBalancedMeridianInput(process.argv[2]);
console.log(JSON.stringify({state:source.stateSha256,clock:source.timesSha256,rows:physicalPolarMoments(source.cutState)}));
"""
out = json.loads(run(reader + moment, area))
if [len(side["intervals"]) for side in out["rows"]] != [23, 23]:
    raise ValueError("each cap must supply its mean and 22 new moments")
(area / "material47-signed-caps.json").write_text(json.dumps(out, separators=(",", ":")))
print("SIGNED_CAP_MOMENTS", out["state"], [(r["rawWeakWiener"], r["primitiveRemainder"]) for r in out["rows"]], flush=True)

# The numerical design uses only the common endpoint trace, acceleration, and
# fixed metric. Its observation is subsequently checked in the complete weak norm.
design = reader + """
import {writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createFrozenMetric} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
import {logBump,logBumpJet} from './2026-12-06-e68bc6c3-R487-physical-log-bump-time-jets.mjs';
import {angularPhysics} from './2026-12-06-e68bc6c3-R487-low-schur-field.mjs';
import {mobiusCosineMatrix} from './2026-12-06-e68bc6c3-mobius-scalar-boundary-wrapper.mjs';
import {scalarPolarPort} from './2026-12-06-e68bc6c3-amplitude-full-threefold-scalar-polar-boundary.mjs';
const dir=process.argv[2],packet=readBalancedMeridianInput(dir),state=packet.cutState,p=packet.jets;
const metric=createFrozenMetric(packet.metricData,{eta:p.eta,lambda:p.lambdaMetric,logBump,logBumpJet});
const V=mobiusCosineMatrix(96,64,.43),ports=[0,1].map(side=>{
 const i=side?p.times.length-1:0,t=p.times[i],row=state.Z[side],r=metric.at(t);
 const cf=Array.from({length:p.e},(_,j)=>[row[j],row[p.e+j],p.jets[3*(i*p.e+j)]]);
 const v=V.map(a=>a.reduce((s,w,j)=>s+w*cf[j][0],0));
 const po=scalarPolarPort(v,{w:r.w,north:!!side,pad:6,volterraSteps:160,jacobian:true});
 const problem={state:{...state,lambda:0},times:[t,t],metric,trial:{coefficients:()=>cf},
   kw:{cutoff:()=>({chi:0}),coefficients:()=>({v:[]}),A:0,reference:1,center:0}};
 // Only the two principal flux rows enter this design; both are independent of KW.
 const [radial,mixed]=angularPhysics(problem,512,64)(0,0);
 return {v,p:Array.from(po.p),J:po.J.map(a=>Array.from(a)),mass:r.dEta[0],radial,mixed,d0:po.d0,capDefect:po.normalizedDefect};
});
writeFileSync(join(dir,'material47-polar-design.json'),JSON.stringify({ports,state:packet.stateSha256}));
"""
print(run(design, area), end="")
