"use strict";
// Transport the established central templates across the actual .309 taper using the full fixed g_yy.
function build(source){
 function one(a,x,y){if(a.split(x).length!==2)throw Error("physical fiber evaluator marker "+x);return a.replace(x,y);}
 let f=source;
 const marker=" const excess=iv(q(8).times(B).times(bLo).over(th2)),exUpper=iv(q(8).times(B).times(bHi).over(th2))[1],lamLimit=iv(Q.plus(bHi))[1];";
 f=one(f,marker,` const bPrime=th2.times(S2.times(m2).plus(bHi.times(B))).over(B.times(Q.minus(th2.over(q(2)))));
 const uDivA=q(4).times(q(97,10000)).times(Q.plus(bHi)).times(
  bPrime.plus(th2.times(Q.plus(bHi))).plus(th2.times(Q.plus(bHi).plus(bPrime))));
 const xSlope=q(5387,1000),extra=xSlope.times(xSlope).times(uDivA).times(uDivA).over(q(2));
 const allowed=q(9,10000),loss=allowed.times(allowed).over(q(1999999,1000000));
 const excess=iv(q(8).times(B.times(bLo).minus(loss)).over(th2)),exUpper=iv(q(8).times(B.times(bHi).plus(extra)).over(th2))[1],lamLimit=iv(Q.plus(bHi).plus(extra))[1];`);
 f=one(f,"lam=add(one,mul(allB,qp))","lam=add(add(one,mul([0,allB[1]],qp)),[-iv(loss)[1],iv(extra)[1]])");
 f=one(f,"const bmass=[iv(q(8,15))[0],iv(q(8,15).times(Q.plus(bHi)))[1]];","const bmass=[iv(q(8,15).times(Q.minus(loss)))[0],iv(q(8,15).times(Q.plus(bHi).plus(extra)))[1]];");
 // Only E_*(a,|a'|) has this extra upper. Every transverse normalization uses the actual rho(a,a',u).
 f=one(f,"if(!(largestSlope<2.142&&largestValue<1.39&&K<8.994&&allB[1]<.000177))throw Error(\"quantitative collar input bounds\");",
  "if(!(largestSlope<2.16&&largestValue<1.40&&K<9.10&&allB[1]<.000177))throw Error(\"whole transverse normal curvature\");");
 f=one(f,"const K=thetaHi*largestSlope/(wLo*(1-(thetaHi*largestValue)**2))+1e-10;","const K=thetaHi*largestSlope/(wLo*(1-iv(loss)[1])*(1-(thetaHi*largestValue)**2))+1e-10;");
 f=one(f,"return {controlsSHA,anchors,subpanels,cells:","return {normalizedOriginalWarpY:iv(uDivA)[1],normalizedExtra:iv(extra)[1],normalizedShearSpeedLoss:iv(loss)[1],wholeGraphAbsoluteHeight:iv(q(4).times(q(97,10000)).times(theta))[1]*lamLimit*largestValue+1e-12,controlsSHA,anchors,subpanels,cells:");
 return f;
}
function run(){
 const fs=require("fs"),path=require("path"),crypto=require("crypto");
 const a=fs.readFileSync(path.join(__dirname,"3f95_r262_unequal_cooriented_marked_strip.cjs"),"utf8");
 if(crypto.createHash("sha256").update(a).digest("hex")!=="f1e54bce173d9ff8dab56cef066aa64be8e0d9075c2f459bc2bf40549eaac710")throw Error("unchanged exact central field");
 const f=Function("module","require","__dirname",build(a)+"\nreturn run;")({},require,__dirname);
 return f(96);
}
if(typeof module!=="undefined")module.exports={build,run};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run()));
