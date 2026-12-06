// R1998 fixed exact certificates. Run: node R1998-fixed-eisenstein-certificates.js
// No input range, random choices, network, or external packages.
"use strict";
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1]];
const pow=(a,n)=>{let b=[1n,0n];while(n){if(n&1)b=mul(b,a);a=mul(a,a);n>>=1;}return b;};
const trace=a=>2n*a[0]-a[1];
const factor=n=>{if(n<0n)n=-n;const f=[];for(let d=2n;d*d<=n;d+=d===2n?1n:2n){let e=0;while(n%d===0n){n/=d;e++;}if(e)f.push([d.toString(),e]);}if(n>1n)f.push([n.toString(),1]);return f;};
const eq=(a,b,label)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(label);};
const z=pow([5n,-3n],12);
eq(z.map(String),["5842427761","15804565920"],"20 anchor");
eq(factor(z[1]),[["2",5],["3",2],["5",1],["11",1],["13",1],["23",1],["47",1],["71",1]],"20 factorization");
const a=[-5n,-4n];
const ts=[3,6,12,24].map(n=>trace(pow(a,n)));
eq(ts.map(String),["162","7722","-111902958","-2189383013623518"],"-15 traces");
eq(pow(a,48)[1].toString(),(pow(a,3)[1]*ts.reduce((x,y)=>x*y,1n)).toString(),"-15 doubling identity");
const v=pow([255n,-12n],48);
const residues=[71n,239n].map(p=>v.map(x=>((x%p+p)%p).toString()));
eq(residues,[["0","58"],["93","46"]],"255 residues");
const factors=factor(pow(a,48)[1]);
const candidates=factors.map(([x])=>BigInt(x)).filter(p=>p>37n&&p%24n===23n);
eq(candidates.map(String),["47","71","239"],"complete -7 candidate list");
const modPow=(a,n,p)=>{a=(a%p+p)%p;let b=1n;while(n){if(n&1n)b=b*a%p;a=a*a%p;n>>=1n;}return b;};
eq(modPow(-7n,23n,47n).toString(),"46","47 inert in -7");
console.log(JSON.stringify({z12:z.map(String),factor20:factor(z[1]),traces:ts.map(x=>({value:String(x),factor:factor(x)})),factor48:factors,candidates:candidates.map(String),residues},null,2));
