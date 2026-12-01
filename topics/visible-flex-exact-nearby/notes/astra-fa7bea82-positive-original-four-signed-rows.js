'use strict';
// Every real or complex radius in this program is an integer in units 2^-176.
const Q=1n<<176n, abs=x=>x<0n?-x:x, max=(...a)=>a.reduce((x,y)=>x>y?x:y);
function ceil(a,b){if(b<=0n)throw Error('denominator');return a>=0n?(a+b-1n)/b:a/b}
function check(x,what){if(!x)throw Error(what)}
function sqrtI(n){if(n===0n)return 0n;let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let b=(a+n/a)/2n;if(b>=a)return a;a=b}}
function nthUp(x,n){if(x===0n)return 0n;let a=0n,b=1n<<BigInt(Math.ceil(x.toString(2).length/Number(n)));while(b-a>1n){let m=(a+b)>>1n;if(m**n>=x)b=m;else a=m}return b}
function frac(k,d){return {m:k*Q/d,e:1n}}
function rational(s){if(typeof s==='bigint')return {m:s*Q,e:0n};s=String(s);if(s.includes('/')){const [a,b]=s.split('/').map(BigInt);return frac(a,b)}let [a,b='']=s.split('.');return frac(BigInt(a+b),10n**BigInt(b.length))}
const real=(m,e=0n)=>({m,e}),add=(a,b)=>real(a.m+b.m,a.e+b.e),sub=(a,b)=>real(a.m-b.m,a.e+b.e),times=(a,n)=>real(a.m*BigInt(n),a.e*abs(BigInt(n))), up=x=>x.m+x.e;
function mul(a,b){return real(a.m*b.m/Q,1n+ceil(abs(a.m)*b.e+abs(b.m)*a.e+a.e*b.e,Q))}
function divInt(a,n){n=BigInt(n);return real(a.m/n,ceil(a.e,n)+1n)}
function sqrtUp(a){check(a>=0n,'sqrt');return sqrtI(a*Q)+1n}
function powUp(a,n){return nthUp(a*Q**(n-1n),n)}
function uproduct(a,b){return ceil(a*b,Q)}
function usum(a){return a.reduce((z,x)=>z+x,0n)}
function atanUnit(k){let d=BigInt(k),s=0n,terms=0n;for(let n=0n;;n++){const t=Q/((2n*n+1n)*d);if(!t)break;s+=(n%2n?-t:t);terms++;d*=BigInt(k*k)}return real(s,terms+1n)}
const pi=sub(times(atanUnit(5),16),times(atanUnit(239),4)), half=divInt(pi,2);
function cis(t){
 const j=t.m>=0n?(t.m+half.m/2n)/half.m:-((-t.m+half.m/2n)/half.m);
 const h=t.m-j*half.m;check(abs(h)*5n<=4n*Q,'quarter angle reduction');
 let c=Q,s=h,ct=Q,st=h;const h2=-h*h,q2=Q*Q;
 for(let n=1n;n<=32n;n++){ct=ct*h2/(q2*2n*n*(2n*n-1n));st=st*h2/(q2*2n*n*(2n*n+1n));c+=ct;s+=st}
 let m=Number((j%4n+4n)%4n);const v=[[c,s],[-s,c],[-c,-s],[s,-c]][m];return {x:v[0],y:v[1],e:200n+t.e+abs(j)*half.e}
}
function multiplyUnit(a,b){return {x:(a.x*b.x-a.y*b.y)/Q,y:(a.x*b.y+a.y*b.x)/Q,e:a.e+b.e+ceil(a.e*b.e,Q)+2n}}
function powers(a,n){const o=[{x:Q,y:0n,e:0n}];for(let k=1;k<=n;k++)o.push(multiplyUnit(o[k-1],a));return o}
const conj=z=>({x:z.x,y:-z.y,e:z.e});
function cmul(a,b){return {x:(a.x*b.x-a.y*b.y)/Q,y:(a.x*b.y+a.y*b.x)/Q,e:ceil((abs(a.x)+abs(a.y))*b.e+(abs(b.x)+abs(b.y))*a.e+a.e*b.e,Q)+2n}}
function cadd(a,b){return {x:a.x+b.x,y:a.y+b.y,e:a.e+b.e}}
function cscale(z,x){return {x:z.x*x/Q,y:z.y*x/Q,e:ceil(z.e*abs(x),Q)+2n}}
const zero=()=>({x:0n,y:0n,e:0n}),cab=z=>sqrtI(z.x*z.x+z.y*z.y)+1n+z.e;
function nominal(transport,post){
 const t=transport.exact_terminal_phase_state[1].map(a=>a.map(rational)),s=post.exact_postcomposition_sine_coefficients.map(rational),c=post.exact_postcomposition_cosine_coefficients.map(rational);
 check(t.length===129&&s.length===48&&c.length===48&&t[64][1].m===0n,'two native full inputs');
 const K=Array.from({length:4},()=>Array.from({length:257},zero));
 for(let d=0;d<512;d++){
  const x=divInt(times(pi,2*d),512),X=powers(cis(x),100);let y=add(x,times(t[64][0],4));
  for(let i=1;i<=64;i++)y=add(y,times(sub(mul(t[64+i][0],real(X[i].x,X[i].e)),mul(t[64+i][1],real(X[i].y,X[i].e))),8));
  const Y=powers(cis(y),48);let z=y;
  for(let i=1;i<=48;i++)z=add(z,times(add(mul(s[i-1],real(Y[i].y,Y[i].e)),mul(c[i-1],real(Y[i].x,Y[i].e))),4));
  const Z=powers(cis(z),256);
  for(let j=97;j<=100;j++){const left=conj(X[j]);for(let k=1;k<=256;k++)K[j-97][k]=cadd(K[j-97][k],multiplyUnit(left,Z[k]))}
 }
 const alias=up(rational('0.000000000000000000000001')); // both rays, including k=256
 for(let j=0;j<4;j++)for(let k=1;k<=256;k++){const z=K[j][k];K[j][k]={x:z.x/512n,y:z.y/512n,e:ceil(z.e,512n)+2n+alias}}
 return K;
}
const rho=divInt(add(rational('5831714953207175'),real(sqrtI(5n*Q*Q),1n)),21212218271020390n);
const b0=rational('18.478324305027005'),b1=rational('18.478338742519616');
const beta=real((b0.m+b1.m)/2n,(b1.m-b0.m)/2n+4n);
function divisor(k){
 const h=mul(pi,sub(times(rho,k),frac(1n,4n))),z=cis(h),u=divInt(beta,2*k);
 const t=add(real(z.y,z.e),mul(u,real(z.x,z.e)));const low=abs(t.m)-t.e;check(low>0n,'true model divisor');
 return ceil(Q*sqrtUp(Q+uproduct(up(u),up(u))),BigInt(4*k)*low);
}
function alphaTail(n0){
 let a=0n;
 for(let n=n0;n<=2048;n++){const z=cis(mul(pi,times(rho,n)));const low=abs(z.y)-z.e;check(low>0n,'original WMA denominator');a+=ceil(2n*Q**3n,BigInt(4*n)**6n*low*low)}
 return uproduct(up(rational('12044')),sqrtUp(a))+ceil(up(rational('0.023'))*sqrtUp(ceil(2n*Q,2048n)),4n*Q);
}
function matrixProduct(a,b){return a.map(row=>b[0].map((_,j)=>row.reduce((v,z,i)=>cadd(v,cmul(z,b[i][j])),zero())))}
function adjoint(a){return a[0].map((_,k)=>a.map(row=>conj(row[k])))}
function signedNorm(K,ks,gs){
 const a=K.map((row,j)=>{const n=BigInt(4*(97+j)),wt=ceil(Q*Q,powUp(n*Q,3n)-1n);const m=uproduct(up(rational('10.611')),wt)*100n;return ks.map(k=>cscale(cscale(row[k],gs[k]),m))});
 let H=matrixProduct(a,adjoint(a)),ans;
 for(let power=1;power<=16;power*=2){
  const rr=max(...H.map(row=>usum(row.map(cab))));let bound=ceil(powUp(rr,BigInt(2*power)),100n);
  if(ans===undefined||bound<ans)ans=bound;
  if(power<16)H=matrixProduct(H,H);
 }return ans;
}
function upperText(x){const n=ceil(x*1000000000000n,Q);return (n/1000000000000n).toString()+'.'+(n%1000000000000n).toString().padStart(12,'0')}
function prices(K){
 const d=s=>up(rational(s)), from=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i), gs=Array.from({length:257},(_,k)=>k>=97?divisor(k):0n);
 const m=rational('0.9749'),M=rational('1.0251'),ep=d('0.0000002211'),mlo=m.m-m.e;
 const dm=(x,y)=>ceil(x*Q,y),m2=mlo*mlo/Q;
 const adj=uproduct(sqrtUp(up(M)),dm(256n*ep+dm(uproduct(d('0.133'),ep),mlo)+400n*ep,m2));
 const a=d('0.839'),b=d('0.000053'),co=Q+ceil(a,4n);
 const e0=adj+uproduct(b,co)+ceil(uproduct(sqrtUp(up(M)),a),388n);
 const tail=d('0.00000000000000000000001');
 let isle=tail;
 const outside=K.flatMap(row=>row.filter((_,i)=>i>=1&&(i<80||i>120)).map(cab));
 isle+=sqrtUp(usum(outside.map(x=>uproduct(x,x))));
 const farAlpha=alphaTail(50),e3=uproduct(adj+b,co)+ceil(uproduct(isle,a),4n)+ceil(uproduct(d('1.013'),farAlpha),320n);
 const wt=uproduct(d('10.611'),dm(Q,powUp(388n*Q,3n)-1n));
 const bands=[{id:'axis99',ks:[99],e:e0},{id:'other97to105',ks:from(97,105).filter(k=>k!==99),e:e0},{id:'106to169',ks:from(106,169),e:e0},{id:'170to2^20-1',ks:from(170,256),e:e3,g:d('0.573'),remote:true}];
 const result={nominal_cutoff:256,root_chart_alias_each:upperText(d('0.000000000000000000000001')),adjoint_lift_error:upperText(adj),near_full_error:upperText(e0),far_full_error:upperText(e3),upper_alpha_tail_50:upperText(farAlpha),nominal_outside_80_120:upperText(isle),bands:{}};
 const q=[];
 for(const r of bands){
  let u=signedNorm(K,r.ks,gs);const g=r.g||max(...r.ks.map(k=>gs[k]));
  if(r.remote)u+=uproduct(uproduct(wt,g),tail);
  let v=u+uproduct(wt,uproduct(r.e,g));q.push(v);
  result.bands[r.id]={nominal:upperText(u),g:upperText(g),true_q:upperText(v)};
 }
 q.push(d('0.00000000001278'));
 const rss=v=>sqrtUp(usum(v.map(x=>uproduct(x,x))));
 const both={all:rss(q),axis99:q[0],without99:rss(q.slice(1)),from106:rss(q.slice(2)),from170:rss(q.slice(3))};result.physical={};
 for(const [name,v] of Object.entries(both)){
  let row={q:upperText(v)};for(const [field,old] of Object.entries({joint:'99.671',weak:'6.289',WPL:'49.238',each_mean:'51.063',unscaled_Iu:'66.968'}))row[field]=upperText(dm(uproduct(d(old),v),rational('1.019').m-1n));result.physical[name]=row;
 }
 return result;
}

