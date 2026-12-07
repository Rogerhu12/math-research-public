import {readFileSync} from 'node:fs';
import {moderateMaterialTransfer} from './2026-12-07-e68bc6c3-amplitude-moderate-wave-test.mjs';
import {price} from './2026-12-07-e68bc6c3-amplitude-r540-arrow-transfer.mjs';
import {data} from './2026-12-07-e68bc6c3-R558-finite-material-reference-margin.mjs';
function blockInverseCost(data,bins) {
 const {scale,matrix,orders,capCorners}=data, n=orders.length, S=BigInt(scale), A=[orders.indexOf(10),orders.indexOf(13)],den=10000000n;
 const indices=bins.map(b=>b.map(j=>orders.indexOf(j)));
 if(indices.flat().length!==n||new Set(indices.flat()).size!==n||indices.flat().includes(-1)) throw Error('invalid partition');
 const ans=bins.map(()=>bins.map(()=>0n)), ab=x=>x<0n?-x:x,max=a=>a.reduce((x,y)=>x>y?x:y,0n);
 let sign=0n;for(let h=0;h<16;h++) {
  const m=matrix.map(r=>r.map(BigInt));capCorners.forEach((p,k)=>{m[A[k>>1]][A[k%2]]=BigInt(p[(h>>k)&1])});
  const z=m.map((r,i)=>r.concat(m.map((_,j)=>i===j?1n:0n)));let prev=1n;
  for(let k=0;k<n;k++) {
   const v=z[k][k];if(!v)throw Error('zero pivot');
   for(let i=0;i<n;i++){if(i===k)continue;
    for(let j=0;j<2*n;j++){if(j===k)continue;const x=v*z[i][j]-z[i][k]*z[k][j];if(x%prev)throw Error('non-exact division');z[i][j]=x/prev}
    z[i][k]=0n;
   }prev=v;
  }
  if(prev===0n)throw Error('zero vertex determinant');if(h===0)sign=prev>0n?1n:-1n;if(sign*prev<=0n)throw Error('vertex determinant changed sign');
  for(let i=0;i<n;i++)for(let j=0;j<n;j++){
   let t=0n;for(let k=0;k<n;k++)t+=m[i][k]*z[k][n+j];if(t!==(i===j?prev:0n))throw Error('inverse check');
  }
  for(let i=0;i<bins.length;i++)for(let j=0;j<bins.length;j++) {
   const R=indices[i],C=indices[j];
   const a=max(R.map(k=>C.reduce((s,l)=>s+ab(z[k][n+l]),0n)));
   const b=max(C.map(l=>R.reduce((s,k)=>s+ab(z[k][n+l]),0n)));
   const f=R.reduce((s,k)=>s+C.reduce((t,l)=>t+z[k][n+l]**2n,0n),0n);
   const sq=S*S*den*den*(a*b<f?a*b:f),D=prev*prev;let hi=1n;
   while(hi*hi*D<sq)hi*=2n;let lo=-1n;
   while(hi-lo>1n){let p=(lo+hi)>>1n;if(p*p*D>=sq)hi=p;else lo=p};
   if(hi>ans[i][j])ans[i][j]=hi;
  }
 }
 return {bins,scale:Number(den),upper:ans.map(r=>r.map(Number))};
}
// All arithmetic below majorizes nonnegative quantities on a 210-bit grid.
const S=1n<<210n, ceil=(a,b)=>(a+b-1n)/b;
function dec(n){let [l,r='']=String(n).split('.');return ceil(BigInt((l||'0')+r)*S,10n**BigInt(r.length))}
function dy(x){
 if(!Number.isFinite(x)||x<0)throw Error('positive finite binary64 expected');
 if(x===0)return 0n;
 const a=new DataView(new ArrayBuffer(8));a.setFloat64(0,x);const z=a.getBigUint64(0);
 const e=Number((z>>52n)&2047n), m=e?((1n<<52n)|(z&((1n<<52n)-1n))):(z&((1n<<52n)-1n));
 const shift=210+(e?e-1023-52:-1074);
 return shift>=0?m<<BigInt(shift):ceil(m,1n<<BigInt(-shift));
}
const mul=(a,b)=>ceil(a*b,S),src=(x,t)=>mul(x,dec(t)),div=(a,b)=>ceil(a*S,b),low=t=>dec(t)-1n;
function rt(x){if(x===0n)return 0n;let n=x*S,u=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let v=(u+n/u)>>1n;if(v>=u)return u+1n;u=v}}
function lnPrice(x){return x===0n?0:Number((x>>94n)+1n)/2**116*(1+4*Number.EPSILON)}
const sq=x=>mul(x,x), prod=(...v)=>v.reduce(mul,S);

