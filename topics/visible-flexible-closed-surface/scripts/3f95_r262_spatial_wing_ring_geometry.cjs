"use strict";
const rotationEquations=`amp=.000336
rate=.019
accel=1.152
dist=.00222
dv=amp+rate*dist
incline=amp+2*dv/(2*lambda-dv)
supportRot=support-amp*dist-.44*incline
lambdaRot=lambda-dv
FGRot=FG+dv
bRot=bK+rate*R
aRot=aK+2*rate*sqrt(lamSq)+accel*dist+rate^2*dist
mkRot=(bRot+FGRot*R^2*nk)/lambdaRot
lkRot=(aRot+2*FGRot*bRot+FGRot^2*R^2*nk)/lambdaRot^2
detRot=(9.01-nk)*(9.01-lkRot)-mkRot^2`;
function exactNorms(controls,q){
 const z=q(0),Q=q(1),L=q(309,1000),limits=[q(336,1000000),q(19,1000),q(1152,1000)],abs=x=>x.less(z)?z.minus(x):x;
 const max=[z,z,z];for(const row of controls){if(row.length!==9||row.some(n=>!Number.isSafeInteger(n)))throw Error("physical controls");let c=[z,z,z,...row.map(n=>q(BigInt(n),1n<<40n)),z,z,z],d=5,knots=[...Array(6).fill(z),...Array.from({length:9},(_,i)=>q(i+1,10)),...Array(6).fill(Q)];
 for(let j=0;j<3;j++){for(const v of c)if(max[j].less(abs(v)))max[j]=abs(v);
 c=c.slice(1).map((v,i)=>v.minus(c[i]).times(q(d)).over(knots[i+d+1].minus(knots[i+1])).over(L));d--;knots=knots.slice(1,-1);}}
 if(controls.length!==9||max.some((v,j)=>!v.less(limits[j])))throw Error("rotation derivative upper");
 return max.map(v=>v.number());
}
function bounds(g,rows){
 const forms={...g.forms,end:g.forms.end+"\n"+rotationEquations};let body=g.fullBound.toString();
 function one(a,b){if(body.split(a).length!==2)throw Error("R416 curvature consumer");body=body.replace(a,b);}
 one("let det=Infinity,mn=Infinity,worst=null","let rotDet=Infinity,rotSupport=Infinity,rotL=0,det=Infinity,mn=Infinity,worst=null");
 one("if(end.lambda[0]","if(end.detRot[0]<=0||end.nk[1]>=9.01||end.lkRot[1]>=9.01||end.supportRot[0]<=.1106)throw Error('whole rotated tube '+[j,i,end.detRot,end.supportRot]);rotDet=Math.min(rotDet,end.detRot[0]);rotSupport=Math.min(rotSupport,end.supportRot[0]);rotL=Math.max(rotL,end.lkRot[1]);\n if(end.lambda[0]");
 one("return {strips:rows.length","return {rotDet,rotSupport,rotL,strips:rows.length");
 return Function("return "+body)()(rows,forms,g.enclosureKernel());
}
function run(verify=true){const fs=require("fs"),path=require("path"),crypto=require("crypto"),read=(n,h)=>{const s=fs.readFileSync(path.join(__dirname,n),"utf8");if(crypto.createHash("sha256").update(s).digest("hex")!==h)throw Error(n);return s;};
 const a=read("3f95_r262_spatial_wing_ring_rotations.cjs","f74c55502c1c553529b789e3ebfa274c00739e93a5b809b6e5806624845e40da"),b=read("3f95_r262_spatial_wing_complete_geometry.cjs","bf4cecbf4ca0164c0a6d634d7273c0428082d057ec26f5bc588b4bc727830fd4"),
 ra=read("3f95_r262_unequal_grip_preserved_strip.cjs","8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5"),
 bb=read("3f95_r262_spatial_radial_controls.cjs","fccd65724e033fe42f51d72b9b59c838880df3513bfd8ff3c59f7d985282d7bb"),
 g=require("./3f95_r262_spatial_wing_complete_geometry.cjs"),q=Function("module","require",ra+"\nreturn q;")({},undefined);
 if(verify)g.run();
 const norms=exactNorms(Function("module",a+"\nreturn controls;")({}),q),r=bounds(g,Function("module",bb+"\nreturn taperProof;")({})(q));
 return {rotation:norms,wholeShape:r,curvature:9.01,reach:.1106};
}
if(typeof module!=="undefined")module.exports={rotationEquations,exactNorms,bounds,run};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run()));
