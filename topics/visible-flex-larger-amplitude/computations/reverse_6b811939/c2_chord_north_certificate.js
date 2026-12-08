'use strict';
const {witness}=require('./c2_chord_north_rows');
const N=1n<<120n,lo=(a,b)=>{if(b<=0n)throw Error('positive denominator needed');const z=a/b;return a<0n&&a%b?z-1n:z;},hi=(a,b)=>-lo(-a,b);
function frac(a,b){return [lo(a*N,b),hi(a*N,b)];}
const n=x=>[BigInt(x)*N,BigInt(x)*N],min=a=>a.reduce((u,v)=>u<v?u:v),max=a=>a.reduce((u,v)=>u>v?u:v);
function add(a,b){return [a[0]+b[0],a[1]+b[1]];}function sub(a,b){return [a[0]-b[1],a[1]-b[0]];}
function mul(a,b){const z=a.flatMap(v=>b.map(w=>v*w));return [lo(min(z),N),hi(max(z),N)];}
function div(a,b){if(b[0]*b[1]<=0n)throw Error('division crosses zero');if(b[1]<0n)return div(sub(n(0),a),sub(n(0),b));const v=a.flatMap(x=>b.map(y=>[lo(x*N,y),hi(x*N,y)]));return [min(v.map(z=>z[0])),max(v.map(z=>z[1]))];}
function isqrt(x){if(x<0n)throw Error('negative radicand');if(x<2n)return x;let v=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){const w=(v+x/v)/2n;if(w>=v)return v;v=w;}}
function sqrt(a){const L=a[0]*N,H=a[1]*N,r=isqrt(H);return [isqrt(L),r+(r*r===H?0n:1n)];}
function dec(s){let [a,b='']=s.split('.'),y=BigInt(a+b),d=10n**BigInt(b.length);return [lo(y*N,d)-1400000000000000000000n,hi(y*N,d)+1400000000000000000000n];}
function det(m){if(m.length===1)return m[0][0];return m[0].reduce((s,v,j)=>{const c=mul(v,det(m.slice(1).map(r=>r.filter((_,i)=>i!==j))));return j%2?sub(s,c):add(s,c);},n(0));}
function run(){const A={n,add,sub,mul,div,sqrt},words=[
 ['.11796778448374959','.1411991228864682',[[25,8],[16,0],[25,0],[2,0],[22,0]]],
 ['.4880175040558143','.15645582866843583',[[25,8],[18,0],[25,0],[2,0],[15,8]]]];
 return words.map(([c,b,points])=>{const m=points.map(([i,j])=>witness(A,dec(c),dec(b),frac(BigInt(i),20n),frac(BigInt(j),20n))),z=det(m);if(z[0]*z[1]<=0n)throw Error('determinant not separated');return {c,b,points,bits:120,num:z.map(String),approx:z.map(x=>Number(x)/Number(N))};});}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run()));
