"use strict";
// Additional full E,F,G bound on the unchanged sphere of R414/R416.
const formulas=`J=5.757e-6
Ju=8.248e-7
L=1.001
bprime=2*a*(.000177+u*5.705e-8)
gamY=.0388*(bprime+L*a*T^2)
gamZ=.0388*(bprime*a*T+L*T)
shift=.0388*(pp*a*J+v*(J+2*u*Ju))
nativeE=2*shift+shift^2+v*(gamY^2+gamZ^2)
nativeF=p*a*J*shift
errE=nativeE+2*Xx+Xx^2+Yx^2+Zx^2
errF=nativeF+(1+Xx)*dx*R+Yx*R+Zx*z*R
norm=(errE+errF)/(1-nativeE-nativeF)`;
function run(verify=true){const fs=require("fs"),path=require("path"),crypto=require("crypto"),read=n=>fs.readFileSync(path.join(__dirname,n),"utf8"),src=read("3f95_r262_spatial_wing_complete_geometry.cjs");
 if(crypto.createHash("sha256").update(src).digest("hex")!=="bf4cecbf4ca0164c0a6d634d7273c0428082d057ec26f5bc588b4bc727830fd4")throw Error("different R416 geometry");
 const g=require("./3f95_r262_spatial_wing_complete_geometry.cjs");
 if(verify)g.run();
 let method=g.fullBound.toString();
 function once(a,b){if(method.split(a).length!==2)throw Error("changed R416 radial loop");method=method.replace(a,b);}
 once("let det=Infinity,mn=Infinity,worst=null","let eps=0,peak=null,ef=0,ff=0,det=Infinity,mn=Infinity,worst=null");
 once("if(end.lambda[0]","const gm=evalLines(formulas,end);if(gm.norm[1]>eps){eps=gm.norm[1];peak=[j,i];}ef=Math.max(ef,gm.errE[1]);ff=Math.max(ff,gm.errF[1]);\n if(end.lambda[0]");
 once("return {strips:rows.length","return {eps,peak,ef,ff,strips:rows.length");
 const q=Function("module","require",read("3f95_r262_unequal_grip_preserved_strip.cjs")+"\nreturn q;")({},undefined),
 cells=require("./3f95_r262_spatial_radial_controls.cjs").taperProof(q);
 const f=Function("formulas","return "+method)(formulas),out=f(cells,g.forms,g.enclosureKernel());if(!(out.eps<.00044640&&out.ef<.000123277&&out.ff<.000323444))throw Error("whole R414 metric");return out;
}
if(typeof module!=="undefined")module.exports={run,formulas};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run()));
