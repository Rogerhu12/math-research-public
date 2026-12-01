'use strict';

function fixture(m,b,c){
 const radial=[.184,.54,.7913],eps=1e-6,queries=[];
 const key=(j,t)=>j+'/'+t;
 const index=new Map();
 function request(j,t){const k=key(j,t);if(!index.has(k)){index.set(k,queries.length);queries.push([j,t]);}}
 for(let j=0;j<6;j++){
   for(const t of radial)for(const d of [-eps,0,eps])request(j,t+d);
   request(j,0);request(j,1);
 }
 const rows=m.tables(b,c,queries);
 const call=(j,t,u,h)=>m.six(rows[index.get(key(j,t))],j,t,u,h,true);
 let fd=0,gap=0;
 for(let j=0;j<6;j++)for(const t of radial)for(const u of [.137,1.8,2.33])for(const h of [0,.324,Math.PI/2]){
   const w=call(j,t,u,h),a=call(j,t+eps,u,h),v=call(j,t-eps,u,h);
   const l=call(j,t,u+eps,h),r=call(j,t,u-eps,h);
   const pairs=[[a[0],v[0],w[1]],[l[0],r[0],w[2]],[a[1],v[1],w[3]],[l[1],r[1],w[4]],[l[2],r[2],w[5]]];
   for(const [A,B,z] of pairs)for(let k=0;k<3;k++)fd=Math.max(fd,Math.abs((A[k]-B[k])/(2*eps)-z[k]));
 }
 for(let j=0;j<6;j++)for(const u of [0,.289,1.5])for(const h of [0,.627]){
   const norm=(J,t)=>{
     const q=m.coordinate(J,t),w=m.ring(q.side,q.v,q.plane,q.flat);
     const a=call(J,t,u,h),l=Math.abs(q.vt)*w.w,lp=Math.abs(q.vt)*w.wv*q.vt;
     return [a[0],a[1].map(x=>x/l),a[2],a[3].map((x,i)=>x/(l*l)-lp*a[1][i]/(l*l*l)),a[4].map(x=>x/l),a[5]];
   };
   const a=norm(j,1),v=norm((j+1)%6,0);
   for(const z of [0,1,2,3,4,5])for(let k=0;k<3;k++)gap=Math.max(gap,Math.abs(a[z][k]-v[z][k]));
 }
 const diam=[0,Math.PI/2].map(h=>{
   const a=call(0,0,0,h)[0],v=call(0,0,Math.PI,h)[0];
   return Math.hypot(...a.map((x,i)=>x-v[i]));
 });
 return {fd,gap,diam,delta:Math.abs(diam[1]-diam[0])/2};
}
if(require.main===module){
 const fs=require('node:fs'),crypto=require('node:crypto');
 const raw=fs.readFileSync(process.argv[2]);
 const args=process.argv.slice(2),flag=args.indexOf('--manifest');
 const c=Array.from({length:raw.length/8},(_,i)=>raw.readDoubleLE(8*i));
 const prefix=require('./3f95_root_material_margin_d2_prefix.cjs'),b=prefix.build();
 if(flag>=0){
   const manifest=JSON.parse(fs.readFileSync(args[flag+1],'utf8'));
   require('./3f95_short_waist_d2_prefix_manifest.cjs').verify(b,raw,manifest);
 }else{
  if(crypto.createHash('sha256').update(raw).digest('hex')!==require('./3f95_short_waist_d2_fixed_prefix_positions.cjs').firstSHA)throw Error('unexpected field');
  if(require('./3f95_r262_d2_planar_band_observe.cjs').coefficientDigest(b)!==prefix.registered)throw Error('unexpected band');
 }
 const r=fixture(require('./3f95_short_waist_d2_prefix_six.cjs'),b,c);
 console.log(JSON.stringify(r));
 if(!(r.fd<2e-6&&r.gap<1e-9&&r.delta>.1929))throw Error('original material coordinate verification failed');
}
module.exports={fixture};
