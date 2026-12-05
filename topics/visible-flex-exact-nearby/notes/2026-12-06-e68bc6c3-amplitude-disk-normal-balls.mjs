import { readFileSync } from "node:fs";
const prior=readFileSync(new URL("./2026-12-06-e68bc6c3-amplitude-exact-annulus.mjs", import.meta.url),"utf8");
const marker="\nconsole.log(JSON.stringify(run()));\n";
if(!prior.endsWith(marker)) throw Error("Unexpected source format");
const supplemental=String.raw`function verticalSections(r,y){
 const [f,a,b,E]=y, [K,a1,b1]=field(r,y,op,true), gamma=mul(K,mul(r,E));
 const r2=mul(r,r),sqrtE=sqrt(E); let upper=0n;
 for(let j=0;j<48;j++){
  const c=hull(rat(j-24,24),rat(j+1-24,24)),sr=sub(one,mul(c,c));
  const s2=I(mx(0n,sr[0]),mn(S,sr[1]));
  const zr=add(a,mul(b,c)),zt2=mul(mul(rat(4),mul(f,f)),s2);
  const N=sqrt(sub(sub(one,div(mul(zr,zr),E)),div(zt2,r2)));
  const L=div(sub(add(a1,mul(b1,c)),mul(gamma,zr)),mul(E,N));
  const T=div(add(mul(rat(-4),mul(f,c)),div(mul(r,zr),E)),mul(r2,N));
  const m0=abs(div(mul(rat(2),sub(b,div(f,r))),mul(mul(r,sqrtE),N)));
  const M=ce(m0*(isqrt(s2[1]*S)+1n),S);
  const delta=sub(L,T),square=mul(delta,delta)[1]+ce(4n*M*M,S);
  const spectral=ce(abs(add(L,T))+isqrt(square*S)+1n,2n);
  const gersh=mx(abs(L),abs(T))+M;
  upper=mx(upper,ce(mn(spectral,gersh)*S,N[0]));
 }
 return upper;
}
const center=dec("1.057829067375143038962104067092955397"),err=rat(1,10n**27n)[1];
const initial=()=>[dec(".12"),add(center,I(-err,err)),dec(".25"),rat(2)];
let y=initial(),values=[];
for(const [r,s,n,k] of [[70,80,160,12],[70,45,200,14],[45,30,210,14],[30,20,240,14],[20,10,320,15],[10,5,300,15],[5,3,240,15],[3,2,200,15],[2,1,1000,15]]){
 if(r===70)y=initial();
 let cells; [y,cells]=advance(r,s,y,n,k);
 let upper=0n; for(const [rr,enclosure] of cells) upper=mx(upper,verticalSections(rr,enclosure));
 need(upper<dec("5.516")[0],"section bound on "+r+" to "+s);
 values.push([r/100,s/100,show(I(upper))[0]]);
}
return values;`;
console.log(JSON.stringify(new Function(prior.slice(0,-marker.length)+"\n"+supplemental)()));
