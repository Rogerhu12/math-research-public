/** Run with Node 22 or later. All scientific bounds use the original outward Q128 arithmetic. */
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {scalarParts} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';

const read=name=>readFileSync(new URL('./'+name,import.meta.url),'utf8');
const sha=s=>createHash('sha256').update(s).digest('hex');
const files=[...scalarParts,'2026-12-06-e68bc6c3-amplitude-scalar-witness-R487-848-clock.json',
 '2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',
 '2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json'];
const expected=[
 "7321bf8803bd9c293b8ddda1b398c89c1ba134e0d1ebb52b344545d18c18c50f",
 "668c7139ced798485b55da40cf9ecfdc81763c6fbf2df5e5d86ba7a75cc29741",
 "794c51bdb53e4eceb2992db8eff7cf5224d446947104ea53b4c2ce7b2b4ced86",
 "de068579e9d371c222b81031d0ff64be2b78c058419f9e0b032b8ef869139cc8",
 "9aaad0744f2ba2cceff49d5d6a15e17d9a047297f41acd112ffca55f310a4368",
 "be8d51c76829c2e7c1cc6da66ed70dfd5360a884c74ee6e1d8b6b2dbc29ca7bd",
 "48d24238de80ec4ed131d924e3b07d0a4accf4b449779274b72525a46df6df51",
 "a0cdee419f8fdfc5687492b19d579bcbdee0fa3581b0003773f1252e0e35b31e",
 "54665ad3a57618c8cd351716aa855e1bff44ed6becf4f39392c2edf9b10d5755",
 "178e37ca683b774c283c3dc2dd98b14723824e1a2ae142c8873fb029657cd127"
];
const inputs=files.map((f,i)=>{const obj=JSON.parse(read(f));
 if(sha(JSON.stringify(obj))!==expected[i])throw Error('input identity: '+f);return obj;});

// This earlier standalone certificate has no export API. Evaluate only its fixed,
// verified definitions, up to (but excluding) its historical certification driver.
const old=read('2026-12-06-e68bc6c3-amplitude-two-control-conformal-turning-certificate.mjs');
if(sha(old)!=='5141bce5785467d51ee425f75f88d1819cf23133db7fc90632c04bc3b55353fa')throw Error('changed clock constructor');
const mark='function certifyAmplitudes(data){';
if(old.split(mark).length!==2)throw Error('clock-constructor boundary');
const {ONE,qr,I,add,sub,mul,div,sq,abs,min,max,hull,one,zero,two,pt,neg,hex,sqrt,ex,chartJets,cliGate}
 =Function(old.split(mark)[0]+';return {ONE,qr,I,add,sub,mul,div,sq,abs,min,max,hull,one,zero,two,pt,neg,hex,sqrt,ex,chartJets,cliGate};')();