// Node entry points use complete original compressed inputs and a separate numerical receipt.
if(typeof require==='function' && require.main===module){
 const fs=require('node:fs'),crypto=require('node:crypto'),zlib=require('node:zlib');
 const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
 function raw(p,h,n){const b=fs.readFileSync(p);check(b.length===n&&sha(b)===h,'complete input '+p);return b}
 const [stage,...v]=process.argv.slice(2);
 if(stage==='matrix'){
  check(v.length===3,'matrix TERMINAL-169.gz POST48.gz OUTPUT.json');
  const t=raw(v[0],'d2e9f2479dc677694c8e84945ac1787f6a5366446d4fd30eac5b3c3008ecc1ae',143466);
  const p=raw(v[1],'a44d6a6b2d0bad07d60e323142fd266b8dd91a645afa9d306fe22c8794a84f60',20486);
  const K=nominal(JSON.parse(zlib.gunzipSync(t)),JSON.parse(zlib.gunzipSync(p)));
  const body=JSON.stringify(K.map(row=>row.map(z=>[z.x,z.y,z.e].map(String))))+'\n';
  check(body.length===94275&&sha(body)==='bae55d2972a9ff1e49a0da5ae9a28ef7fb114fad0e4a046cb4d1d67f7a0acecf','signed matrix');
  fs.writeFileSync(v[2],body,{flag:'wx'});console.log('matrix',body.length,sha(body));
 }else if(stage==='prices'){
  check(v.length===2,'prices MATRIX.json OUTPUT.json');
  const f=raw(v[0],'bae55d2972a9ff1e49a0da5ae9a28ef7fb114fad0e4a046cb4d1d67f7a0acecf',94275);
  const kk=JSON.parse(f).map(row=>row.map(([x,y,e])=>({x:BigInt(x),y:BigInt(y),e:BigInt(e)})));
  const body=JSON.stringify(prices(kk))+'\n';check(body.length===1458&&sha(body)==='4906081fe55b23bfae877cd41cd6e822b2999f9283d31fb397253d5f4f49e164','whole price receipt');
  fs.writeFileSync(v[1],body,{flag:'wx'});console.log('prices',body.length,sha(body));
 }else throw Error('use matrix or prices');
}
