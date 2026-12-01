'use strict';
const P=require('./3f95_strong_waist_paired_wing_live.cjs');
const N=require('./3f95_root_paired_full_normal.cjs');
function price(g,m=6,count=12){
 const rows=N.markRows(g,P),marks=[0,g.y.length-1].map(t=>g.label.reduce((s,i,j)=>s+(j%2?-1:1)*g.y[t][i][2]/4,0));
 const sign=Math.sign(marks[1]);if(!sign||Math.abs(marks[1])<=Math.abs(marks[0]))throw Error('four-mark support branch');
 const material=Math.abs(marks[1])-Math.abs(marks[0]),n=g.b[0].length/6,time=g.time[0],rays=[];
 for(let f=0;f<3;f++)for(let a=-m;a<=m;a++)for(let b=-m;b<=m;b++){
  const d=[0,0,0];d[f]=m;d[(f+1)%3]=a;d[(f+2)%3]=b;const norm=Math.hypot(...d);
  for(let j=0;j<3;j++)d[j]/=norm;
  let L=Infinity,R=-Infinity,lo,hi;
  for(let i=0;i<g.pos.length;i++){const y=g.y[0][i],q=d[0]*y[0]+d[1]*y[1]+d[2]*y[2];if(q<L){L=q;lo=i;}if(q>R){R=q;hi=i;}}
  rays.push({width:(R-L)/(1-1/(4*m*m)),d,lo,hi});
 }
 rays.sort((a,b)=>b.width-a.width);
 const out=[],seen=new Set();
 for(const r of rays){
  const key=r.lo+'/'+r.hi;if(seen.has(key))continue;seen.add(key);
  const l=Float64Array.from(P.getB(g,r.lo).subarray(0,n)),u=P.getB(g,r.hi).subarray(0,n),v=rows[5].map(x=>-sign*x);
  for(let h=0;h<time.length;h++)for(let i=0;i<n;i++)for(let w=0;w<3;w++)
   v[3*(h*n+i)+w]+=.05/(1-1/(4*m*m))*r.d[w]*time[h]*(u[i]-l[i]);
  out.push({a:v,margin:material-.05*r.width,width:r.width,pair:[r.lo,r.hi]});if(out.length===count)break;
 }
 return {rows:out,marks,material,diameter:rays[0].width};
}
module.exports={price};