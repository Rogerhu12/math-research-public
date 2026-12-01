'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const unit=1n<<1074n;
function integer(view,offset){
 const u=view.readBigUInt64LE(offset),e=Number(u>>52n&2047n);if(e===2047)throw Error('nonfinite');
 let m=u&((1n<<52n)-1n);if(e)m=(m+(1n<<52n))<<BigInt(e-1);return u>>63n?-m:m;}
function literal(x){const b=Buffer.alloc(8);b.writeDoubleLE(x,0);return integer(b,0);}
function moments(dir){
 const meta=JSON.parse(fs.readFileSync(path.join(dir,'parents.json'))),data=fs.readFileSync(path.join(dir,'trace--1.bin'));
 if(meta.shape.join(',')!=='66,17,3,3,207'||crypto.createHash('sha256').update(data).digest('hex')!==meta.ids[0])throw Error('foreign trace');
 return [0,1].map(t=>[0,1,2].map(axis=>{let y=0n;
 for(let l=0;l<17;l++)for(let k=2;k<=103;k+=4){let j=(((l*3)*3+axis)*207+2*k)*8;
 y+=((t*l+(k-2)/4)%2?-1n:1n)*integer(data,j);}
 return y;}));}
function bound(parent,alternate,item){
 const a=moments(parent),b=moments(alternate),v=item.response;
 if(v.length!==4)throw Error('expected two independently time-linear physical responses');
 const c0=literal(v[2]),c1=literal(v[3]),abs=x=>x<0n?-x:x;
 const z=a.map((row,t)=>row.map((x,k)=>unit*x+(c0+(t?-c1:c1))*(b[t][k]-x)));
 const n=abs(z[1][2])-z[0].reduce((s,x)=>s+abs(x),0n);
 return {field:item.field,response:v,all_E3_lower_1e18:String(n*10n**18n/(unit*unit)),
     points:'(2j+1)pi/4 on the common equator, both endpoint times'};}
if(require.main===module){const item=JSON.parse(fs.readFileSync(process.argv[4]));console.log(JSON.stringify(bound(process.argv[2],process.argv[3],item)));}
module.exports={bound};