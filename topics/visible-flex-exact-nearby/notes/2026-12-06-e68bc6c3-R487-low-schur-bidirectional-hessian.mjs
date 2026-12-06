import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
const {ONE,I,as,cd,add,sub,neg,mul,div,sq,hull,zero,one,two,min,max,absTop,ep,upper,originals,cutMatrix,restrict}=pairedFieldPrimitives();
export function differencePacket(A,B){
 const times=Array.from(new Set([...A.times,...B.times,5.05,6])).sort((a,b)=>a-b),e=Math.max(A.e,B.e),zz=Array(6).fill(zero);
 if(A.times[0]!==B.times[0]||A.times.at(-1)!==B.times.at(-1))throw Error('two boundary clocks differ');
 function endpoint(key){const v=[];for(let k=0;k<2;k++)for(let j=0;j<e;j++)v.push(sub(j<B.e?as(B[key][k*B.e+j]):zero,j<A.e?as(A[key][k*A.e+j]):zero));return v;}
 function supply(S){let prev=-1,p;
  return (l,r)=>{let a=0,b=S.times.length-1;while(b-a>1){const m=(a+b)>>1;if(S.times[m]<=l)a=m;else b=m;}
   if(r>S.times[a+1])throw Error('crossed original cell');if(a!==prev){p=originals(S,a);prev=a;}
   const mat=cutMatrix(S.times[a],S.times[a+1],l,r);return mat?p.map(c=>restrict(c,mat)):p;};}
 const X=supply(A),Y=supply(B);
 return {times,e,start:endpoint('start'),end:endpoint('end'),originalControls:i=>{const l=times[i],r=times[i+1],x=X(l,r),y=Y(l,r);
  return Array.from({length:e},(_,j)=>(y[j]??zz).map((c,k)=>sub(c,(x[j]??zz)[k])));}};
}
export function strictPairedHessian(A,B,radii,tag='.045'){
 const packet=differencePacket(A,B),e=packet.e,warp=as(.43),den=sub(one,sq(warp)),dA=div(mul(I(3),add(one,sq(warp))),den),hB=div(mul(I(3),warp),den),
  expo=Array.from({length:e+3},(_,j)=>ep(mul(I(tag),I(j))[1])[1]),wi=ep(I('.00011536')[1])[1],eU=I('.000648')[1],T=packet.times.at(-1),keys=['aW','st','tt'],all={},l1={},pol={},worst={};
 for(const k of keys){all[k]=0n;l1[k]=0n;pol[k]=0n;}
 function timesJ(v,odd){const out=Array.from({length:v.length+1},()=>zero);for(let j=0;j<v.length;j++){out[j]=add(out[j],mul(dA,v[j]));if(odd&&!j)continue;const c=mul(hB,v[j]);out[j+1]=add(out[j+1],c);if(!odd||j!==1)out[Math.abs(j-1)]=add(out[Math.abs(j-1)],c);}return out;}
 const da=v=>timesJ(v.map((a,j)=>mul(I(-j),a)),true),daa=v=>timesJ(da(v).map((a,j)=>mul(I(j),a)),false),
  plus=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,j)=>add(a[j]??zero,b[j]??zero)),
  zn=a=>a.reduce((v,x,j)=>v+cd(absTop(x)*expo[j],ONE),0n);
 const out=visitBalancedElements(packet,[],(i,l,r,c)=>{
  const left=l-4.63176731631274-1e-12,right=r-4.63176731631272+1e-12,ww=radii(left,right),uu=radii.u(left,right),inv=div([wi,wi],as(ww[0]))[1],inv2=cd(inv*inv,ONE),h=sub(as(r),as(l))[1],du=right<.015625||left>2.125?0n:eU,u=[as(uu[0])[0]-du,as(uu[1])[1]+du],
   v=c.v.map(a=>a.reduce(hull)),p=c.p.map(a=>a.reduce(hull)),vy=da(v),py=da(p.map((z,j)=>sub(z,mul(u,v[j])))),tt=plus(daa(v),p.map(z=>mul(u,z))),z={aW:cd(zn(vy)*inv,ONE),st:cd(zn(py)*inv2,ONE),tt:cd(zn(tt)*inv2,ONE)};
  for(const k of keys){if(z[k]>all[k]){all[k]=z[k];worst[k]=[i,l,r];}l1[k]+=cd(h*z[k],ONE);if(l<.50000001||r>T-.50000001)pol[k]=max(pol[k],z[k]);}
 });
 const encode=v=>Object.fromEntries(Object.entries(v).map(([k,x])=>[k,upper(x)]));
 return {first:A.e-1,second:B.e-1,cells:out.cells,strip:tag,sup:encode(all),integral:encode(l1),polar:encode(pol),worst,bubbleDifference:out.ca.reduce((s,x,j)=>max(s,absTop(x),absTop(out.cb[j])),0n).toString()};
}
