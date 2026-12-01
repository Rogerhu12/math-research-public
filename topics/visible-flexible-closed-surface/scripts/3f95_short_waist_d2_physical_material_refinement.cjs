'use strict';
const mark=require('./3f95_short_waist_d2_whole_meridian_mark.cjs');
function refine(coarse,R,M){
 const nr=2*R,nm=2*M,from=2*M+1,to=2*nm+1;
 if(coarse.length!==(R-3)*from)throw Error('wrong coarse map size');
 const c=Array((nr-3)*to).fill(0),mask=[1,4,6,4,1];
 for(let i=0;i<R-3;i++)for(let k=0;k<from;k++){
   const mode=k<=M?k:nm+k-M;
   for(let j=0;j<5;j++)c[(2*i+j)*to+mode]+=coarse[i*from+k]*(mask[j]/8);
 }
 return c;
}
function fixture(c,R,M,L){
 const a=mark.mark(R,M,c,L),b=mark.mark(2*R,2*M,refine(c,R,M),L);
 let max=0;
 for(let j=0;j<=48;j++)for(let k=0;k<23;k++){
   const x=j/48,u=(k+.413)*2*Math.PI/23,s=a.evaluate(x,u),t=b.evaluate(x,u);
   for(let m=0;m<2;m++)for(let d=0;d<6;d++)max=Math.max(max,Math.abs(s[m][d]-t[m][d]));
 }
 if(max>2e-12)throw Error('cardinal refinement fails independent six-jet comparison');
 return max;
}
module.exports={refine,fixture};
if(require.main===module){
 const [dir,out]=process.argv.slice(2);
 if(!out)throw Error('usage: FIELD-DIRECTORY OUTPUT-JSON');
 const fs=require('node:fs'),crypto=require('node:crypto');
 const data=require('./3f95_short_waist_d2_joint_exchange_gram.cjs').input(dir);
 const fit=require('./3f95_short_waist_d2_whole_meridian_mark_fit.cjs').fit;
 const gs=data.physical.map(v=>({coefficients:v.c,radial_spans:v.R,angular_order:v.M}));
 const L=data.chart.length,c0=data.chart.c,sha=c=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(c).buffer)).digest('hex');
 let c=refine(c0,13,6);
 const r={native:data.tags[0],base:data.tags[2],physical:data.tags.slice(3),chart_length:L,radial:26,angular:12,
   six_error:fixture(c0,13,6,L),initial:sha(c),history:[]};
 for(const [nr,na,off] of [[49,80,.483],[69,96,.137]]){
   const z=fit(data.field,nr,na,off,26,12,5,c,gs,L);
   c=z.c;const global=mark.mark(26,12,c,L);r.controls=sha(c);r.inverse_numerators=global.numerators;
   r.inverse_denominator=global.denominator;r.history.push({grid:[nr,na,off],stages:z.hist});
   fs.writeFileSync(out+'.tmp',JSON.stringify({...r,coefficients:c})+'\n');fs.renameSync(out+'.tmp',out);
   console.log(JSON.stringify({controls:r.controls,accepted:z.hist.length-1,initial:z.hist[0].peak[0],peak:z.hist.at(-1).peak[0]}));
 }
}
