'use strict';
// All published input is source. Optional runtime JSON files allow a restart.
const fs=require('fs'),P=require('./four_roll_positive_port'),B=require('./four_roll_bridge'),I=require('./four_roll_receiver'),W=require('./four_roll_world');
function design(dir,max=11,chart='ordinary'){
 const cap=P.positiveCap('n',7,16,chart).cap,stages=[[6,6,20,22,35,1,5,1e-3],[6,6,20,22,40,.035,600,9e-6],[8,9,24,28,50,.025,1000,3.5e-6],[11,11,33,32,55,.017,1500,1.3e-6]];
 let x=null,m0=0,j0=0,last;
 for(let z=0;z<stages.length;z++){const [m,j,nr,nq,steps,localWeight,worldWeight,peakScale]=stages[z];if(m>max)break;
  let p={cut:.12,deg:4,axes:['x'],span:.18,ceiling:2.92,penalty:.032,localWeight,worldWeight,peakScale};
  if(x&&(m!==m0||j!==j0))x=B.liftWord(x,m0,j0,m,j);
  let v=B.run(cap,{nrad:m,J:j,nr,nq,steps,roll:0,physical:p,initial:x},()=>{});x=v.x;m0=m;j0=j;
  last={m,j,p,x:Array.from(x),k:v.k,h:v.hist.at(-1),capJ:7,capNr:16,chart};fs.writeFileSync(dir+'/design-'+z+'.json',JSON.stringify(last));console.log(JSON.stringify({stage:z,m,j,first:v.hist[0],last:last.h,roll:v.k}));}
 return last;
}
function input(v){return {...I.INPUT,kx:0,ky:0,a:v.p.cut,span:v.p.span};}
function frozen(dir,word,capJ=11,capNr=23){
 const canonical=require('./four_roll_canonical'),v=JSON.parse(fs.readFileSync(word,'utf8')),inp=input(v);
 const ref=P.positiveCap('n',v.capJ,v.capNr,v.chart).cap,cap=P.positiveCap('n',capJ,capNr,v.chart).cap,E=canonical(ref,inp,v.x,v.m,v.j,v.p,160);
 let x=Float64Array.from(v.x),j0=v.j,m0=v.m;
 for(let [m,j,nr,nq,it] of [[11,11,33,34,24],[14,14,40,40,38]]){
  if(m!==m0||j!==j0)x=B.liftWord(x,m0,j0,m,j);let p={...v.p,localWeight:.009,worldWeight:1800,peakScale:1.2e-6,penalty:.035,ceiling:2.96};
  let z=B.run(cap,{nrad:m,J:j,nr,nq,steps:it,roll:0,physical:{...p,frozenE:E},initial:x},()=>{});x=z.x;m0=m;j0=j;
  const y={m,j,x:Array.from(x),p,h:z.hist.at(-1),k:z.k,capJ,capNr,chart:v.chart};fs.writeFileSync(dir+'/frozen-'+m+'.json',JSON.stringify(y));console.log(JSON.stringify({stage:'frozen-'+m,first:z.hist[0],last:y.h,roll:z.k}));}
}
module.exports={design,frozen,input};
if(require.main===module){let [kind='design',dir='/tmp/flat-receiver',a,b,c]=process.argv.slice(2);fs.mkdirSync(dir,{recursive:true});
 if(kind==='design')design(dir,+(a||11));else if(kind==='frozen')frozen(dir,a,+(b||11),+(c||23));else throw Error('use design or frozen');}