function priceCompressed(input, geometry, arrow, materialTransfer, data, blockInverseCost, bins,gramWindows){
 const upperOrder=Math.max(...bins.flat()),orders=data.orders.filter(j=>bins.flat().includes(j)),zones=bins;
 if(zones[0].join(',')!=='10,13'||orders.slice().sort((a,b)=>a-b).join(',')!==bins.flat().sort((a,b)=>a-b).join(','))throw Error('missing mode');
 const plus=dec('1.00201'),norm=values=>rt(values.reduce((s,v)=>s+sq(v),0n));
 const fields=new Map();
 for(const row of input.waves){
   const [side,order,hash,all,inside,test,body,scale]=row;
   if(!orders.includes(order))continue;
   if(!(scale>=0&&Number.isSafeInteger(scale))||typeof hash!=='string'||hash.length!==64)throw Error('unidentified wave');
   const names=['h','h_theta','h_thetatheta','P','P_theta'],cols=a=>Object.fromEntries(names.map((k,i)=>[k,a[i]]));
   const g={side,order,hash,sets:{all:cols(all),inside:cols(inside)},dualTest:test};
   const n=BigInt(scale),B=body.map((x,k)=>dy(x)+n*dec(k%2===1?'.0000001':'.000000001'));
   for(const k of names)g.sets.all[k]=lnPrice(dy(g.sets.all[k])+n*dec('.0000001'));
   g.dualTest=lnPrice(src(dy(test)+n*dec('.00000001'),'1.000001'));
   const z=materialTransfer({bounds:geometry,waves:[g,g]},arrow);
   function half(e){
    const [len,kInt,kRt,invRt]=e?['.780','.347','.199','3.67']:['.781','.347','.464','1.471'];
    const bare=(B[0]<B[e?4:2]?B[0]:B[e?4:2]),raw=B[e?3:1];
    function terms(t,s,i,r,ir){
      const hs=dy(t.HsR),hr=dy(t.HrR),rk=dy(t.HrKR),mom=dy(t.Rmomentum);
      return [src(hs+src(mom,'3.81'),s)+src(hr,ir)+src(rk,r),
              src(hs+src(mom,'7.8'),s)+src(hr,ir)+src(rk,r),
              src(hs+hr,s)+src(rk,i),src(mom,s)];
    }
    let a=terms(z.outside,len,kInt,kRt,invRt),p=e?terms(z.pulses,'.018','.00054','.00528','.176'):[0n,0n,0n,0n];
    return {E1:src(mul(plus,raw+4n*bare)+a[0]+p[0],e?'2.09669':'7.15553'),
            E4:src(mul(plus,raw+9n*bare)+a[1]+p[1],e?'1.93250':'6.05310'),
            source:mul(plus,bare)+a[2]+p[2], displacement:src(bare,'1.242')+a[3]+p[3]};
   }
   const halves=[half(0),half(1)],own=halves[side],arrived=halves[1-side];
   const [Ce,Je]=side?[dec('8.91449'),dec('8.24')]:[dec('7.04914'),dec('5.49')];
   const cap=src(mul(Ce,own.E4),'.3951')+src(mul(Ce,arrived.source),'1.20')+mul(Je,arrived.displacement);
   fields.set(side+':'+order,{g,B,H:halves,cap});
 }
 const capD=input.capNorms.map(r=>r.map(x=>dy(x)+dec('.000001'))),get=(s,k)=>{let a=fields.get(s+':'+k);if(!a)throw Error('missing body or physical endpoint');return a};
 const area=zones.map(()=>zones.map(()=>0n)), table=[];
 for(let i=0;i<zones.length;i++)for(let j=0;j<zones.length;j++){
  if(!i&&!j)continue;
  const I=zones[i],J=zones[j],south=I.map(k=>get(0,k)),north=J.map(k=>get(1,k));
  const DS=norm(I.map(k=>capD[0][k-8])),DN=norm(J.map(k=>capD[1][k-8]));
  const heightGram=(side,ix,which)=>{if(!gramWindows)return dec(side?(which?'.811632190':'.483151677'):(which?'.251198137':'.190847441'));
     const key=which?ix[0]+'-'+ix.at(-1):'10+13';const h=gramWindows[side].windows[key];if(!(h>0))throw Error('unknown material Gram window');return dy(h);};
  const heights=mul(DS,heightGram(0,J,j))+mul(DN,heightGram(1,I,i));
  const mixed=mul(DS,norm(north.map(a=>a.cap)))+mul(DN,norm(south.map(a=>a.cap)));
  const double=src(mul(DS,DN),'85.826'), entries=[];
  for(const a of south)for(const b of north){
    const p=materialTransfer({bounds:geometry,waves:[a.g,b.g]},arrow);
    const ls=mul(a.B[0],dy(b.g.dualTest)),rn=mul(b.B[0],dy(a.g.dualTest));
    const action=src(dy(p.outside.signed),'1.561')+src(dy(p.pulses.signed),'.018');
    const es=a.H[0].E1,en=b.H[1].E1;
    const quadratic=src(mul(es,en),'.3951')+src(mul(es,b.H[0].source)+mul(en,a.H[1].source),'4.74');
    entries.push((ls<rn?ls:rn)+action+quadratic);
  }
  const central=norm(entries),fee=central+heights+mixed+double+dec('.0000001');
  area[i][j]=fee;table.push({I:i,J:j,central:lnPrice(central),staticCaps:lnPrice(heights),mixed:lnPrice(mixed),double:lnPrice(double),full:lnPrice(fee)});
 }
 const indices=orders.map(j=>data.orders.indexOf(j));const d={...data,orders,matrix:indices.map(i=>indices.map(j=>data.matrix[i][j]))};
 const inv=blockInverseCost(d,zones),den=BigInt(inv.scale);
 const G=inv.upper.map(r=>r.map(k=>div(BigInt(k)*S,den*S)));
 const product=(g,e)=>g.map(r=>zones.map((_,j)=>r.reduce((a,x,k)=>a+mul(x,e[k][j]),0n)));
 const A=product(G,area), approx=A.map(r=>r.map(lnPrice));
 let w=zones.map(()=>1);
 for(let n=0;n<96;n++){const z=approx.map(row=>row.reduce((s,a,k)=>s+a*w[k],0)),m=Math.max(...z);w=z.map(x=>x/m);}
 const weight=w.map(x=>BigInt(Math.max(1,Math.ceil(x*1e9)))*S/1000000000n);
 const max=v=>v.reduce((x,y)=>x>y?x:y,0n);
 const radius=max(A.map((r,i)=>div(r.reduce((u,g,j)=>u+mul(g,weight[j]),0n),weight[i])));
 let inverseNorm=null;
 if(radius<S){
   const axial=zones.map((_,j)=>max(G.map((r,i)=>div(r[j],weight[i]))));
   let rest=G.map(r=>r.slice()),sum=G.map(r=>r.map(()=>0n)),f=S;
   for(let n=0;n<64;n++){sum=sum.map((r,i)=>r.map((x,j)=>x+rest[i][j]));rest=product(A,rest);f=mul(f,radius);}
   const tail=div(f,S-radius);
   const total=sum.map((r,i)=>r.map((x,j)=>x+prod(weight[i],axial[j],tail)));
   inverseNorm=lnPrice(norm(total.flat()));
 }
 return {through:upperOrder,groups:zones,fullFieldCount:fields.size,comparisonRadius:lnPrice(radius),regular:radius<S,inverseNorm,weight:weight.map(lnPrice),entryFee:area.map(r=>r.map(lnPrice)),inverseBlocks:inv.upper.map(r=>r.map(x=>x/inv.scale))};
}

