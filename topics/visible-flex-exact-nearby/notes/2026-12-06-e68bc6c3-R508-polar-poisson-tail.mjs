import {readFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {capFormEnvelope} from './2026-12-06-e68bc6c3-R498-positive-cap-form-envelope.mjs';
const read=name=>JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-'+name+'.json',import.meta.url),'utf8'));
const state='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203';
import {positiveReferenceCurvature} from './2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs';
export function globalPolarConstants(model,oracle,root,side,stop=model.L){
 const U=1n<<128n,ceil=(a,b)=>(a+b-1n)/b,prod=(a,b)=>ceil(a*b,U),div=(a,b)=>ceil(a*U,b),max=(a,b)=>a>b?a:b,abs=a=>a<0n?-a:a;
 const {rows,L,bmin,tiny,zeroTraceReserve:alpha}=model;let t=0n,ca=0n,cd=0n,dmin=U,cmin=null,qmax=0n;
 for(const e of rows){if(t>=stop)break;const end=t+e.h;if(end>stop)throw Error('stop must be a radial mesh boundary');
 const z=side?[root[0]+t,root[1]+end]:[root[0]-end,root[1]-t];
 function positive(z,depth=0){const k=oracle.k(z)[0];if(k>0n)return k;if(depth>30)throw Error('no positive subcell');const m=(z[0]+z[1])/2n,a=positive([z[0],m],depth+1),b=positive([m,z[1]],depth+1);return a<b?a:b;}
 let ck;if(end<U/20000n){const v=oracle.rootSlope(side?[root[0],root[1]+end]:[root[0]-end,root[1]]);ck=side?v[0]:-v[1];}
 else ck=(e.k[0]>0n?e.k[0]:positive(z))*U/end;
 if(t<U/20000n){const r=side?[root[0],root[1]+end]:[root[0]-end,root[1]],kp=oracle.rootSlope(r);
 const ktip=side?kp[0]:-kp[1];if(ktip<=0n)throw Error('root slope sign');
 const u=side?ceil(U*391n,1000n):ceil(U*86n,1000n), hb=side?U*63n/1000n:U*220n/1000n, // the whole first layered A/C bound is below this number in absolute value (receipt).
 wr=div(prod(5n*U,e.k[1]+U/1000000n),bmin[0]);const rate=prod(u,hb)+u+wr+U/1000000n;
 ca=max(ca,prod(e.a[1],rate));cd=max(cd,prod(e.d[1],rate));cmin=cmin===null?ck:ck<cmin?ck:cmin;}
 else {cmin=ck<cmin?ck:cmin;ca=max(ca,div(max(abs(e.a[0]-U),abs(e.a[1]-U)),t));cd=max(cd,div(max(abs(e.d[0]-U),abs(e.d[1]-U)),t));}
 dmin=e.d[0]<dmin?e.d[0]:dmin;qmax=max(qmax,div(2n*prod(e.k[1],e.a[1]),bmin[0])+tiny[1]);t=end;}
 if(cmin<=0n||dmin<=0n||t!==stop)throw Error('unpaid continuous positive margin');
 return {alpha,ca,cd,dmin,cmin,qmax,L:stop};
}

function tailPrice(all,part,firstOrder){
 const U=1n<<128n,ceil=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ceil(a*b,U),div=(a,b)=>ceil(a*U,b),lo=(a,b)=>a*b/U;
 const cf=part.cmin,J=BigInt(firstOrder),s0=8n*J*J*U*U, a=part.L,L=all.L,al=all.alpha;
 const cube=(p)=>{let l=0n,r=2n*U;while(r**3n<=p)r*=2n;while(r-l>1n){const m=(l+r)/2n;if(m**3n<=p)l=m;else r=m;}return l;};
 // floor in Q128 units of (c s0)^(1/3), where s0 denotes 8 J^2.
 const lambda=cube(cf*s0),X=lo(a,lambda);
 if(X<2n*U)return null; // monotonically decreasing envelopes
 // U*e^{-x}, outward via a positive 100-term Taylor denominator.
 function em(x){let term=U,sum=U;for(let n=1n;n<=100n;n++){term=lo(term,x)/n;sum+=term;}return div(U,sum);}
 const e2=30n*U, // 4 e^2 <30
 // Upper bounds for (c s)^(1/3) Y(a)^2 and for (c s)^(1/3) Y(a)Y(a/2), for every s>=s0.
  E=div(mul(e2,mul(X,em(2n*X))),a),F=div(mul(e2,mul(X,em(3n*X/2n))),a),
  norm=3n*U+mul(L-a,E),tail=mul(L+a,E)+mul(2n*a,F);
 const wa=z=>{const A=div(mul(z.ca,z.ca),al),D=div(mul(z.cd,z.cd),z.dmin);return A>D?A:D;};
 const price=3n*(mul(wa(part),norm)+mul(wa(all),tail)
 +div(mul(mul(L,L),mul(mul(part.qmax,part.qmax),norm)+mul(mul(mul(all.qmax,all.qmax),L-a),E)),2n*al)
 +div(mul(L,E),lo(al,lo(L-a,L-a))));
 const K=cube(cf*U*U), coef=div(price,K);return {L:a,cmin:cf,Ca:part.ca,Cd:part.cd,dmin:part.dmin,qmax:part.qmax,atLeast:X,rawCoefficient:coef,normalizedCoefficient:ceil(coef,4n)};
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const data=read('amplitude-frozen-conformal-metric-data'),coverage=read('R487-low-schur-complete-material-receipt'),tail=[],Q=1n<<128n;
 if(coverage.ports.id!==state)throw Error('wrong terminal field');
 const oracle=positiveReferenceCurvature(data,4.061398403453756e-6),den=10n**14n;
 for(const side of [0,1]){
  const layers=coverage.ports.turnLayers,first=layers.filter(x=>x.side===(side?'north':'south'))[0].diagonalRatioQ128.map(BigInt),hb=side?63n:220n;
  if(first[0]*1000n< -hb*Q||first[1]*1000n>hb*Q)throw Error('first layer drift gate');
  const M=capFormEnvelope(data,side,4096,layers),root=side?[159915301476523n*Q/den,(159915301476527n*Q+den-1n)/den]:[3965089853288n*Q/den,(3965089853292n*Q+den-1n)/den];
  const all=globalPolarConstants(M,oracle,root,side);
  const intervals=[512,768,1024,1280,1450,1536,1600,1680,1792,1920,2000,2048,2304,2560,2816,3072,3328].map(i=>globalPolarConstants(M,oracle,root,side,M.L*BigInt(i*i)/4096n**2n));
  const ob=o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,String(v)])),output=[];
  for(const J of [978,1120,1575,2048,4096,8192,16384,65536,262144]){
   const list=intervals.map(z=>tailPrice(all,z,J)).filter(Boolean).sort((x,y)=>x.rawCoefficient<y.rawCoefficient?-1:1);
   if(!list.length)throw Error('no valid positive interval');
   output.push({J,...ob(list[0])});
  }
  tail.push({side,global:ob(all),output});
 }
 console.log(JSON.stringify({state,scalePower:128,radialCells:4096,tail},null,2));
}
