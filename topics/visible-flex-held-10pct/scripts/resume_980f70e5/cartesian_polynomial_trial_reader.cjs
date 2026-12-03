'use strict';
const fs=require('node:fs'),zlib=require('node:zlib');
const p=require('./certified_signed_polynomial.cjs'),c=require('./certify_signed_polynomial_trial.cjs');
const {Q}=require('./keep_macro_variable_anisotropy.cjs');
class Reader{
 constructor(file,components,magic){this.fd=fs.openSync(file,'r');this.pos=0;this.index=-1;this.previous=null;this.components=components;if(this.line()!==magic)throw Error('Unknown finite trial');this.header=JSON.parse(this.line());if(this.header.parity.length!==components)throw Error('Trial component count differs');}
 read(n){const b=Buffer.alloc(n);let at=0;while(at<n){const k=fs.readSync(this.fd,b,at,n-at,this.pos);if(!k)throw Error('Incomplete finite trial');at+=k;this.pos+=k;}return b;}
 line(){const bytes=[];while(true){const x=this.read(1)[0];if(x===10)return Buffer.from(bytes).toString();if(bytes.length>100000)throw Error('Long trial header');bytes.push(x);}}
 get(index){while(this.index<index){const size=this.read(4).readUInt32LE(0);if(size>20000000)throw Error('Oversized finite record');const b=zlib.gunzipSync(this.read(size)),h=this.header,count=h.degree*h.subcells+1,stride=this.components*(h.order+1);
  if(b.readUInt32LE(0)!==this.index+1||b.readUInt32LE(4)!==count||b.length!==8+8*count*stride)throw Error('Finite trial record differs');
  const first=Array.from({length:stride},(_,j)=>b.readDoubleLE(8+8*j)),last=Array.from({length:stride},(_,j)=>b.readDoubleLE(8+8*((count-1)*stride+j)));
  if(this.previous&&first.some((x,j)=>x!==this.previous[j]))throw Error('Unpaid finite-trial jump');if(!this.first)this.first=first;this.previous=last;this.index++;this.buffer=b;}
  if(this.index!==index)throw Error('Reverse finite-trial traversal');return this.buffer;}
}
function interpolate(record,h,sub,component,basis,components=12){
 const D=h.degree,m=h.order,columns=[];let fact=1n;for(let j=2;j<=D;j++)fact*=BigInt(j);
 for(let k=0;k<=m;k++){
  const values=Array.from({length:D+1},(_,i)=>p.binary64(record.readDoubleLE(8+8*(((sub*D+i)*components+component)*(m+1)+k))));
  const den=values.reduce((a,x)=>a>x[1]?a:x[1],1n),nums=Array(D+1).fill(0n);
  for(let i=0;i<=D;i++){const n=values[i][0]*(den/values[i][1]);for(let j=0;j<=D;j++)nums[j]+=n*basis[i][j];}
  columns.push({den:den*fact,nums});
 }
 return {degree:D,order:m,parity:h.parity[component],columns};
}
function angularDerivative(data){
 return {...data,parity:1-data.parity,columns:data.columns.map((x,k)=>({den:x.den,nums:x.nums.map(n=>BigInt(data.parity?-k:k)*n)}))};
}
function sampleData(first,h,component){
 return {degree:0,order:h.order,parity:h.parity[component],columns:Array.from({length:h.order+1},(_,k)=>c.column([new Q(...p.binary64(first[component*(h.order+1)+k]))]))};
}
module.exports={Reader,interpolate,angularDerivative,sampleData};