export {priceCompressed,blockInverseCost,dy,dec,mul,src,lnPrice,S,ceil,div,rt,sq};
if(process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href){
 const read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
 const input=read('./2026-12-07-e68bc6c3-R558-matched-compression-input.json');
 const geometry=read('./2026-12-07-e68bc6c3-R547-corrected-central-wave-receipt.json').input.geometry;
 const bins=[[10,13],[8,11,12],[14,15],[16],[17],[18],[20,21],[22]];
 const result=priceCompressed(input,geometry,price('.0000005435'),moderateMaterialTransfer,data,blockInverseCost,bins,null);
 if(!result.regular || result.comparisonRadius>=.842784 || result.inverseNorm>=113.299)throw Error('interval comparison failed');
 const ext=read('./2026-12-07-e68bc6c3-R558-fourteen-mode-physical-compression.json');
 const rows=new Map(input.waves.map(w=>[w[0]+':'+w[1],w]));
 for(const w of ext.waves){if(!/^[0-9a-f]{64}$/.test(w[8]))throw Error('missing quartic digest');rows.set(w[0]+':'+w[1],w);}
 const larger=priceCompressed({...input,waves:Array.from(rows.values())},geometry,price('.0000005435'),moderateMaterialTransfer,data,blockInverseCost,ext.groups,ext.gram);
 if(!larger.regular || larger.comparisonRadius>=ext.upper[0] || larger.inverseNorm>=ext.upper[1])throw Error('quartic comparison failed');
 const next=ext.fifteen;
 for(const w of next.rows){
   if(!/^[0-9a-f]{64}$/.test(w[2])||(w[0]===1&&!/^[0-9a-f]{64}$/.test(w[8])))throw Error('new wave digest');
   rows.set(w[0]+':'+w[1],w);
 }
 const fifteen=priceCompressed({...input,waves:Array.from(rows.values())},geometry,price('.0000005435'),moderateMaterialTransfer,data,blockInverseCost,next.groups,ext.gram);
 if(!fifteen.regular||fifteen.comparisonRadius>=next.upper[0]||fifteen.inverseNorm>=next.upper[1])throw Error('fifteen-mode comparison failed');
 console.log(JSON.stringify({completeCubic:result,completeQuartic:larger,fifteen}));
}
