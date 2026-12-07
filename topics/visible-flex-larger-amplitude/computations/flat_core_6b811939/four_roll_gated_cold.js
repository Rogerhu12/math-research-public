'use strict';
const fs=require('fs'),P=require('./four_roll_positive_port'),B=require('./four_roll_bridge'),F=require('./four_roll_gated'),I=require('./four_roll_receiver');
function input(v){return {...I.INPUT,a:v.p.cut,span:v.p.span,kx:0,ky:0};}
function cold(dir,chart=0){
 fs.mkdirSync(dir,{recursive:true});const cap=P.positiveCap('n',9,20,chart).cap;
 let m=5,j=6,nf=1+m*(j+1),x=new Float64Array(nf+5);x.fill(.0001,nf);
 const p={gate:[.045,.31],cut:.12,span:.18,axes:['x'],deg:4,ceiling:2.87,penalty:.04,worldWeight:1400,localWeight:.02,peakScale:9e-7};
 let s=B.run(cap,{makeRows:F.rows,nrad:m,J:j,nr:24,nq:24,steps:38,roll:0,physical:p,initial:x},()=>{});x=s.x;
 const v={chart,capJ:9,capNr:20,m,j,p,x:Array.from(x),k:s.k,h:s.hist.at(-1)};fs.writeFileSync(dir+'/target.json',JSON.stringify(v));
 console.log(JSON.stringify({stage:'design',h:v.h,k:v.k,first:s.hist[0]}));return v;
}
function refine(dir,v,stop=11){
 const ref=P.positiveCap('n',v.capJ,v.capNr,v.chart).cap,E=F.canonical(ref,input(v),v.x,v.m,v.j,v.p,160);let m=v.m,j=v.j,x=v.x;
 for(let [mm,jj,nr,nq,it,capJ,capNr] of [[8,8,26,25,40,11,23],[11,11,32,30,42,13,26]]){if(mm>stop)break;
  let cap=P.positiveCap('n',capJ,capNr,v.chart).cap,p={...v.p,localWeight:.008,worldWeight:2200,peakScale:2e-7};
  x=B.liftWord(x,m,j,mm,jj);let s=B.run(cap,{makeRows:F.rows,nrad:mm,J:jj,nr,nq,steps:it,roll:0,initial:x,physical:{...p,frozenE:E}},()=>{});
  x=s.x;m=mm;j=jj;let out={m,j,capJ,capNr,chart:v.chart,p,x:Array.from(x),k:s.k,h:s.hist.at(-1)};fs.writeFileSync(dir+'/fixed-'+m+'.json',JSON.stringify(out));
  console.log(JSON.stringify({stage:'fixed-'+m,h:out.h,k:out.k,first:s.hist[0]}));}
}
module.exports={cold,refine,input};
if(require.main===module){let [kind='design',dir='/tmp/positive-flat',arg='near']=process.argv.slice(2);let chart=arg==='near'?0:'ordinary';
 if(kind==='design')cold(dir,chart);else if(kind==='fixed')refine(dir,JSON.parse(fs.readFileSync(dir+'/target.json')),+(arg||11));else throw Error('use design or fixed');}

