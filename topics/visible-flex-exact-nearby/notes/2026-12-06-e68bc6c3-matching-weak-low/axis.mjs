import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {gunzipSync} from 'node:zlib';
import {fixed,profileFour} from '../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs';
import {makeLibrary} from '../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs';
const dir=process.argv[2],Y=JSON.parse(fs.readFileSync(path.join(dir,'material-y.json'))),{S,interval:I,add,sub,mul,div,square,radical,minimum,maximum}=fixed,L=makeLibrary(),lo=I(0),param=[0n,I('.0625')[1]],ampl=[I('2.993')[0],I('2.995')[1]],refs=JSON.parse(fs.readFileSync(new URL('../2026-12-06-e68bc6c3-matching-parametric/root-strip-receipt.json',import.meta.url)));
function hash(a){return crypto.createHash('sha256').update(a).digest('hex');}
const P=[];
for(const t of ['m','zero','p']){
 const summary=crypto.createHash('sha256'),rows=[];for(let j=0;j<437;j+=10){const file=fs.readFileSync(path.join(dir,t+'-'+j+'.json.gz'));summary.update(file);const z=JSON.parse(gunzipSync(file));for(const row of z){const sum=q=>q.reduce((a,v)=>add(a,L.fi(v)),I(0));rows.push([sum(row.P),sum(row.Py)]);}}
 if(summary.digest('hex')!==refs.selectedCompressedChunks[t])throw Error('R445 anchored material source '+t);
 P.push(rows);}
const bern=(n,z,p)=>{const a=div(sub(p,n),2),b=sub(div(add(n,p),2),z);return [z,add(z,div(a,4)),add(add(z,div(a,2)),div(b,4))];};
const aMax=y=>add(I('1.15'),mul(I('.568'),y)),G=sub(1,square(I('.568'))),G3=mul(G,radical(G,2n));
let gap=I(0),R=I(0),minP=100n*S,Karea=I(0);for(let j=0;j<396;j++){
 const l=L.fi(Y[j]),r=L.fi(Y[j+1]),h=sub(r,l),p=P.map(q=>[q[j][0],add(q[j][0],div(mul(h,q[j][1]),3)),sub(q[j+1][0],div(mul(h,q[j+1][1]),3)),q[j+1][0]]),pLo=[0,1,2,3].flatMap(k=>bern(p[0][k],p[1][k],p[2][k])).reduce((x,z)=>minimum(x,z[0]),100n*S);
 const [b,v]=profileFour([l[0],r[1]],I(0),param),K=add(b[0],mul(ampl,v[0])),a=aMax(r),sigma=sub(I('.000066'),mul(I('.0006'),l)),den=sub(square([pLo,pLo]),square(sigma));
 if(den[0]<=0n||pLo<=0n)throw Error('positive denominators');
 minP=minimum(minP,pLo);const ka=mul(h,[0n,K[1]]);Karea=add(Karea,ka);gap=add(gap,div(mul(mul(2,sigma),mul(square(a),ka)),den));if(Y[j+1]>.005044)R=add(R,div(mul(I('.00003'),mul(square(a),ka)),G3));}
const scalar=I('.00000007171'),dq=I('.00000010920409'),u=I('.00000026440'),half=div(add(gap,mul(2,add(scalar,u))),2),band=add(add(half,R),div(dq,2)),rootWidth=add(add(mul(2,half),mul(2,R)),add(scalar,dq));
console.log(JSON.stringify({cells:396,first:Y[396],minAxisPressure:String(minP),curvatureArea:Karea.map(String),axisGap:gap.map(String),radialR:R.map(String),initialHalfWidth:band.map(String),scalarOscillation:String(scalar[1]),rootMomentErrorUpper:String(div(rootWidth,I('3.14159265'))[1]),scale:String(S)},null,2));
