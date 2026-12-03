"use strict";
/* Signed diagnostics for a material-matched terminal ring, in its own cone frame. */
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const sub=(a,b)=>a.map((x,j)=>x-b[j]);
const cross=(a,b)=>a.map((_,j)=>a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3]);
const unit=v=>{const n=Math.hypot(...v);if(!(n>0))throw Error("Degenerate endpoint frame");return v.map(x=>x/n);};
function frame(jet){
 const A=unit(jet[1]),n=unit(cross(jet[2],A)),T=unit(cross(A,n));
 return [A,T,n];
}
function sqrtUpper(n){
 if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 for(;;){const y=(x+n/x)/2n;if(y>=x)break;x=y;}
 return x*x<n?x+1n:x;
}
function doubleNumerator(x){
 const v=new DataView(new ArrayBuffer(8));v.setFloat64(0,x);const b=v.getBigUint64(0),e=Number(b>>52n&2047n);
 if(e===2047)throw Error("Nonfinite spatial data");
 const m=b&((1n<<52n)-1n),y=e?((1n<<52n)|m)<<BigInt(e-1):m;
 return b>>63n?-y:y;
}
function chordCertificate(final,target,i,j){
 const square=a=>a[i][0].reduce((s,x,k)=>{const d=doubleNumerator(x)-doubleNumerator(a[j][0][k]);return s+d*d;},0n);
 const A=square(final),B=square(target),v=A-B,n=v<0n?-v:v,d=(1n<<1075n)*(sqrtUpper(A)+sqrtUpper(B));
 if(!d)throw Error("Coincident witness pair");
 return {indices:[i,j],side_sign:v<0n?-1:1,lower_num:n.toString(),lower_den:d.toString(),
     lower_decimal_truncated_1e25:Number(n*10n**25n/d)*1e-25};
}
function findChord(final,target){
 let best=-1,ids=[0,1];
 for(let i=0;i<final.length;i++)for(let j=0;j<i;j++){
   const a=sub(final[i][0],final[j][0]),b=sub(target[i][0],target[j][0]);
   const diff=a.reduce((s,x,k)=>s+(x-b[k])*(x+b[k]),0);
   const denom=Math.hypot(...a)+Math.hypot(...b),v=denom?Math.abs(diff)/(2*denom):0;
   if(v>best){best=v;ids=[i,j];}
 }
 return chordCertificate(final,target,...ids);
}

/* Two exact spatial meridians annihilate an arbitrary vertical translation. */
function verticalCertificate(final,target,i,j){
 const exact=(p,k)=>target[p][k].map(doubleNumerator);
 const A=exact(i,1),B=exact(j,1),dis=p=>final[p][0].map((x,k)=>doubleNumerator(x)-doubleNumerator(target[p][0][k]));
 const doti=(a,b)=>a.reduce((s,x,k)=>s+x*b[k],0n),abs=x=>x<0n?-x:x;
 const n=abs(B[2]*doti(A,dis(i))-A[2]*doti(B,dis(j)));
 const d=(1n<<1074n)*(abs(B[2])*sqrtUpper(doti(A,A))+abs(A[2])*sqrtUpper(doti(B,B)));
 if(!d)return null;
 return {indices:[i,j],lower_num:n.toString(),lower_den:d.toString(),
   lower_decimal_truncated_1e25:Number(n*10n**25n/d)*1e-25};
}

