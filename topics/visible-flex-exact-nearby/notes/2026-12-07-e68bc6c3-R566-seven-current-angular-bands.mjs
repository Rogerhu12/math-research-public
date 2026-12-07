// Complete seven-band comparison at the R556 physical point, with directed Q160 upper costs.
import {readFileSync} from 'node:fs';
import {amplitudeCells} from './2026-12-07-e68bc6c3-R549-projected-finite-part.mjs';
const data=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url),'utf8'));
const cell=amplitudeCells(data,3)(5.451169999999,5.451768);
if(cell.k[0]<=-.15589||cell.k[1]>=-.15578||Math.max(...cell.kp.map(Math.abs))>=.141||
 Math.max(...cell.kpp.map(Math.abs))>=.0913||cell.eta.flat().some(x=>Math.abs(x)>=3))throw Error('middle overlap');
const S=1n<<160n,ceil=(a,b)=>(a+b-1n)/b;
const q=(v,upper=true)=>{const [a,b='']=String(v).split('.'),n=BigInt((a||'0')+b)*S,d=10n**BigInt(b.length);return upper?ceil(n,d):n/d};
const mul=(a,b)=>ceil(a*b,S),div=(a,b)=>ceil(a*S,b);
const choice=Number(process.argv.find(x=>x.startsWith('--lower='))?.split('=')[1]||0);
const ns=[21,20,19,18,17,16,15],id=ns.map((_,i)=>i),L=ns.map(p=>1n<<BigInt(p));
if(choice){if(![24576,26624,28672,32768].includes(choice))throw Error('unsupported finite threshold');L[6]=BigInt(choice)}
function expLower(x){let t=S,z=S;for(let j=1n;j<=240n;j++){t=t*x/(S*j);z+=t}return z}
const eps=div(q('2000000000000000000000'),expLower(q('.00360',false)*13800n));
const K=L.map(l=>701n*l/1000n-13800n);
function G(k){for(const [k0,v] of [[65536,'7.182'],[32768,'7.418'],[16384,'8.045'],[8192,'10.352'],[6144,'13.5'],[4096,'32.05'],[3072,'110.71'],[1,'730.259']])if(k>=k0)return ceil(q(v),k);throw Error('low optical cutoff')}
const Y=q(choice?'7127':'11368'),ys=mul(q('1.21582'),q(choice?1434:2878)),yn=mul(q('1.21582'),q(choice?4427:6384));
const joint=ceil(mul(ys,ys),2n)+mul(q('.329'),mul(ys,yn))+ceil(mul(q('.104'),mul(yn,yn)),2n);
const old=[
['.708847','.711593','.723091','.777036','1.101662','7.014700'],
['.711593','1.442965','1.489014','1.707157','3.026432','27.117824'],
['.723091','1.489014','3.165236','4.095599','9.736702','112.883879'],
['.777036','1.707157','4.095599','11.559384','37.865075','519.179306'],
['1.101662','3.026432','9.736702','37.865075','196.767072','2976.349916'],
['7.014700','27.117824','112.883879','519.179306','2976.349916','47847.241256']];
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b,ceilDiv=(a,n)=>ceil(a,BigInt(n));
// Nested projections of the two exterior factors. The retarded wave has no cutoff.
const leakCache=new Map();
function leak(m){if(!leakCache.has(m))leakCache.set(m,min(Y,div(q('2000000000000000000000'),expLower(q('.00360',false)*m))));return leakCache.get(m)}
const margins=[11500n,11700n,11900n,12100n,12300n,12500n,12700n,12900n,13100n,13300n,13500n,13700n,14000n,14500n];
function nested(i,j){
 const a=max(L[i],L[j])*701n/1000n,b=min(L[i],L[j])*701n/1000n;
 let lo=null;
 for(const m of margins)for(const p of margins){
   const x=leak(m),y=leak(p),xx=leak(m+700n),yy=leak(p+700n);
   const z=mul(G(a-m),joint)+mul(G(b-p),mul(x,Y))+mul(G(a-m-700n),mul(x,y))
       +mul(G(b-p-700n),mul(xx,y))+103n*mul(xx,yy);
   lo=lo===null?z:min(lo,z);
 }return lo;
}
const rem=id.map(i=>id.map(j=>{
  let z=mul(G(max(K[i],K[j])),joint)+mul(G(min(K[i],K[j])),mul(eps,Y))+103n*mul(eps,eps);
  if(choice)z=nested(i,j);
  z=ceilDiv(2n*mul(q('1.000003'),z),3);
  return i<6&&j<6?min(q(old[i][j]),z):z;
}));
const far=(i,j)=>i!==j&&max(L[i],L[j])>=262144n&&155n*max(L[i],L[j])-520n*L[Math.max(i,j)-1]>=45000000n;
const wave=id.map(i=>id.map(j=>far(i,j)?q('.0000000001'):q(8900)+mul(q('2.01'),rem[i][j])));
const sn=['.17205','.23415','.33937','.53366','.95152','2.01152','5.23'].map(v=>q(v));
const nn=['.379','.46334','.66843','1.08467','2.09008','15.43264','391.41'].map(v=>q(v));
const sh=['.005115','.005831','.006771','.008174','.010588','.015325','.025566'].map(v=>q(v));
const nh=['.011461','.012900','.014896','.019014','.023726','.074966','.373354'].map(v=>q(v));
const nv=['41.921','70.786','125.036','230','432','829','3316'].map(v=>q(v));
const r=q('.816497'),b=q('.577351');
const lowerPrices={
 24576:['7.034','348.335','.028995','.354048','.150879','6.882880','341.269435','7.065073'],
 26624:['6.286','305.097','.027381','.331422','.143761','6.141970','298.765040','6.331289'],
 28672:['5.672','269.889','.025971','.311782','.135212','5.536449','264.158443','5.730109'],
 32768:['4.732','216.419','.023649','.279318','.121512','4.610153','211.609347','4.809269']};
