"use strict";
// Independent exact-reference audits for the developable terminal series.
// No candidate field or continuous shoulder certificate is constructed here.
const frenet=require("./common_finite_collar_frenet.cjs");
const terminal=require("./certified_developable_terminal_series.cjs");
const GUARDS={
  "certified_developable_terminal_series.cjs": "e44fb0d396d78924c4b68df51c033b6f5d15b09799d8dc0733f25d2c3a53a428",
  "common_finite_collar_frenet.cjs": "658c530bdf3d3a68e8eb8733982df59aad9f67a801cc3f9cbc54cdcfd3727ecd",
  "keep_macro_variable_anisotropy.cjs": "b6f37d71a83d829f3ec43900162c9ec7e4fef87608695bc6f51f639247553c0e",
  "raw100_inward_height.cjs": "e87bf1136434e4699a18a1f4cdc4fac9e4d3bc2bd61fc63ed61c0e3500ed0e85"
};
function run(){

const q=frenet.q, TS=terminal.SCALE;
function sqrtFloor(n){if(n<0n)throw Error("sqrt");if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y;}}
function exactSqrtBall(x){const den=1n<<240n,lo=sqrtFloor(x.n*den*den/x.d),hi=lo*lo*x.d===x.n*den*den?lo:lo+1n;return terminal.intervalScalar(q(lo+hi,2n*den),q(hi-lo,2n*den));}
function trigBall(x,sine){const x2=x.mul(x);let term=sine?x:q(1),sum=q(0);const count=40;for(let j=0;j<count;j++){sum=sum.add(j%2?term.neg():term);term=term.mul(x2).div(q(BigInt(sine?(2*j+2)*(2*j+3):(2*j+1)*(2*j+2))));}return terminal.intervalScalar(sum.add(term.div(q(2))),term.div(q(2)));}
const zero=terminal.scalar(q(0)),one=terminal.scalar(q(1)),cs=frenet.polynomial([1],[q(1)],false),sn=frenet.polynomial([1],[q(1)],true);
const radius=q(3,8),R=q(1,4),W=q(1,16),invS=exactSqrtBall(q(256,257));
const raw={R_hex:"0x1.0p-2",W_hex:"0x1.0p-4",odd:[1],even:[],x_odd_cos_hex:["0x1.0p+0"],y_odd_sin_hex:["0x1.0p+0"],z_mean_hex:"0x0.0p+0",z_even_cos_hex:[]};
const circle=terminal.terminalSeries(raw,radius);
const expected=[
 [cs.scale(radius),sn.scale(radius),terminal.scalar(radius.sub(R).mul(W).neg())],
 [cs.mul(invS).neg(),sn.mul(invS).neg(),invS.scale(W)],
 [sn.scale(radius).neg(),cs.scale(radius),zero],
 [zero,zero,zero],
 [sn.mul(invS),cs.mul(invS).neg(),zero],
 [cs.scale(radius).neg(),sn.scale(radius).neg(),zero]
];
const circleChecks=[];
for(let j=0;j<6;j++)for(let a=0;a<3;a++){const got=circle.jets[j][a],want=expected[j][a],centerDistance=got.center().sub(want.center()).size,needed=centerDistance+want.err;if(needed>got.err)throw Error("Circle enclosure not proved "+j+"/"+a+" "+needed+"/"+got.err);circleChecks.push({jet:j,axis:a,bound:q(got.err,TS).toString(),needed:q(needed,TS).toString()});}
const phase=terminal.scalar(q(1,8)),c=terminal.composeFinite([3],[q(1)],false,phase),s=terminal.composeFinite([2],[q(2,7)],true,phase);
const target=frenet.polynomial([3],[q(1)],false).mul(trigBall(q(3,8),false)).sub(frenet.polynomial([3],[q(1)],true).mul(trigBall(q(3,8),true))).add(frenet.polynomial([2],[q(2,7)],false).mul(trigBall(q(1,4),true))).add(frenet.polynomial([2],[q(2,7)],true).mul(trigBall(q(1,4),false)));
const got=c.value.add(s.value),distance=got.center().sub(target.center()).size,needed=distance+target.err;
if(needed>got.err)throw Error("Independent Fourier addition identity failed");

function evaluateCenter(ball,cos,sin){let ck=q(1),sk=q(0),ans=q(ball.re[512],TS);for(let k=1;k<=512;k++){const nc=ck.mul(cos).sub(sk.mul(sin)),ns=sk.mul(cos).add(ck.mul(sin));ck=nc;sk=ns;ans=ans.add(q(ball.re[512+k]+ball.re[512-k],TS).mul(ck)).add(q(ball.im[512-k]-ball.im[512+k],TS).mul(sk));}return ans;}
function sqrtRationalInterval(x){const scale=1n<<240n,v=sqrtFloor(x.n*scale*scale/x.d),w=v*v*x.d===x.n*scale*scale?v:v+1n;return [q(v,scale),q(w,scale)];}
const nonEven=terminal.scalar(q(2)).add(frenet.polynomial([1],[q(1,4)],false)).add(frenet.polynomial([1],[q(1,32)],true));
const inverse=terminal.inverse(nonEven),squareRoot=terminal.inverse(nonEven,true),inverseChecks=[];
for(const point of [[q(1),q(0)],[q(-1),q(0)],[q(3,5),q(4,5)],[q(3,5),q(-4,5)],[q(-5,13),q(12,13)]]){
 const [co,si]=point,exact=q(1).div(q(2).add(co.div(q(4))).add(si.div(q(32))));
 const y=evaluateCenter(inverse,co,si),e=q(inverse.err,TS);if(y.sub(exact).abs().cmp(e)>0)throw Error("Projected inverse did not enclose original non-even input");
 const range=sqrtRationalInterval(exact),z=evaluateCenter(squareRoot,co,si),f=q(squareRoot.err,TS);if(range.some(t=>z.sub(t).abs().cmp(f)>0))throw Error("Projected inverse square root did not enclose original non-even input");
 inverseChecks.push({point:point.map(x=>x.toString()),reciprocal_error_bound:e.toString(),square_root_error_bound:f.toString()});
}
let rejected=0;
for(const action of [()=>terminal.composeFinite([513],[q(1)],false,phase),()=>terminal.composeFinite([-1],[q(1)],false,phase),()=>terminal.composeFinite([2,2],[q(1),q(1)],false,phase),()=>terminal.composeFinite([0],[q(1)],true,phase),()=>terminal.inverse(terminal.scalar(q(-1))),()=>terminal.atanSeries(one)]){
 let yes=false;try{action();}catch(e){yes=true;}if(!yes)throw Error("An invalid input was accepted");rejected++;
}
return {projection_point_checks:inverseChecks,invalid_inputs_rejected:rejected,circle_full_fourier_sixjets:circleChecks.length,circle_checks:circleChecks,finite_composition:{degree:[c.degree,s.degree],needed:q(needed,TS).toString(),bound:q(got.err,TS).toString()},branch:Object.fromEntries(Object.entries(circle.branch).map(([k,v])=>[k,v.map(x=>x.toString())]))};
}
function verifySources(){const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");for(const [name,want] of Object.entries(GUARDS)){const got=crypto.createHash("sha256").update(fs.readFileSync(path.join(__dirname,name))).digest("hex");if(got!==want)throw Error("Audit source changed: "+name);}return {...GUARDS};}
if(require.main===module)process.stdout.write(JSON.stringify({sources:verifySources(),...run()})+"\n");
module.exports={run,verifySources,GUARDS};
