/**
 * R560 finite angular sieve on the genuine R556 b interval.
 * At a weighted chord <= T some odd t has |j(j alpha-t/2)+b|<=T/4,
 * since 2|sin(pi d)|>=4|d| out to the nearest integer. Use .62<=b<=.78.
 * On L<=j<=R=2L-1 enclose positive a=-alpha by [alo,ahi]/B.
 * For any coprime p/q and e=max|q a-p|, an admissible residue k=jp mod q
 * satisfies |2k-q| <= 2q(T/4+.78)/L + 2 R e. This enumerates every
 * admissible residue, then fixes each lifted j by the exact b interval.
 * The nearby two odd half-periods suffice because j>=16 and .78/j<1/2.
 * A convergent of the rational interval midpoint only accelerates the sieve.
 * The rigorous inequalities use both endpoints of the algebraic a interval.
 */
import {createHash} from 'node:crypto';
function isqrt(n){
 let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}
}
function inverse(a,b){
 let p=1n,r=0n;
 while(b){const c=a/b;[a,b]=[b,a-c*b];[p,r]=[r,p-c*r];}
 if(a!==1n)throw Error('coprime denominator required');
 return p;
}
const norm=(a,q)=>((a%q)+q)%q,ceil=(a,b)=>(a+b-1n)/b,abs=n=>n<0n?-n:n;
export function finiteCandidates(limit,threshold){
 const B=1n<<BigInt(Math.max(180,64+2*BigInt(limit).toString(2).length)),root=isqrt(3n*B*B);
 const alo=(1114n*B-3n*(root+1n))/1693n-1n,ahi=(1114n*B-3n*root)/1693n+1n;
 const maxN=BigInt(limit),T=BigInt(threshold),mass=T*B/4n+ceil(78n*B,100n);
 const cfs=[[0n,1n]];let p0=1n,q0=0n,p=0n,q=1n,a=B,b=(alo+ahi)/2n;
 while(q<maxN){const f=a/b;[a,b]=[b,a%b];[p0,p]=[p,f*p+p0];[q0,q]=[q,f*q+q0];cfs.push([p,q]);}
 const retained=[],perDyad=[];
 for(let l=16n;l<maxN;l*=2n){
  const r=2n*l<maxN?2n*l-1n:maxN-1n;
  const [p,q]=cfs.filter(c=>c[1]<=l).at(-1),ip=inverse(p,q);
  const e0=abs(alo*q-p*B),e1=abs(ahi*q-p*B);
  const err=ceil(2n*q*mass,B*l)+ceil(2n*r*(e0>e1?e0:e1),B);
  const kl=q>err?(q-err)/2n:0n,kh=(q+err+1n)/2n<q?(q+err+1n)/2n:q-1n,prev=retained.length;
  for(let k=kl;k<=kh;k++)for(let j=l+norm(k*ip-l,q);j<=r;j+=q){
   const lo=j*alo,hi=j*ahi,near=(2n*lo/B+1n)/2n,upper=(2n*near+1n)*B;
   for(const odd of [upper-2n*B,upper]){
    const yl=50n*j*(odd-2n*hi)+62n*B,yr=50n*j*(odd-2n*lo)+78n*B;
    if(yl<=25n*T*B && yr>=-25n*T*B){retained.push(j);break;}
   }
  }
  perDyad.push(retained.length-prev);
 }
 retained.sort((a,b)=>a<b?-1:a>b?1:0);
 return {retained:retained.map(j=>j<=BigInt(Number.MAX_SAFE_INTEGER)?Number(j):j.toString()),perDyad};
}
const wanted=[275,1020,7238,49527];
for(const [i,T] of [32,128,1024,8192].entries()){
 const {retained,perDyad}=finiteCandidates(2**28,T);
 if(retained.length!==wanted[i])throw Error('angular sieve mismatch');
 console.log(JSON.stringify({T,total:retained.length,perDyad,sha256:createHash('sha256').update(JSON.stringify(retained)).digest('hex')}));
}

if(process.argv.includes('--mixed-border')){
 const all=finiteCandidates(1n<<60n,1024);
 const head=all.retained.filter(j=>BigInt(j)>=(1n<<24n));
 const sha256=createHash('sha256').update(head.join(',')).digest('hex');
 if(head.length!==12770||sha256!=='09f16634567decd3d59b8ad10cc9c323f2975c2712c7dbfc9aaafa3a4988df50')throw Error('mixed border');
 console.log(JSON.stringify({count:head.length,perDyad:all.perDyad.slice(20),sha256}));
}

if(process.argv.includes('--nested-border')){
 const first=finiteCandidates(1n<<24n,1536).retained.filter(j=>BigInt(j)>=(1n<<22n));
 const second=finiteCandidates(1n<<60n,1024).retained.filter(j=>BigInt(j)>=(1n<<24n));
 const count=first.length+second.length;
 const sha256=createHash('sha256').update([...first,...second].join(',')).digest('hex');
 if(count!==13836||sha256!=='8a3df437c9b08ceca1cc01396329f7d31f384998edd1388ff8c539ae2f0537b2')throw Error('nested border');
 console.log(JSON.stringify({count,sha256}));
}
