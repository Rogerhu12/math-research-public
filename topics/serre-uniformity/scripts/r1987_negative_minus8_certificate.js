"use strict";
// R1987: deterministic integer certificate. No prime search or sampled input.
// Run: node topics/serre-uniformity/scripts/r1987_negative_minus8_certificate.js
function r1987Certificate() {
  const trim=a=>{a=a.slice();while(a.length>1&&a[a.length-1]===0n)a.pop();return a;};
  const add=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+(b[i]||0n)));
  const neg=a=>a.map(x=>-x);
  const mul=(a,b)=>{const c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return trim(c);};
  const pow=(a,n)=>{let b=[1n];for(;n;n>>=1,a=mul(a,a))if(n&1)b=mul(b,a);return b;};
  const rem=(a,f)=>{a=trim(a);for(let i=a.length-1;i>=f.length-1;i--){const c=a[i];for(let j=0;j<f.length;j++)a[i-f.length+1+j]-=c*f[j];}return trim(a);};
  const powmod=(a,n,f)=>{let b=[1n];a=rem(a,f);for(;n;n>>=1,a=rem(mul(a,a),f))if(n&1)b=rem(mul(b,a),f);return b;};
  const equal=(a,b)=>JSON.stringify(trim(a).map(String))===JSON.stringify(trim(b).map(String));
  const need=(b,m)=>{if(!b)throw Error(m);};
  const abs=x=>x<0n?-x:x;
  const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;};
  function det(a) {
    a=a.map(x=>x.slice());let prev=1n,sgn=1n;
    for(let k=0;k<a.length-1;k++){
      if(a[k][k]===0n){let i=k+1;while(i<a.length&&a[i][k]===0n)i++;if(i===a.length)return 0n;[a[k],a[i]]=[a[i],a[k]];sgn=-sgn;}
      const p=a[k][k];
      for(let i=k+1;i<a.length;i++)for(let j=k+1;j<a.length;j++){
        const z=a[i][j]*p-a[i][k]*a[k][j];need(z%prev===0n,"Bareiss exact division");a[i][j]=z/prev;
      }
      for(let i=k+1;i<a.length;i++)a[i][k]=0n;
      prev=p;
    }return sgn*a[a.length-1][a.length-1];
  }
  function norm(a,f) {
    const d=f.length-1,cols=Array.from({length:d},(_,i)=>rem([...Array(i).fill(0n),...a],f));
    return det(Array.from({length:d},(_,i)=>cols.map(c=>c[i]||0n)));
  }
  function factsmall(n) {
    n=abs(n);const out=[];
    for(let q=2n;q<=167n;q++){let prime=true;for(let a=2n;a*a<=q;a++)if(q%a===0n){prime=false;break;}if(!prime)continue;
      let e=0;while(n%q===0n&&n!==0n){n/=q;e++;}if(e)out.push([Number(q),e]);
    }need(n===1n,"unaccounted integer prime divisor");return out;
  }
  const h3=[-76751n,-7750n,1n];
  const h5=[-7435460111039n,-7121271952134n,-20008009911345n,938557731180n,-46061816945n,-56090374n,1n];
  // Terms are [power of U, power of T, coefficient] in R1979 (3.1),(3.2).
  const phi3=[[4,0,1n],[3,3,-1n],[3,1,-1476n],[2,2,-67770n],[2,0,-153538560n],[1,3,-1476n],[1,1,-1002115072n],[0,4,1n],[0,2,-153538560n],[0,0,-2056275099648n]];
  const phi5=[[6,0,1n],[5,5,-1n],[5,3,-2460n],[5,1,-1323270n],[4,4,-1837000n],[4,2,-27519824625n],[4,0,-44031499223040n],[3,5,-2460n],[3,3,-854283950100n],[3,1,11244799796428800n],[2,4,-27519824625n],[2,2,-78726459506688000n],[2,0,-292219845317602836480n],[1,5,-1323270n],[1,3,11244799796428800n],[1,1,-350663814381123403776n],[0,6,1n],[0,4,-44031499223040n],[0,2,-292219845317602836480n]];
  function scaledPhi(ts) {
    const out=Array(Math.max(...ts.map(x=>x[0]))+1).fill(0n);
    for(const [i,j,c] of ts){need((i+j)%2===0,"parity of Phi");out[i]+=c*6272n**BigInt((i+j)/2);}
    return out;
  }
  need(equal(scaledPhi(phi3),mul([1n,2n,1n],h3).map(x=>x*6272n**2n)),"actual Phi3 descent");
  need(equal(scaledPhi(phi5),h5.map(x=>x*6272n**3n)),"actual Phi5 descent");
  const cyclo={3:[1n,1n,1n],4:[1n,0n,1n],6:[1n,-1n,1n],12:[1n,0n,-1n,0n,1n]};
  function numerator(h,sgn) {
    const d=h.length-1;let out=[0n];
    for(let i=0;i<=d;i++){const z=mul(pow([1n,1n],i),pow([1n,-1n],d-i));out=add(out,z.map(c=>c*h[i]*(sgn<0&&i%2?-1n:1n)));}
    return out;
  }
  const mod=(a,p)=>{const x=a%p;return x<0?x+p:x;};
  const mpow=(a,n,p)=>{let b=1;a=mod(a,p);for(;n;n=Math.floor(n/2),a=mod(a*a,p))if(n%2)b=mod(b*a,p);return b;};
  const leg=(a,p)=>{a=mod(a,p);return a===0?0:(mpow(a,(p-1)/2,p)===1?1:-1);};
  const norms=[],eligible=[];
  for(const n of [3,4,6,12]){
    const f=cyclo[n],ns=[h3,h5].map(h=>norm(rem(add(powmod(numerator(h,1),12,f),neg(powmod(numerator(h,-1),12,f))),f),f));
    need(ns.every(x=>x!==0n),"nonzero cyclotomic norm");
    const fs=factsmall(gcd(ns[0],ns[1]));norms.push({n,factors:fs});
    for(const [p]of fs)if(p>37&&(p+1)%n===0&&leg(-2,p)===1)eligible.push({p,n});
  }
  need(JSON.stringify(eligible)===JSON.stringify([{p:131,n:3},{p:131,n:6},{p:59,n:12}]),"all forced eligible primes");
  function field(p,t) {
    const mul2=(a,b)=>[mod(a[0]*b[0]+t*a[1]*b[1],p),mod(a[0]*b[1]+a[1]*b[0],p)];
    const power=(a,n)=>{let b=[1,0];for(;n;n=Math.floor(n/2),a=mul2(a,a))if(n%2)b=mul2(b,a);return b;};
    const evaluate=(h)=>{let v=[0,0];for(let i=h.length-1;i>=0;i--){v=mul2(v,[0,1]);v[0]=mod(v[0]+Number((h[i]%BigInt(p)+BigInt(p))%BigInt(p)),p);}return v;};
    const inv=a=>{const k=mpow(mod(a[0]*a[0]-t*a[1]*a[1],p),p-2,p);return [mod(a[0]*k,p),mod(-a[1]*k,p)];};
    const ratio=mul2([-1,1],inv([1,1]));
    return {p,t,powH3:power(evaluate(h3),12),powH5:power(evaluate(h5),12),ratioOrder:[1,2,3,4,6,12].find(n=>{const z=power(ratio,n);return z[0]===1&&z[1]===0;})};
  }
  const sameRoot=[];
  // t is forced by the order-n equations. For n=12, t^2+14t+1=0.
  for(const t of [8,37]){need(mod(t*t+14*t+1,59)===0&&leg(t,59)===-1,"primitive order12 nonsquare t");const a=field(59,t);need(a.ratioOrder===12,"order12");need(a.powH3[1]!==0||a.powH5[1]!==0,"no common original t");sameRoot.push(a);}
  const traces=[];
  for(const [n,t,j,expected]of [[3,87,74,-20],[6,128,73,-8]]){
    need(leg(t,131)===-1,"original S nonrational");
    need(mod(n===3?3*t+1:t+3,131)===0,"forced t");
    need(field(131,t).ratioOrder===n,"exact order at131");
    need(mod(1728+6272*t,131)===j,"original j");
    const a=mod(-3*j*(j-1728),131),b=mod(-2*j*(j-1728)*(j-1728),131);
    let tr=0;for(let x=0;x<131;x++)tr-=leg(mod(x*x*x+a*x+b,131),131);
    need(tr===expected&&tr!==0,"ordinary forced j");traces.push({p:131,n,t,j,trace:tr});
  }
  return {scale:6272,H3:h3.map(String),H5:h5.map(String),norms,eligible,sameRoot,traces};
}
const certificateResult=r1987Certificate();
if(typeof console!=="undefined")console.log(JSON.stringify(certificateResult,null,2));
