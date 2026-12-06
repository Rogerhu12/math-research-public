import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {gunzipSync} from 'node:zlib';
import {fixed,profileFour} from '../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs';
import {makeLibrary} from '../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs';
const dir=process.argv[2],Y=JSON.parse(fs.readFileSync(path.join(dir,'material-y.json'))),{S,interval:I,add,sub,mul,div,square,radical,minimum,maximum}=fixed,L=makeLibrary(),param=[I('-.0625')[0],0n],ampl=[I('3.5137')[0],I('3.5144')[1]];
const P=['m','zero','p'].map(t=>{const all=[];for(let i=0;i<400;i+=10)for(const r of JSON.parse(gunzipSync(fs.readFileSync(path.join(dir,t+'-'+i+'.json.gz'))))){const sum=q=>q.reduce((a,v)=>add(a,L.fi(v)),I(0));all.push([sum(r.P),sum(r.Py)]);}return all;});
const bern=(n,z,p)=>[n,sub(mul(2,z),div(add(n,p),2)),p];
const aMax=y=>add(I('1.15'),mul(I('.568'),y)),G=sub(1,square(I('.568'))),G3=mul(G,radical(G,2n));
let gap=I(0),R=I(0),minP=100n*S,Karea=I(0);for(let j=0;j<396;j++){
 const l=L.fi(Y[j]),r=L.fi(Y[j+1]),h=sub(r,l),p=P.map(q=>[q[j][0],add(q[j][0],div(mul(h,q[j][1]),3)),sub(q[j+1][0],div(mul(h,q[j+1][1]),3)),q[j+1][0]]),pLo=[0,1,2,3].flatMap(k=>bern(p[0][k],p[1][k],p[2][k])).reduce((x,z)=>minimum(x,z[0]),100n*S);
 const [b,v]=profileFour([l[0],r[1]],I(1),param),K=add(b[0],mul(ampl,v[0])),a=aMax(r),sigma=sub(I('.00012'),mul(I('.0011'),l)),den=sub(square([pLo,pLo]),square(sigma));
 if(den[0]<=0n||pLo<=0n)throw Error('positive denominators');
 minP=minimum(minP,pLo);const ka=mul(h,[0n,K[1]]);Karea=add(Karea,ka);gap=add(gap,div(mul(mul(2,sigma),mul(square(a),ka)),den));if(Y[j+1]>.005044)R=add(R,div(mul(I('.00006'),mul(square(a),ka)),G3));}
console.log(JSON.stringify({cells:396,y:Y[396],minP:String(minP),curvatureArea:Karea.map(String),axisGap:gap.map(String),rootAdjustmentUpper:R.map(String),scale:String(S)}));
