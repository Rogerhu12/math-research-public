"use strict";
// Directed constants for the two signed longitudinal lines, a transversely
// ruled open subband of the right wing, and one rigid exterior of R407.
function bounds(epsNumerator=2n){
 const d=10n**40n,q=(a,b=1n)=>BigInt(a)*d/BigInt(b),cup=(n,m)=>(n+m-1n)/m,mul=(a,b)=>cup(a*b,d),div=(a,b)=>cup(a*d,b),sq=a=>mul(a,a),rt=n=>{let l=0n,h=4n*d;while(h-l>1n){let m=(l+h)/2n;if(m*m>=n*d)h=m;else l=m;}return h;};
 const e=q(epsNumerator,10n**15n),x=q(110999,1000000),b=q(42,100),w=q(80,1000000),L=b-x;
 const length2=95481623247336437161909293316107667995n*10n,
 excess=mul(d+e,length2)-sq(L),trans=rt(excess),vx=rt(div(excess,mul(b,x)));
 const base=q(31248783,10n**9n),sphere=div(base+div(mul(L,2n*rt(e)),w),d-e);
 const dx=2n*vx,dy=2n*sphere,op=rt(cup(sq(dx)+sq(dy)+sq(dx+dy),2n));
 const shell=2n*trans+mul(dx,q(553,1000))+mul(op,rt(sq(q(82004,100000))+sq(q(22806,100000))));
 const flat=2n*trans+mul(dx,b)+mul(op,q(438,10000))+2n*mul(q(388,10000),rt(q(21,100)));
 const reachD=q(85,100)+2n*(q(10602,1000000)+q(1139,10000));
 if(excess<=0n||reachD<=q(10990,10000)||20n*shell>=reachD||20n*flat>=reachD)throw Error("size comparison");
 return Object.fromEntries(Object.entries({scale:d,epsilon:e,length_squared_upper:length2,center_displacement_each:trans,x_direction_each:vx,transverse_direction_each:sphere,rotation_difference:op,whole_shell:shell,whole_inlay:flat,diameter_lower:reachD}).map(([k,v])=>[k,v.toString()]));}
if(typeof module!=="undefined")module.exports={bounds};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify([bounds(0n),bounds(2n)]));