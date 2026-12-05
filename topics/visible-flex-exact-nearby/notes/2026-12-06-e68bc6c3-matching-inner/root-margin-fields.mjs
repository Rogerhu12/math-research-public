import fs from "node:fs";
import path from "node:path";
import {readTrial,makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
import {fixed,profileFour} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const [dir,out]=process.argv.slice(2);
if(!out)throw Error("root-margin-fields.mjs RESAMPLED-ROOTS OUTPUT");
const {S,interval:I,rational:R,add,sub,mul,div,square,absMax,minimum,maximum}=fixed,L=makeLibrary(),zero=I(0);
const tags=["m","zero","p"],caches=new Map(),Y=JSON.parse(fs.readFileSync(path.join(dir,"material-y.json")));
function get(k){const key=k-k%10;if(!caches.has(key)){if(caches.size>1)caches.delete(Math.min(...caches.keys()));caches.set(key,tags.map(t=>readTrial(path.join(dir,t+"-"+key+".json.gz"))));}return caches.get(key).map(t=>t[k%10]);}
const bs=[0n,S/4n,S/2n].map(v=>{const x=[v,v],v2=square(x);return [div(sub(v2,x),2),sub(1,v2),div(add(v2,x),2)];});
function weighted(v,b){return v.reduce((r,x,i)=>add(r,mul(x,b[i])),zero);}
function parameterControls(values){const a=bs.map(b=>weighted(values,b));return [a[0],sub(mul(2,a[1]),div(add(a[0],a[2]),2)),a[2]];}
const val=(s,f,d,j)=>L.fi((f==="P"?(d?s.Py:s.P):s[f][d])[j]??0);
const energy=I(".000001291"),jac=I(".000245");
const rows=[];
for(let k=0;k<436;k++){
 if(Y[k]<.005)continue;
 const lh=L.fi(Y[k]),rh=L.fi(Y[k+1]),h=sub(rh,lh),left=get(k),right=get(k+1);
 const range=(f,j)=>{const node=(q,d)=>parameterControls(q.map(z=>val(z,f,d,j))),ap=node(left,0),ad=node(left,1),bp=node(right,0),bd=node(right,1);
 const weights=[...ap,...bp,...ap.map((v,j)=>add(v,div(mul(h,ad[j]),3))),...bp.map((v,j)=>sub(v,div(mul(h,bd[j]),3)))];
 return [weights.reduce((n,v)=>minimum(n,v[0]),10000n*S),weights.reduce((n,v)=>maximum(n,v[1]),-10000n*S)];};
 const constant=range("P",0);let px=zero,pr=zero,qt=zero,qtt=zero;
 for(let j=1;j<=384;j++){const p=absMax(range("P",j)),q=maximum(absMax(range(-1,j)),absMax(range(1,j))),n=BigInt(2*j);
 pr=add(pr,[p,p]);px=add(px,[n*p,n*p]);qt=add(qt,[n*q,n*q]);qtt=add(qtt,[n*n*q,n*n*q]);}
 const width=sub(I(".00006600000001"),mul(I(".0006"),lh)),P=[sub(sub(constant,pr),width)[0],add(add(constant,pr),width)[1]];
 const sig=[0n,I(".0625")[1]],profile=profileFour([lh[0],rh[1]],I(0),sig),A=[I("2.9939")[0],I("2.9945")[1]];
 const kk=profile[0].map((v,j)=>add(v,mul(A,profile[1][j])));
 rows.push({k,l:Y[k],r:Y[k+1],P:P.map(String),px:String(px[1]),qt:String(add(qt,energy)[1]),qtt:String(add(qtt,jac)[1]),K:kk[0].map(String),Kp:kk[1].map(String)});
}
fs.writeFileSync(out,JSON.stringify(rows));console.log(rows.length,rows[0].k,rows.at(-1).k);
