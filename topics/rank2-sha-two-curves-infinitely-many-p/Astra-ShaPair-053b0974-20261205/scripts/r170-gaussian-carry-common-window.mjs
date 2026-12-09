function verifyGaussianCarryWindow() {
  const P=80, primes=[89,97,101,109,113,137,149,157];
  const mod=(x,p)=>((x%p)+p)%p;
  const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
  const sub=([a,b],[c,d])=>[a-c,b-d];
  const conj=([a,b])=>[a,-b];
  const norm=([a,b])=>a*a+b*b;
  const pow=(a,n)=>{let r=[1n,0n];for(;n;n>>=1n,a=mul(a,a))if(n&1n)r=mul(r,a);return r;};
  const mpow=(a,n,p)=>{let r=1n;for(a=mod(a,p);n;n>>=1n,a=mod(a*a,p))if(n&1n)r=mod(r*a,p);return r;};
  const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a;};
  let J=1n;for(let k=1n;k<=BigInt(P);k++)J=J/gcd(J,k)*k;
  const output=[];let tests=0;
  for(const pn of primes){
    const p=BigInt(pn);let first;
    for(let a=1;a*a<pn&&!first;a++)for(let b=1;a*a+b*b<=pn;b++)if(a*a+b*b===pn){first=[BigInt(a),BigInt(b)];break;}
    for(const pi of [first,conj(first)]){
      const residue=([a,b])=>mod(a-b*pi[0]*mpow(pi[1],p-2n,p),p);
      const divpi=z=>{const t=mul(z,conj(pi));if(t.some(v=>v%p))throw Error("nonintegral carry");return t.map(v=>v/p);};
      const reps=[],map=new Map(),bound=Math.ceil(Math.sqrt(pn/2));
      for(let x=-bound;x<=bound;x++)for(let y=-bound;y<=bound;y++){
        const r=[BigInt(x),BigInt(y)],z=mul(r,conj(pi));
        if(z.every(v=>-p<2n*v&&2n*v<p)){
          const key=String(residue(r));if(map.has(key))throw Error("duplicate representative");map.set(key,r);if(key!=="0")reps.push(r);
        }
      }
      if(map.size!==pn||reps.length!==pn-1)throw Error("wrong fundamental-domain cardinality");
      if(reps.some(s=>norm(s)>BigInt(P)||J%norm(s)!==0n))throw Error("joint denominator failure");
      let count=0;
      const candidates=[];for(let x=-4;x<=4;x++)for(let y=-4;y<=4;y++)candidates.push([BigInt(x),BigInt(y)]);
      candidates.push(conj(pi),[3n,0n],[137n,219n]);
      for(const A of candidates){
        if(residue(A)===0n)continue;
        let Lnum=[0n,0n];
        for(const r of reps){
          const Ar=mul(A,r),s=map.get(String(residue(Ar))),c=divpi(sub(Ar,s)),f=mul(c,conj(s)),scale=J/norm(s);
          Lnum=[Lnum[0]+f[0]*scale,Lnum[1]+f[1]*scale];
        }
        const Lmod=mod(residue(Lnum)*mpow(J,p-2n,p),p);
        const exact=divpi(sub(pow(A,p-1n),[1n,0n]));
        if(residue(exact)!==Lmod)throw Error("product/carry congruence failure");
        const qp=mod(residue(exact)*mpow(residue(conj(pi)),p-2n,p),p);
        if(mod(Lmod*mpow(residue(conj(pi)),p-2n,p),p)!==qp)throw Error("conjugate normalization failure");
        count++;tests++;
      }
      output.push({p:pn,pi:pi.map(String),representatives:reps.length,tests:count,maxNorm:Number(reps.reduce((m,s)=>norm(s)>m?norm(s):m,0n))});
    }
  }
  return {P,commonDenominatorDigits:String(J).length,tests,cases:output};
}
console.log(JSON.stringify(verifyGaussianCarryWindow()));