function measure(edge){
 const {u,final,target,dz}=edge,N=u.length;
 if(N<4||final.length!==N||target.length!==N||!Number.isFinite(dz))throw Error("Unmatched material edges");
 const frames=target.map(frame),gap=final.map((j,i)=>j.map((y,k)=>sub(y,target[i][k])));
 const data=gap.map((rows,i)=>rows.map((d,k)=>{
    const w=d.slice();if(!k)w[2]-=dz;return frames[i].map(a=>dot(w,a));
 }));
 function report(vertical){
  return [0,1,2,3,4,5].map(k=>{
   const peak=[0,0,0],where=[0,0,0];let tangent=-1,tangentAt=0;
   for(let i=0;i<N;i++){
    const q=data[i][k].map((v,j)=>v-(k?0:vertical*frames[i][j][2]));
    for(let a=0;a<3;a++)if(Math.abs(q[a])>Math.abs(peak[a])){peak[a]=q[a];where[a]=i;}
    const h=Math.hypot(q[0],q[1]);if(h>tangent){tangent=h;tangentAt=i;}
   }
   return {signed_peak:peak,indices:where,tangent,tangentAt};
  });
 }
 const rows=data.map((a,i)=>[a[0][0],a[0][1],frames[i][0][2],frames[i][1][2]]);
 const maxAt=t=>rows.reduce((s,[v,w,a,b])=>Math.max(s,Math.hypot(v-t*a,w-t*b)),0);
 const old=maxAt(0),largest=rows.reduce((s,r)=>Math.max(s,Math.hypot(r[2],r[3])),0);
 let lo=largest?-2*old/largest:0,hi=-lo;
 for(let i=0;i<96;i++){let a=(2*lo+hi)/3,b=(lo+2*hi)/3;if(maxAt(a)<maxAt(b))hi=b;else lo=a;}
 const opt=(hi+lo)/2;let pos,neg,horizontal=0,horizontalAt=0;
 for(let i=0;i<rows.length;i++){
  const [x,y,a,b]=rows[i],p=x-opt*a,q=y-opt*b,L=Math.hypot(p,q),h=Math.hypot(a,b);
  const inv=h?(x*b-y*a)/h:Math.hypot(x,y);
  if(Math.abs(inv)>Math.abs(horizontal)){horizontal=inv;horizontalAt=i;}
  if(!L)continue;const beta=(p*a+q*b)/L,alpha=(p*x+q*y)/L,rec={i,beta,alpha};
  if(beta>=0&&(!pos||L>pos.L))pos={...rec,L};
  if(beta<=0&&(!neg||L>neg.L))neg={...rec,L};
 }
 let dual=Math.abs(horizontal),pair=null;
 if(pos&&neg&&pos.beta>neg.beta){
   const w=-neg.beta/(pos.beta-neg.beta),v=w*pos.alpha+(1-w)*neg.alpha;
   if(v>dual){dual=v;pair=[pos.i,neg.i,w];}
 }
 let gram=0,skew=0,radius=0;
 for(let i=0;i<N;i++){
  const s=target[i][1],t=target[i][2],a=gap[i][1],b=gap[i][2],r=Math.hypot(...t),l=Math.hypot(...s);
  const X=(2*dot(s,a)+dot(a,a))/(l*l),Y=(dot(s,b)+dot(t,a)+dot(a,b))/(l*r),Z=(2*dot(t,b)+dot(b,b))/(r*r);
  gram=Math.max(gram,Math.abs((X+Z)/2)+Math.hypot((X-Z)/2,Y));
  skew=Math.max(skew,Math.abs(dot(s,b)-dot(t,a))/(2*l*r));radius+=r/N;
 }
 return {rays:N,profile_radius_mean:radius,original_vertical_shift:dz,original_shift:report(0),
    best_tangent_vertical_shift:dz+opt,relative_vertical_change:opt,optimal_tangent:report(opt)[0],
    numerical_dual:dual,dual_witness:pair,horizontal_tangent_invariant:horizontal,horizontal_tangent_index:horizontalAt,
    rigid_chord:findChord(final,target),meridional_vertical:pair?verticalCertificate(final,target,pair[0],pair[1]):null,original_seam_gram_relative:gram,original_seam_skew:skew};
}
if(require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto"),[source,out]=process.argv.slice(2);
 if(!source||!out)throw Error("Use edge.json out.json");
 const b=fs.readFileSync(source),e=JSON.parse(b),d=measure(e);
 d.source_edge_sha256=crypto.createHash("sha256").update(b).digest("hex");d.binding=e.binding;d.field_sha256=e.field_sha256;
 fs.writeFileSync(out,JSON.stringify(d)+"\n");
}
module.exports={measure,chordCertificate,verticalCertificate};
