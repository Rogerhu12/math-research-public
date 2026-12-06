import {readFileSync} from 'node:fs';
import {unpackSeed} from './2026-12-06-e68bc6c3-amplitude-smooth-turning-pair-replay.mjs';
const D=10n**32n, T=10n**12n, abs=x=>x<0n?-x:x, up=(x,y)=>(x+y-1n)/y, mul=(x,y)=>up(x*y,D), div=(x,y)=>up(x*D,y);
const bin=(n,k)=>{let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n-i+1)/BigInt(i);return z;};
function polarCoefficientBounds(A,eps){const n=A.length,M=244,H=Array(n+1).fill(0n),encoded=String(eps),d=encoded.split('.')[1].length,en=BigInt(encoded.replace('.','')),ed=10n**BigInt(d);
 for(let j=1;j<=n;j++)for(let l=0;l<=j;l++)for(let s=0;s<=n-j;s++)H[l+s]+=A[j-1]*bin(j,l)*100n**BigInt(l)*(-43n)**BigInt(j-l)*bin(n-j,s)*100n**BigInt(n-j-s)*(-43n)**BigInt(s);
 const bm=Array.from({length:M+1},(_,k)=>bin(n+k-1,k)*43n**BigInt(k)),B=[];
 for(let k=0;k<=M;k++){let z=0n;for(let i=0;i<=n&&i<=k;i++)z+=H[i]*bm[k-i]*100n**BigInt(i); B.push(up(abs(z)*en*D,ed*T*100n**BigInt(n+k)));}
 const head=B[1],far=up(en*D*A.reduce((q,x,j)=>q+abs(x)*4n**BigInt(j+1),0n)*2n**BigInt(M+1),ed*T*3n**BigInt(M)),tail=B.slice(2).reduce((a,b)=>a+b,far);
 return {head,far,tail,norm:head+tail};
}
function runOne(n,z){const fixes=[];for(let north of [false,true]){let row=z.Z[north?z.Z.length-1:0],A=row.slice(0,n).map(x=>BigInt(Math.round(x*1e12))),BA=row.slice(n).map((x,i)=>BigInt(north?-1:1)*BigInt(Math.round(x*1e12))-A[i]),b=polarCoefficientBounds(A,z.eps),ba=polarCoefficientBounds(BA,z.eps),a=b.norm,h=div(mul(b.head,b.head),39994n*D/10000n),V=a+h,e=north?22n*D/1000000n:0n;
 const rr=div(2n*mul(b.head,b.tail)+mul(b.tail,b.tail)+2n*mul(a,h)+mul(h,h)+mul(mul(b.head,b.head),V)+mul(e,mul(V,V)),D-V)+mul(e,V),db=mul(111n*D/100n,rr);
 if(a>=3n*D/1000n||ba.norm+db>=5n*D/10n**9n)throw Error("polar domain or graph error");
 fixes.push({north,first:b.head,allAboveFirst:b.tail,beyond244:b.far,completeA:b.norm,completeStoredMixedMinusA:ba.norm,trueMixedMinusA:db,trueMixedMinusStored:ba.norm+db});}
 return {n,denominator:String(D),bounds:fixes.map(o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,typeof v==='bigint'?String(v):v])))};}
const results=[];for(const n of [25,34]){const parts=['cos','sin'].map(side=>{const f=new URL('./2026-12-06-e68bc6c3-amplitude-focused-threefold-'+n+'-'+side+'-seed.json',import.meta.url);return unpackSeed(JSON.parse(readFileSync(f,'utf8')));});
 results.push(runOne(n,{eps:parts[0].eps,Z:parts[0].Z.map((v,j)=>v.concat(parts[1].Z[j]))}));}
console.log(JSON.stringify(results));