// Input arrays are the original integer-coded scalar records, radial clock and R539 receipt.
// Use para = [v,v_T,v_TT]. Geometry functions below cover complete closed cells.
function scalarExact(parts,nodes) {
 const Y=Array.from({length:nodes.length},()=>Array.from({length:129},()=>[null,null,null]));
 for (const item of parts) {
   const t=['v','vt','vtt'].indexOf(item.quantity),scale=BigInt(item.scale);
   const bytes=typeof Uint8Array.fromBase64==='function'?Uint8Array.fromBase64(item.payload):Uint8Array.from(Buffer.from(item.payload,'base64'));
   let off=0;
   function word(){let val=0n,pow=1n,x;do{if(off>=bytes.length)throw Error('truncated');x=bytes[off++];val+=BigInt(x%128)*pow;pow*=128n;}while(x>=128);return val;}
   for(let j=0;j<=128;j++){let pos=0,v=0n,d=0n;while(pos<item.rows){const z=word();let run=1;if(z===0n)run=Number(word()+1n);else d+=z%2n?-(z+1n)/2n:z/2n;
     if(pos+run>item.rows)throw Error('bad run');while(run--){v+=d;const out=Y[item.first+pos++][j];if(out[t])throw Error('duplicate scalar slot');out[t]=qr(v,scale);}}}
   if(off!==bytes.length)throw Error('trailing bytes');
 }
 if(Y.some(r=>r.some(z=>z.some(k=>k===null))))throw Error('missing scalar slot');return Y;
}
function hermite(L,R,h){const [a,b,c]=L,[d,e,f]=R;const k=div(h,I(5)),j=div(sq(h),I(20));const l1=add(a,mul(k,b)),r1=sub(d,mul(k,e));return [a,l1,add(add(l1,mul(k,b)),mul(j,c)),add(sub(r1,mul(k,e)),mul(j,f)),r1,d];}
function halves(B){let rows=[B];while(rows.at(-1).length>1){const A=rows.at(-1);rows.push(A.slice(1).map((x,k)=>div(add(x,A[k]),two)));}return [rows.map(x=>x[0]),rows.slice().reverse().map(x=>x.at(-1))];}
const mid=(a,b)=>div(add(a,b),two), mag=x=>abs(x)[1], point=x=>[x,x], union=B=>B.reduce(hull);
function groupW(l,r,receipt){
 const buf=new ArrayBuffer(8),dv=new DataView(buf);function fromfloat(x){dv.setFloat64(0,x);return hex(dv.getBigUint64(0).toString(16));}
 let w=zero;for(let g=0;g<receipt.upper.length;g++){if(fromfloat(receipt.groups[g+1])[1]>=l[0]&&fromfloat(receipt.groups[g])[0]<=r[1])
   w=[0n,max(w[1],fromfloat(receipt.upper[g][7])[1])];}
 if(!w[1])throw Error('missing positive radius');return add(point(w[1]),I('.000001'));
}
function priceHead(V,P,w,J=24){
 let ev=0n,ep=0n,ea=0n;
 const v=[],p=[],a=[];
 for(let j=0;j<=128;j++){const y=union(V[j]),z=union(P[j]);let ym=j<=J?pt(y):zero,zm=j<=J?pt(z):zero;
   ev+=mag(sub(y,ym));ep+=mag(sub(z,zm));ea+=BigInt(3*j)*mag(sub(y,ym));
   if(j<=J){v.push(ym);p.push(zm);a.push(mul(I(3*j),ym));}}
 const N=Array.from({length:2*J+1},()=>zero);
 const inv=div(one,mul(two,sq(w)));
 for(let j=0;j<=J;j++){N[j]=add(N[j],mul(two,v[j]));
  for(let k=0;k<=j;k++){const f=(j===k?inv:mul(two,inv)),pp=mul(p[j],p[k]),aa=mul(a[j],a[k]);
   N[j-k]=sub(N[j-k],mul(f,add(pp,aa)));N[j+k]=add(N[j+k],mul(f,sub(aa,pp)));}}
 const sumMag=arr=>arr.reduce((s,x)=>s+mag(x),0n);
 const B=N[0][1]+sumMag(N.slice(1))+2n*ev;
 // Subtracted delta squares have a favorable sign. Include the R494/R628 transfer independently.
 return add(point(B),mul(div(two,sq(w)),add(mul(point(sumMag(p)),point(ep)),mul(point(sumMag(a)),point(ea)))))[1]+I('.0007')[1];
}
function radiusRows(parts,clock,receipt,S=2){
 const times=clock.nodes.map(hex),Y=scalarExact(parts,times),origin=neg(times[0]),rows=[];
 for(let i=0;i<times.length-1;i++){let L=times[i],R=times[i+1];if(R[1]<I('.039')[0]||L[0]>I('1.6')[1])continue;let h=sub(R,L);
  let V=Y[i].map((c,j)=>hermite(c,Y[i+1][j],h)),P=V.map(b=>b.slice(1).map((x,k)=>div(mul(I(5),sub(x,b[k])),h)));
  const recur=(V,P,l,r,depth)=>{if(depth){const b=V.map(halves),d=P.map(halves),m=mid(l,r);for(let k=0;k<2;k++)recur(b.map(x=>x[k]),d.map(x=>x[k]),k?m:l,k?r:m,depth-1);return;}
    let L=add(l,origin),R=add(r,origin);let w=groupW(sub(L,I('.000000000002')),add(R,I('.000000000002')),receipt);const W=priceHead(V,P,w);rows.push([L,R,point(W)]);
  };recur(V,P,L,R,S);
 }return rows;
}
function integrateClock(data,rows){
 const P=chartJets(data),L=chartJets(data.amplitude.minus),H=chartJets(data.amplitude.plus);
 const eps=I('.000004063'),lam=I('.00012'),extrapad=I('.0000003'),gate=[I('.015625'),I('.0625')];
 const origin=neg(hex(data.time0)), a=I('.0401'),b=I('1.5985'), maxWidth=I('.00018');
 let sum=0n, mass=0n,total=0n,n=0;
 for(const [sl,sr,W] of rows){
  const tr=[max(sub(sl,origin)[1],a[1]),min(sub(sr,origin)[0],b[0])];if(tr[0]>=tr[1])continue;
  const walk=(x,y)=>{if(y-x>maxWidth[0]){let m=(x+y)>>1n;walk(x,m);walk(m,y);return;}
   const s=[x,y],z=P.jet(s),U=L.jet(s),V=H.jet(s), g=cliGate(s,...gate,false,false);
   const col=mul(I(16384),add(mul(g[0],sub(V[1],U[1])),mul(g[1],sub(V[0],U[0]))));
   // The source bounds all |eta|<=1e-5, both true locks and the subsequent eta control are covered by .000004063.
   let qlo=z[1][0]-mag(mul(eps,col))-extrapad[1];
   qlo-=lam[1];
   // The compact fixed-time integration lies inside both true roots; any nonpositive lower bound contributes zero.
   const zh=sqrt(point(max(0n,qlo)))[0];const h=y-x;
   sum+=div(mul(point(h),point(zh)),add(W,I('.00001')))[0];
   mass+=mul(point(h),point(zh))[0];total+=h;n++;
  };walk(tr[0],tr[1]);}
 return [Number(sum)/2**128,Number(mass)/2**128,Number(total)/2**128,n,String(sum),String(mass)];
}
const [clock,metric,windows]=inputs.slice(7);
const rows=radiusRows(inputs.slice(0,7),clock,windows);
const [integral,action,length,cells,num,znum]=integrateClock({...metric,time0:clock.nodes[0]},rows);
if(rows.length!==1488||cells!==11770||BigInt(num)<I('.37343099776')[1]||BigInt(znum)<I('.65686022507')[1])throw Error('integral gate');
const M=I('1.222896'),m=I('.8'),rad=I('.00074'),pi=qr(22n,7n);
const logSlope=div(mul(pi,sub(sq(M),sq(m))),mul(mul(I(4),rad),mul(M,m)));
const Lam=ex(div(I('.000072405547'),I('.0009'))),d=mul(I('1.01011'),I('.000033138418'));
const ratio=ex(neg(mul(logSlope,d)));
const hybrid=div(mul(mul(mul(I('.7369748'),I('.98')),I('.98989')),ratio),mul(Lam,I('1.01011')));
const drift=mul(mul(mul(two,M),I('1.01011')),add(mul(mul(Lam,I('1.00002')),I('.000005181350')),I('.00000003056446')));
const rate=mul(mul(I(6),hybrid),point(BigInt(num))),reset=div(drift,rate);
if(reset[1]>=I('.000009835')[0])throw Error('finite phase bracket');
const numeric=x=>x.map(v=>Number(v)/2**128);
console.log(JSON.stringify({radialBernsteinCells:rows.length,clockCells:cells,interiorLength:length,
 denominator:'2^128',integralLowerNumerator:num,clockActionLowerNumerator:znum,
 integral,action,logSlope:numeric(logSlope),hybrid:numeric(hybrid),
 unshiftedDrift:numeric(drift),twoLegRate:numeric(rate),reset:numeric(reset)},null,2));
