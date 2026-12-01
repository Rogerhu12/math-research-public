'use strict';
const I=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
const G=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs').geometry;
const T=require('./3f95_short_waist_d2_marked_meridian_normal_tube.cjs');
const Reference=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
const Base=require('./3f95_short_waist_d2_tiled_meridian_tube.cjs');
const Rotate=require('./3f95_short_waist_d2_rotated_normal_margin.cjs');
const {up,c,one,add,sub,mul,div,scale,constant,abs,ua,um,trig}=I;
const middle=a=>(a[0]+a[1])*.5;
let roots;const steps=new Map();
function angle(n,i){
 if(!roots)roots=trig(8192);
 if(n===4096)return roots[i];
 const old=angle(n/2,Math.floor(i/2));if(!(i%2))return old;
 if(!steps.has(n)){
   const h=div(constant(Math.PI),n),h2=G.sq(h);
   steps.set(n,[add(sub(one,div(h2,2)),[0,div(G.sq(h2),24)[1]]),
      add(sub(h,div(mul(h2,h),6)),[0,div(mul(G.sq(h2),h),120)[1]])]);
 }
 const [a,b]=old,[cs,sn]=steps.get(n);
 return [sub(mul(a,cs),mul(b,sn)),add(mul(b,cs),mul(a,sn))];
}
function sampledGrid(n,ids){
 if(n<4096)return T.sampledGrid(n,ids);
 if(!Number.isSafeInteger(n)||n>2**24||!Number.isInteger(Math.log2(n)))throw Error('angular grid must be dyadic');
 const m=ids.length,cs=[],sn=[],ec=[],es=[],h=up(up(Math.PI)/n),memo=new Map();let err=0;
 for(let k=0;k<=40;k++){
    const kh=um(k,h),quad=um(.5,um(kh,kh)),C=new Float64Array(m),S=new Float64Array(m),CE=new Float64Array(m),SE=new Float64Array(m);
    for(let j=0;j<m;j++){
      const id=ids[j];if(!Number.isSafeInteger(id)||id<0||id>=n/2)throw Error('invalid angle');
      const index=(k*(2*id+1))%(2*n);let z=memo.get(index);
      if(!z){z=angle(n,index);memo.set(index,z);}
      C[j]=middle(z[0]);S[j]=middle(z[1]);err=Math.max(err,up(z[0][1]-z[0][0]),up(z[1][1]-z[1][0]));
      CE[j]=ua(um(abs(z[1]),kh),quad);SE[j]=ua(um(abs(z[0]),kh),quad);
    }
    cs.push(C);sn.push(S);ec.push(CE);es.push(SE);
 }
 return {n,m,cs,sn,err,spread:{sn:es,cs:ec}};
}
function gate(x,mode='tube',geometry,radius=.3833){
 const b=T.shapeGate(x,mode,geometry);if(b.k<=0)b.k=Math.max(b.k,Rotate.bound(x,radius));return b;
}
function setup(field,physical,panels,rows,stream=false){
 const needed=new Set(rows.map(r=>r[0]+'/'+r[1])),ranges=[3,4,5].map(j=>{
    const local=rows.filter(r=>r[0]===j);
    return local.length?[Math.min(...local.map(r=>r[2])),Math.max(...local.map(r=>r[3]))]:null;
 });
 const intervals=[3,4,5].map(j=>{
   const rowsOfChart=rows.filter(row=>row[0]===j).map(row=>[row[2],row[3]]).sort((a,b)=>a[0]-b[0]);
   const merged=[];
   for(const row of rowsOfChart){
      const prev=merged.at(-1);
      if(prev&&row[0]<=prev[1])prev[1]=Math.max(prev[1],row[1]);else merged.push(row);
   }
   return merged;
 });
 function retain(j,x){
   const box=Reference.asNumber(x),rs=intervals[j-3];let l=0,r=rs.length;
   while(l<r){const m=(l+r)>>1;if(rs[m][1]<box[0])l=m+1;else r=m;}
   return l<rs.length&&rs[l][0]<=box[1];
 }
 const ref=Reference.table(field.charts[2].knots.at(-1),panels,true,'whole-cell',stream?retain:null);
 ref.cells=ref.cells.map((ss,j)=>ranges[j]?ss.filter(s=>{
   const t=Reference.asNumber(s.x);return t[0]<=ranges[j][1]&&t[1]>=ranges[j][0];
 }):[]);
 const spans=I.normalized(field).map(ch=>ch.rows.slice(1).map((row,i)=>{
    const a=ch.knots[i],b=ch.knots[i+1],h=sub(c(b),c(a));
    return {a,b,h,p:needed.has(ch.j+'/'+i)?G.physicalControls(ch.rows[i],row,h):null};
 }));
 return {physical,spans,ref};
}
let last=null;
function six(o,j,i,l,r,grid){
 if(!last||last.o!==o||last.j!==j||last.i!==i||last.l!==l||last.r!==r){
   const s=o.spans[j-3][i],z=Reference.lookup(o.ref,j,l,r);
   last={o,j,i,l,r,z,g:G.graph(j,[l,r]),native:G.nativePolynomial(s.p,s.h,s.a,l,r),
         extra:G.groupPolynomials(o.physical,z,false)};
 }
 return T.assemble(last.z,last.g,G.evaluateNative(last.native,grid),G.evaluateGroups(last.extra,grid),grid,j,l,r);
}
module.exports={setup,sampledGrid,six,shapeGate:gate};
