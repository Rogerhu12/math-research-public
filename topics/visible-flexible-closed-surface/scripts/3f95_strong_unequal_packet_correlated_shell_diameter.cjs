"use strict";
// Directed joint meridian and horizontal diameter. The active top need only
// project into its original padded footprint and have |height| <= .01.
function quarterProof(n=4096){
 if(!Number.isSafeInteger(n)||n<128||n>100000)throw Error("resolution");
 const D=10n**24n,Q=(x,y=1n)=>BigInt(x)*D/BigInt(y),U=(a,b)=>(a+b-1n)/b;
 const fact=k=>{let v=1n;for(let i=2n;i<=k;i++)v*=i;return v;},f=fact(12n),den=f*D**11n,N=BigInt(n),pi=Q(3141592,1000000);
 const atanLower=Q(1,5)-U(D,3n*5n**3n)+Q(1n,5n*5n**5n)-U(D,7n*5n**7n)+Q(1n,9n*5n**9n)-U(D,11n*5n**11n);
 if(16n*atanLower-4n*U(D,239n)<=pi)throw Error("pi lower");
 function trap(i){
 if(40n*i<=N)return (800n*D*i*i)/(39n*N*N);
 if(40n*(N-i)<=N)return D-U(800n*D*(N-i)**2n,39n*N*N);
 return (40n*i*D-N*D/2n)/(39n*N);}
 function cosHi(x){let s=0n;for(let j=0n;j<=6n;j++)s+=(j%2n?-1n:1n)*(f/fact(2n*j))*(x**(2n*j))*D**(12n-2n*j);
 return U(s,den);}
 const qs=[0n];for(let i=0n;i<N;i++){const a=pi*trap(i)/(2n*D),v=cosHi(a);qs.push(qs.at(-1)+U(18n*v,100n*N));}
 const diamT=Q(853756406,1000000000),rad=Q(12,1000),half=diamT/2n+rad;
 if(diamT*diamT<=Q(85,100)**2n+Q(8,100)**2n||diamT*diamT<=Q(425,1000)**2n+Q(739,1000)**2n)throw Error("polygon diameter");
 let max=(half**2n+(qs[n]+Q(1,100))**2n),where=-1;for(let i=0;i<n;i++){const r=(half+qs[i+1])**2n+qs[n-i]**2n;if(r>max){max=r;where=i;}}
 function rootHi(k){let a=0n,b=D;while(b-a>1n){const m=(a+b)/2n;if(m*m<k)a=m;else b=m;}return b;}
 const diameter=2n*rootHi(max),far=Q(70960,100000),eta=Q(81_2,10_000),h=Q(11402823673215n,100000000000000n),c=Q(4_95,100000),zl=Q(23,100000);
 if(far>Q(699,1000)+rad-Q(699,1000)*Q(2,1000)/D)throw Error("far bottom witness");
 const sinlo=eta-U(eta**3n,6n*D*D),oneMinusCos=U(eta*eta,2n*D);
 const held=(far-c)*sinlo/D-U(2n*h*oneMinusCos,D)-2n*zl;
 if(diameter>=Q(11060,10000)||Q(1107,10000)*10n<=diameter||20n*held<=diameter||5n*Q(2219998,10000000)<=diameter)throw Error("whole body budget");
 return {n,scale:String(D),diameter_hi:String(diameter),diameter_approx:Number(diameter)/Number(D),half_height_hi:String(qs[n]),max_cell:where,
  far_mark:String(far),held_if_center_abs_Z_below_00023_and_Y_below_00495:String(held),held_approx:Number(held)/Number(D)};
}
if(typeof require==="function"&&require.main===module)console.log(JSON.stringify(quarterProof(Number(process.argv[2]||4096))));
if(typeof module!=="undefined")module.exports={quarterProof};
