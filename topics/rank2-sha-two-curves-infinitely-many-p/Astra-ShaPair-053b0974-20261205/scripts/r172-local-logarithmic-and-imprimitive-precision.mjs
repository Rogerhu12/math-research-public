// Exact local precision checks for R172. No Sha conclusion is used as input.
function verifyR172LocalPrecision() {
  const mod=(a,m)=>((a%m)+m)%m;
  function inv(a,m){let r0=m,r1=mod(a,m),s0=0n,s1=1n;while(r1){const q=r0/r1;[r0,r1]=[r1,r0-q*r1];[s0,s1]=[s1,s0-q*s1];}if(r0!==1n)throw Error("nonunit inverse");return mod(s0,m);}
  function pow(a,n,m){let r=1n;a=mod(a,m);for(;n;n>>=1n,a=mod(a*a,m))if(n&1n)r=mod(r*a,m);return r;}
  function logarithm(z,p,N){const M=p**BigInt(N);if(z%p)throw Error("not a principal unit");const u=z/p;let ans=0n;for(let k=1;k<=2*N;k++){let d=BigInt(k),v=0;while(d%p===0n){d/=p;v++;}if(k-v>=N)continue;const term=mod(pow(u,BigInt(k),M)*(p**BigInt(k-v))*inv(d,M),M);ans=mod(ans+(k%2?term:-term),M);}return ans;}
  const cases=[];let comparisons=0,liftComparisons=0;
  for(const pn of [7,13,29]){
    const p=BigInt(pn);
    for(let r=2;r<=6;r++){
      const N=3*r,M=p**BigInt(N),Q=p**BigInt(r-1),t=p**BigInt(r-2);
      const lambda=a=>mod(a*inv(pow(a,p**BigInt(N),M),M),M);
      const ell=logarithm(p,p,N),ell1=ell/p,la3=lambda(3n),half=inv(2n,M);
      const k=mod((1n+pow(la3,t,M))*half,M);
      const log3=logarithm(la3-1n,p,N);
      let tested=0;
      const units=[-17n,-5n,-2n,1n,2n,4n,5n,17n].filter(a=>mod(a,p)!==0n);
      for(const a of units)for(const b of units){
        const A=lambda(a),B=lambda(b),difference=mod(pow(A,t,M)-k*pow(B,t,M),M);
        if(difference%Q)throw Error("wrong divided-power integrality");
        const direct=mod((difference/Q)**2n*inv(ell1,Q)**2n,Q);
        const logNumerator=mod(logarithm(A-1n,p,N)-logarithm(B-1n,p,N)-half*log3,M);
        if(logNumerator%p)throw Error("wrong angular normalization");
        const digit=mod((logNumerator/p)*inv(ell1,Q),Q);
        if(direct!==mod(digit*digit,Q))throw Error("second-moment precision failure");
        tested++;comparisons++;
      }
      cases.push({p:pn,r,precision:r-1,tests:tested});
    }
    const rmax=pn===29?3:4;
    for(let r=2;r<=rmax;r++){
      const Q=p**BigInt(r-1);
      for(let j=1;j<r;j++){
        const count=p**BigInt(j),step=p**BigInt(r-j-1),halfCount=(count-1n)/2n;
        for(const d of [0n,1n,(step-1n)/2n]){
          let sum=0n;for(let e=-halfCount;e<=halfCount;e++)sum+=(d+step*e)**2n;
          if(mod(sum-count*d*d,Q)!==0n)throw Error("imprimitive lift precision");
          liftComparisons++;
        }
      }
      let mass=0n;for(let d=-(Q-1n)/2n;d<=(Q-1n)/2n;d++)mass+=(p-1n)*d*d;
      if(mod(mass,Q)!==0n)throw Error("full central fibre");
      liftComparisons++;
    }
  }
  return {comparisons,liftComparisons,cases};
}
console.log(JSON.stringify(verifyR172LocalPrecision()));
