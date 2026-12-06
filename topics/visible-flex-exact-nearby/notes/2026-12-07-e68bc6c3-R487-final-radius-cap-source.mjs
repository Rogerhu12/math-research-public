import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {signedFinalPolarSources} from './2026-12-06-e68bc6c3-R487-low-schur-signed-final-polar-sources.mjs';
const P=pairedFieldPrimitives(),{ONE,as,I,ep,sub,add,mul,div,sq,one,two,max,upper}=P;
function root(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const sqrt=a=>[root(a[0]*ONE),root(a[1]*ONE)+1n],ival=a=>[as(a[0])[0],as(a[1])[1]],q=a=>[BigInt(a.loQ128),BigInt(a.hiQ128)];
const source=(n,sha)=>{const b=readFileSync(new URL('./'+n,import.meta.url)),hash=createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
 if(hash!==sha)throw Error('wrong signed source receipt '+n+': '+hash);return JSON.parse(b);};
export function refinedActualNorthPort(packet,F,G) {
 if(F.identity.stateSha256!==packet.stateSha256||G.identity.stateSha256!==packet.stateSha256||F.identity.timesSha256!==packet.timesSha256||G.identity.timesSha256!==packet.timesSha256)throw Error('inconsistent field/clock');
 const data=G.parts.signedForcing,rad=F.parts.residual.metricPrimitive.finalLog,log=ival(rad),w=[ep(log[0])[0],ep(log[1])[1]],u=ival(data.cutRadialU.north),
 cap=signedFinalPolarSources(packet.current,{w,u},1,7,[7,46]),T=as(packet.currentTimes.at(-1)),rows=[];let total=[0n,0n],three;
 for(const r of data.completeLowWithSignedCaps.rows){const j=r.j,bs=q(r.south),bn=cap.moments[j],i=q(r.integral),pS=q(r.primitiveTimesOneMinusTOverEnd),pN=q(r.primitiveTimesTOverEnd),
  pm=sq(as(r.centeredPrimitiveL2Upper)),pol=div(mul(T,sub(add(sq(bs),sq(bn)),mul(bs,bn))),I(3)),cross=mul(two,sub(mul(bs,pS),mul(bn,pN))),
  v=div(sq(add(i,add(bs,bn))),mul(T,I(1+9*j*j))),n=mul(I(j?2:1),add(v,add(pm,add(pol,cross))));
  if(n[1]<0n)throw Error('inconsistent primitive and cap');total=add(total,[0n,n[1]]);rows.push({j,weakUpper:upper(sqrt([0n,n[1]])[1]),north:cap.receipt.moments[j]});if(j===3)three=upper(sqrt(total)[1]);}
 return {state:packet.stateSha256,clock:packet.timesSha256,logRadius:rad,northWQ128:w.map(String),northCert:cap.receipt,threeModeDualUpper:three,sevenModeDualUpper:upper(sqrt(total)[1]),rows};
}
const P0=readVerifiedPhysicalCache(process.argv[2],process.argv[3]),F=source('2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json','b41f7a62f9d789ecb7581208cd2df6ce656cb2d3'),G=source('2026-12-07-e68bc6c3-R487-continuous-green-and-signed-forcing-receipt.json','94b99d9a12c5b49cfcad590dd54e1f2facfaddc8');
console.log(JSON.stringify(refinedActualNorthPort(P0,F,G),null,2));