const parts=[,,,,
 ['.040637','.910854','.944676','1.144024'],
 ['.069067','1.916357','10.303956','2.137144'],choice?lowerPrices[choice].slice(4):null];
if(choice){
 [sn,nn,sh,nh].forEach((v,i)=>v[6]=q(lowerPrices[choice][i]));
 [sn[4],nn[4],sh[4],nh[4]]=['.95150','2.08870','.010552','.023713'].map(x=>q(x));
 [sn[5],nn[5],sh[5],nh[5]]=['1.985423','12.44110','.015125','.066945'].map(x=>q(x));
 nv[6]=ceil(q('3316')*32768n**2n,L[6]**2n);
}
function sqrtCeil(n){let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)/2n;if(y>=x)return x*x===n?x:x+1n;x=y}}
function e(v,i,j){const k=Math.max(i,j);if(!choice||i===j||!parts[k]||(v!==sn&&v!==nn))return v[k];
 const t=v===sn?0:2, ri=parts[i]?q(parts[i][t]):v[i],rj=parts[j]?q(parts[j][t]):v[j];
 return min(v[k],q(parts[k][t+1])+sqrtCeil(ri*rj));}
function mix(u,v,i,j){let sum=0n;for(const k of id){
 sum+=ceil(mul(r,mul(e(u,i,k),wave[k][j])+mul(wave[i][k],e(v,k,j)))+ceil(2n*mul(e(u,i,k),e(v,k,j)),3n),L[k]);
 for(const l of id)sum+=ceil(mul(b,mul(e(u,i,k),mul(wave[k][l],e(v,l,j)))),L[k]*L[l]);
}return sum}
const B=id.map(i=>id.map(j=>ceil((far(i,j)?q('.000000001'):rem[i][j]+q('839.001')+e(nv,i,j))
 +2n*mul(b,e(sn,i,j)+e(nn,i,j))+max(mix(nn,sn,i,j),mix(nn,sn,j,i))+q('.00001'),S)));
function hi(u,v,i){let sum=q('.19721')+2n*mul(b,sh[i]+nh[i]);
 for(const k of id){sum+=ceil(mul(r,mul(u[k],wave[k][i]))+ceil(2n*mul(u[k],e(v,k,i)),3n),L[k]);
 for(const l of id)sum+=ceil(mul(b,mul(u[k],mul(wave[k][l],e(v,l,i)))),L[k]*L[l]);}return sum}
const h=id.map(i=>max(hi(nh,sn,i),hi(sh,nn,i)));
let hh=q('.05236');for(const k of id){hh+=ceil(2n*mul(nh[k],sh[k]),3n*L[k]);
 for(const l of id)hh+=ceil(mul(b,mul(nh[k],mul(wave[k][l],sh[l]))),L[k]*L[l]);}
const T=[384n,1250n,1300n,2200n,3000n,6000n,6000n],w=[50n,70n,90n,120n,200n,450n,1000n];
if(choice){const ts={24576:[210,1630,1990,3930,4190,4650,10560],26624:[200,1610,1960,2330,2550,2880,5790],28672:[200,1610,1960,2080,2300,2610,4930],32768:[200,1600,1950,1780,1990,2280,3880]}[choice];for(const i of id)T[i]=BigInt(ts[i]);w[6]=950n}
const weighted=id.reduce((s,i)=>s+ceil(mul(h[i],h[i]),w[i]),0n);
if(hh>=q('.0526',false)||weighted>=q(choice?'.0069':'.00530',false))throw Error('sparse cross or exceptional square');
const pi=3141592653589793238n*S/1000000000000000000n,diag=id.map(i=>{
 const x=pi*T[i]/L[i],x2=mul(x,x),x3=mul(x,x2),x5=x*x/S*x/S*x/S*x/S,x7=mul(mul(x3,x2),x2);
 return 2n*L[i]*(x-ceil(x3,6n)+x5/120n-ceil(x7,5040n))-(w[i]+B[i][i])*S;});
const off=B.map(row=>row.map(z=>z*S));
for(const i of id){if(diag[i]<=0)throw Error('Schur pivot');for(const j of id.filter(j=>j>i)){
 diag[j]-=div(mul(off[j][i],off[j][i]),diag[i]);
 for(const k of id.filter(k=>k>j)){off[k][j]+=div(mul(off[k][i],off[j][i]),diag[i]);off[j][k]=off[k][j]}
}}
const rd=x=>Number(ceil(x*1000000n,S))/1e6;
console.log(JSON.stringify({K:K.map(Number),eps:rd(eps),B:B.map(rows=>rows.map(Number)),
 h:h.map(rd),hh:rd(hh),weighted:rd(weighted),pivots:diag.map(x=>Number(x/S)),lowestRepeated:rd(rem[6][6])}));
