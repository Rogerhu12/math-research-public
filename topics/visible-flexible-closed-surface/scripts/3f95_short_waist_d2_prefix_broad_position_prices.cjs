'use strict';
function guarded(P,Q,regular,origin,count,F,O) {
 const inverse=O.riesz(regular);
 const x=Float64Array.from(origin);let old=F.score(P,x),test=F.score(Q,x);
 const history=[{old,test}],N=x.length,idx=Array.from({length:5},(_,j)=>P.data.filter((_,i)=>i%5===j));
 function prep(D){for(const s of D.data){const v=F.sample(s,[]);const bs=v.v[2]-s.V[2],bu=v.u[2]-s.U[2];s.eg=s.e+bs*bs;s.gg=s.g+bu*bu;s.fg=bs*bu;}}
 prep(P);prep(Q);
 for(let it=0;it<count;it++){
   const cuts=O.choose(P,x),cuts2=O.choose(Q,x);
   cuts.push(...cuts2);
   const fit=F.fit({...P,data:idx[it%5]},x,old,1e-4,3);
   if(!fit.every(Number.isFinite))throw Error('bad broad direction');
   const current=O.fields(P,x),current2=O.fields(Q,x);
   const lo=(z,p)=>z.K<2.602&&z.D<3.835&&z.gram<p.gram-1e-9;
   let best=null;
   for(const gain of [1,.35,.10]){
     const seed=fit.map(v=>v*gain), lines=cuts.map(r=>{
       let b=r.b;for(let j=0;j<N;j++)b+=r.J[j]*seed[j];return {...r,b};
     });
     for(const trust of [0,.6,5]){
       const green=trust?O.direction(lines,inverse,trust):new Float64Array(N);
       const dir=seed.map((v,j)=>v+green[j]);
       const d=O.fields(P,dir,true),q=O.fields(Q,dir,true);
       for(const a of [1,.65,.4,.2,.09,.035,.014]){
          const z=O.fastScore(current,d,a,P);
          if(!lo(z,old))continue;
          const zz=O.fastScore(current2,q,a,Q);if(!lo(zz,test))continue;
          const cost=Math.max(z.gram,zz.gram);
          if(!best||cost<best.cost)best={dx:dir,a,z,zz,cost,gain,trust};
       }
     }
   }
   if(!best)break;
   for(let j=0;j<N;j++)x[j]+=best.a*best.dx[j];
   old=best.z;test=best.zz;history.push({old,test,gain:best.gain,trust:best.trust,scale:best.a});
 }
 return {history,c:Array.from(x)};
}
module.exports={guarded};
if(require.main===module) {
 const fs=require('node:fs'),crypto=require('node:crypto');
 const P=require('./3f95_root_material_margin_d2_prefix.cjs'),D=require('./3f95_short_waist_d2_fixed_prefix_positions.cjs');
 const F=require('./3f95_short_waist_d2_closed_position_steps.cjs'),O=require('./3f95_short_waist_d2_prefix_position_exchange.cjs');
 const B=P.build(),digest=b=>crypto.createHash('sha256').update(b).digest('hex');
 if(require('./3f95_r262_d2_planar_band_observe.cjs').coefficientDigest(B)!==P.registered)throw Error('unexpected prefix');
 const raw=fs.readFileSync(process.argv[2]);if(digest(raw)!=='6c4a47a51ea2cf22d6716d64b0117d4b7071f90d4c9b1c11cb26a561f6e887cf')throw Error('unexpected 180-control parent');
 const start=Array.from({length:180},(_,i)=>raw.readDoubleLE(8*i));
 const mesh=(n,v,r,a)=>D.mesh(B,n,v,16,r,a,6,17);
 const result=guarded(mesh(96,25,.231,.113),mesh(96,30,.653,.667),mesh(24,10,.091,.27),start,6,F,O);
 const ind=mesh(128,83,.318,.392),obs=[F.score(ind,start,.31),F.score(ind,result.c,.31)];
 const dest=Buffer.alloc(8*result.c.length);result.c.forEach((x,i)=>dest.writeDoubleLE(x,8*i));
 if(process.argv[3])fs.writeFileSync(process.argv[3],dest);
 console.log(JSON.stringify({parent:digest(raw),field:digest(dest),history:result.history,independent:obs}));
}
