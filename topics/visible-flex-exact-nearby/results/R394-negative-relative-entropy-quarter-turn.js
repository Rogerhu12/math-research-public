"use strict";
// Re-run both pinned full negative enclosures with an independent entropy
// integration step on each *same* certified interval.
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");
const vm = require("node:vm");
const stages = [
  ["R392-original-stretched-oscillator-geometry.js",
   "b45c8bec20faa218cd3caa1cd4c2a83451207ab78a8e6710b710ab613d8598a1"],
  ["../notes/2026-12-05-a95a6ced-frozen-seven-angle-full-geometry.js",
   "6546ed0c4c59f44d5e981f5340bcd41790b00cd66ab01785121a4144983c059e"]
];
const momentTest = `

  const trueMaximumClock=typeof dmax==="undefined"?add(one,mul(rat(2),e)):dmax;
  const trueRelabelMean=typeof m7==="undefined"?mul(e,A2max):m7;
  check(trueMaximumClock[1]<rat(1166,1000)[0]&&trueRelabelMean[1]<rat(33,1000)[0],"variance inputs from the actual angular clock");
  const coefficientSum = add(pow(rat(114,100),2),mul(rat(871,1000),rat(1000,6*883)));
  const variance = div(mul(mul(pow(lam,2),rat(1166,1000)),mul(half,coefficientSum)),pow(rat(967,1000),2));
  check(mul(half,variance)[1]<rat(104,10000)[0],"initial normalized entropy");
  let energy=rat(104,10000),meanError=zero;
`;
const entropyStep = `
let eSquared=pow(e0,2),d0=div(mul(H,z),sd),vinv=hi(mul(wm,d0));
  let kineticGain=hi(mul(rat(2),mul(b,sub(eSquared,one))));
  let weightGain=hi(mul(mul(b,eSquared),pow(add(one,vinv),2)));
  let growth;
  if(i<im){
   let elogLo=lo(sub(sub(sub(div(one,mul(rat(2),x1)),div(mul(rat(3),x2),mul(rat(2),q))),b),b2));
   growth=hi(max(sub(kineticGain,mul(rat(2),elogLo)),weightGain));
  }else{
   let elogHi=hi(sub(sub(sub(div(one,mul(rat(2),x0)),div(mul(rat(3),pow(x0,2)),mul(rat(2),hi(q)))),lo(b)),lo(b2)));
   growth=hi(max(kineticGain,add(mul(rat(2),elogHi),weightGain)));
  }
  // The clipped final cell can have smaller length, so a negative growth rate is discarded there.
  if(i+1===N)growth=pos(growth);
  let oldEnergy=energy;energy=hi(div(energy,sub(one,mul(dx,growth))));
  let energyEnvelope=hi(max(oldEnergy,energy));if(i<im)energyEnvelope=hi(mul(energyEnvelope,eSquared));
  meanError=hi(div(add(meanError,mul(mul(rat(2),dx),mul(b,energyEnvelope))),sub(one,mul(mul(rat(2),dx),mul(b,eSquared)))));
  if(i+1===im)energy=hi(mul(energy,eSquared));
  if(i+1===N){let lreal=div(v,sd),apos=div(one,z),mabs=hi(div(u,w)),X=hi(mul(apos,mabs));let ly=lo(lreal),slope=hi(div(X,add(ly,rt(add(pow(ly,2),pow(X,2))))));let qm=hi(mul(d0,rt(mul(mul(rat(2),energy),add(one,meanError)))));let quarter=hi(mul(rat(355,226),add(lreal,mul(slope,mul(apos,qm)))));check(energy[1]<rat(3318,100000)[0]&&meanError[1]<rat(101,10000)[0]&&qm[1]<rat(18546,100000)[0],"terminal entropy and mixed moment");

    check(u[1]<rat(497,1000)[0]&&div(G,mul(rat(2),w))[1]<rat(58)[0],"physical root gap and angular derivative for R393");
    const measured=[energy[1],meanError[1],qm[1],lreal[1]];
    for(let j=0;j<measured.length;j++) check(measured[j]<tableLimits[j][0],"printed endpoint enclosure");
    check(quarter[1]<quarterTarget[0],"quarter turn");
    const one23=rat(123,100);const cos123=sub(add(sub(one,div(pow(one23,2),rat(2))),div(pow(one23,4),rat(24))),div(pow(one23,6),rat(720)));
    check(cos123[0]>rat(1,3)[1]&&add(quarterTarget,mul(rat(35,1000),rat(355,226)))[1]<one23[0],"interpolation margin");
    console.log({energy:f(energy[1]),mean:f(meanError[1]),mL1:f(qm[1]),ell:f(lreal[1]),quarter:f(quarter[1])});}

`;
function insertOnce(source, anchor, text) {
  const start=source.indexOf(anchor);
  if(start<0||source.indexOf(anchor,start+anchor.length)>=0) throw Error("Unexpected source anchor: "+anchor);
  return source.slice(0,start)+text+source.slice(start);
}
for(const [i,[file,checksum]] of stages.entries()){
  const input=fs.readFileSync(path.join(__dirname,file),"utf8");
  const actual=crypto.createHash("sha256").update(input,"utf8").digest("hex");
  if(actual!==checksum)throw Error("Source hash mismatch: "+file);
  let program=insertOnce(input,"let sl=zero",momentTest+
    
    "\nconst quarterTarget=rat("+(i===0?"1171240":"1171064")+",1000000);"+
    "\nconst tableLimits=["+(i===0?"33177968,10090673,185455909,567376956":"33166996,10085217,185443911,567285728")+"].map(y=>rat(y,1000000000));\n");
  program=insertOnce(program,"  let dist=mul(dx,ss)",entropyStep);
  vm.runInNewContext(program,{console},{filename:file});
}
