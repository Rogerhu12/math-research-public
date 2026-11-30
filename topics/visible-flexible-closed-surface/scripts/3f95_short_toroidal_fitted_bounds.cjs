'use strict';
// Certified fitted B-spline on the actual clamped mesh. The Python producer
// converted every span's extraction weights with exact rational arithmetic.
// The bank is local to one proof mesh. Only add() can read its packed values.
// Its frame is the physical 3-fold cylindrical R/Z-cos, T-sin frame and
// every midpoint is (j+1/2)*pi/(3*nu), both for centre and interval jets.
function fittedAngles(K,nu) {
 const harmonics=new Map(),branches=new Map();
 function harmonic(k){
  if(harmonics.has(k))return harmonics.get(k);
  const sine=new Float64Array(nu),cosine=new Float64Array(nu);
  for(let j=0;j<nu;j++){
   const [s,c]=K.sincos(K.scale(k*(j+.5)/nu,K.pi));
   if(Math.max(s[1]-s[0],c[1]-c[0])>5e-10)throw Error('angular coefficient enclosure');
   sine[j]=(s[0]+s[1])/2;cosine[j]=(c[0]+c[1])/2;
  }
  const row=[sine,cosine];harmonics.set(k,row);return row;
 }
 function add(y,weight,k,axis,order){
  const key=9*k+3*axis+order;
  let branch=branches.get(key);
  if(!branch){
   const tangential=axis===1,sine=tangential?order!==1:order===1;
   branch={values:harmonic(k)[sine?0:1],negative:tangential?order===2:order!==0};
   branches.set(key,branch);
  }
  const t=branch.values;
  if(branch.negative){for(let j=0;j<nu;j++)y[j]+=weight*(-t[j])}
  else{for(let j=0;j<nu;j++)y[j]+=weight*t[j]}
 }
 return Object.freeze({kernel:K,nu,offset:.5,frame:'RZcos-Tsin-3k',add,
   counts:()=>({harmonics:harmonics.size,signed_branches:branches.size,
                midpoint_enclosures:harmonics.size*nu,stored_binary64_values:2*harmonics.size*nu})});
}

function fittedSpline(K,field,L,nu,centerOnly=false,angles=null) {
 if(angles&&(angles.kernel!==K||angles.nu!==nu||angles.offset!==.5||angles.frame!=='RZcos-Tsin-3k'))throw Error('Different packed angular grid or physical frame');
 const {pt,dec,add,sub,mul,div,scale,hull}=K,one=pt(1),zero=pt(0),[n,M]=field.space;
 const keys=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]];
 if(n!==field.mesh.length-1||n!==field.bernstein.length||field.mesh[0]!==0||field.mesh[n]!==1)throw Error('mesh dimension');
 const channels=[];
 for(let k=0;k<=M;k++)for(let axis=0;axis<3;axis++)if(axis!==1||k)channels.push([axis,k]);
 const layers=field.bernstein.map((source,i)=>{
  const ds=mul(pt(L),sub(pt(field.mesh[i+1]),pt(field.mesh[i])));
  const r=[source];
  while(r.length<3){
    const last=r.at(-1),p=last.length-1;
    r.push(last.slice(1).map((row,j)=>row.map((v,k)=>div(scale(p,sub(v,last[j][k])),ds))));
  }
  if(source.length!==6||source.some(row=>row.length!==channels.length))throw Error('wrong certified controls');
  return r;
 });
 function split(c,x){
  const y=sub(one,pt(x)),z=pt(x),l=[c[0]],r=[c.at(-1)];
  while(c.length>1){
   c=c.slice(1).map((row,i)=>row.map((a,k)=>add(mul(y,c[i][k]),mul(z,a))));
   l.push(c[0]);r.push(c.at(-1));
  }
  return [l,r.reverse()];
 }
 function restricted(c,x,y){
  if(x===1)return c.at(-1);
  if(x>0)c=split(c,x)[1];
  if(y<1&&1-x>1e-12){const w=div(sub(pt(y),pt(x)),sub(one,pt(x)));c=split(c,Math.min(1,Math.max(0,w[1])))[0]}
  return c.reduce((v,row)=>row.map((q,k)=>hull(v[k],q)));
 }
 const trig=angles?null:Array.from({length:M+1},(_,k)=>Array.from({length:nu},(_,j)=>{
  const [s,c]=K.sincos(scale(k*(j+.5)/nu,K.pi)),sx=(s[0]+s[1])/2,cx=(c[0]+c[1])/2;
  if(Math.max(s[1]-s[0],c[1]-c[0])>5e-10)throw Error('angular coefficient enclosure');
  return [sx,cx];
 }));
 const abs=x=>Math.max(-x[0],x[1]);
 return function enc(i,nt){
  const region=div(centerOnly?pt(i+.5):[i,i+1],pt(nt));
  const cb=[null,null,null];
  for(let j=0;j<n;j++){
   const lo=field.mesh[j],hi=field.mesh[j+1];
   if(region[1]<lo||region[0]>hi)continue;
   const x=div(sub(region,pt(lo)),sub(pt(hi),pt(lo)));
   const lower=Math.min(1,Math.max(0,x[0])),upper=Math.max(0,Math.min(1,x[1]));
   for(let a=0;a<=2;a++){
    const v=restricted(layers[j][a],lower,upper);
    cb[a]=cb[a]?cb[a].map((z,k)=>hull(z,v[k])):v;
   }
  }
  const D={};
  for(const [a,b] of keys){
   const y=Array.from({length:3},()=>new Float64Array(nu)),er=[0,0,0];
   for(let ch=0;ch<channels.length;ch++){
    const [ax,k]=channels[ch],m=3*k,box=cb[a][ch],c=(box[0]+box[1])/2,
     w=m**b,r=Math.max(c-box[0],box[1]-c)+4e-15*abs(box);
    // Center trig bounds, summation/product roundoff and rigorous angular
    // half-cell variation. k=0 has identically zero positive angle derivative.
    er[ax]+=w*(r+(1e-9+(centerOnly?0:K.U[1]*m/(2*nu)))*abs(box));
    const weight=c*w;
    if(angles){angles.add(y[ax],weight,k,ax,b);continue}
    for(let j=0;j<nu;j++){
     const [s,z]=trig[k][j];
     const v=ax===1?(b===0?s:b===1?z:-s):(b===0?z:b===1?-s:-z);
     y[ax][j]+=weight*v;
    }
   }
   D[a+','+b]=y.map((v,ax)=>Array.from(v,x=>K.ball(x-er[ax]*(1+2e-12),x+er[ax]*(1+2e-12))));
  }
  return keys.map(([a,b])=>D[a+','+b].map((v,ax)=>v.map((z,j)=>{
   if(ax===2||b===0)return z;
   const first=D[a+',0'];
   if(b===1)return ax===0?sub(z,first[1][j]):add(z,first[0][j]);
   return sub(add(z,scale(ax===0?-2:2,D[a+',1'][1-ax][j])),first[ax][j]);
  })));
 }
}
function materialFamily(field,kind){
 return kind==="pairs"?{p:field.shape[0],q:field.shape[1]}:field.shape[0];
}
function consume(K,provider,data,raw,options){
 const {start,angles,levels}=options;
 let pending=null,good=new Map(),history=[];
 for(let level=0;level<levels;level++){
  const nt=start*2**level,nu=angles*2**level;
  if(nu>16384)throw Error('directed Fourier angular grid exceeds its registered depth');
  const phys={length:data.phys.length,fraction:data.phys.fraction,rate:data.phys.rate,threshold:data.phys.threshold,nu};
  const native=provider(K,raw,data.phys.cut,phys,data.kind);
  const targets=new Map(),rows=new Map();
  function compose(field){
   const spline=fittedSpline(K,field,data.phys.length,nu);
   function all(i,nt){
    const d=native(i,nt,nu),q=spline(i,nt);
    if(!d)return q;
    return q.map((v,a)=>v.map((w,k)=>w.map((b,j)=>K.add(b,d[a][k][j]))));
   }
   all.onlyRows=pending;return all;
  }
  const ref=compose(data.reference);
  ref.metricOnly=true;ref.capture=(i,e,g)=>targets.set(i,[e,g]);
  K.prove(nt,nu,materialFamily(data.reference,data.kind),ref);
  const fit=compose(data.actual);
  fit.frozen=i=>targets.get(i);
  const names=['area','rho','z','W','norm','mixed','sylvester','offset'];
  const get=i=>{if(!rows.has(i))rows.set(i,{radial:i,pass:true,gram:0,bounds:[Infinity,Infinity,Infinity,Infinity,0,0,Infinity,0]});return rows.get(i)};
  fit.inspect=(i,j,v)=>{
   const q=get(i);
   if(!v){q.pass=false;q.zero_area_enclosure=true;return}
   q.bounds=q.bounds.map((a,k)=>k===4||k===5||k===7?Math.max(a,v[k]):Math.min(a,v[k]));
   if(v[0]<=.015||v[1]<=.115||v[2]<=.348||v[3]<=.115||v[4]>=1.879||v[5]>=3.759||v[6]<=0||v[7]>=1){
    q.pass=false;
    if(!q.first_failure)q.first_failure={j,bounds:v};
   }
  };
  fit.gramCell=(i,v)=>{const q=get(i);q.gram=Math.max(q.gram,v)};
  K.prove(nt,nu,materialFamily(data.actual,data.kind),fit);
  const failed=[];
  for(const [i,row] of rows){if(row.pass)good.set(nt+':'+i,{...row,nt,nu});else failed.push(i)}
  history.push({nt,nu,checked_rows:rows.size,paid_rows:rows.size-failed.length,unresolved:failed,
                examples:failed.slice(0,6).map(i=>rows.get(i).first_failure||{zero_area:true})});
  if(options.emit)options.emit(history.at(-1));
  if(!failed.length){pending=null;break;}
  pending=new Set(failed.flatMap(i=>[2*i,2*i+1]));
 }
 let denom=start*2**(levels-1),covered=0;
 let bounds=[Infinity,Infinity,Infinity,Infinity,0,0,Infinity,0],gram=0;
 for(const [id,q] of good){
  covered+=denom/q.nt;gram=Math.max(gram,q.gram);
  bounds=bounds.map((a,k)=>k===4||k===5||k===7?Math.max(a,q.bounds[k]):Math.min(a,q.bounds[k]));
 }
 if(covered>denom||(pending===null&&covered!==denom))throw Error('adaptive radial cover mismatch');
 return {geometry_complete:covered===denom,covered_finest_units:covered,total_finest_units:denom,
         paid_cells:[...good.values()].reduce((v,r)=>v+r.nu,0),paid_gram_upper:gram,
         paid_bounds:Object.fromEntries(['area','rho','z','W','norm','mixed','sylvester','offset'].map((k,i)=>[k,bounds[i]])),
         unresolved_next_rows:pending?[...pending]:[],history};
}
if(typeof module!=="undefined"&&require.main===module){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const K=require('./3f95_short_toroidal_arch_bounds.cjs'),P=require('./3f95_short_toroidal_incoming_bounds.cjs');
 const [manifest,packet,output,nn='640',aa='512',ll='3']=process.argv.slice(2);
 if(!output)throw Error('Usage: manifest.json exact-fitted-packet.json output.json [radial0 angles0 levels]');
 const hash=b=>crypto.createHash('sha256').update(b).digest('hex'),m=fs.readFileSync(manifest),f=fs.readFileSync(packet);
 const rec=JSON.parse(m),data=JSON.parse(f),bytes=fs.readFileSync(path.join(path.dirname(manifest),rec.payload_file));
 if(hash(m)!=='7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e'||
    data.schema!=='real-torus-fit-and-frozen-reference-bernstein-v1'||hash(bytes)!==data.donor||
    data.donor!==rec.payload_sha256||data.phys.cut!==.7292||data.phys.length!==1.4679531693636219||
    data.phys.fraction!==.44||data.phys.threshold!==12||data.phys.rate!==.6||data.phys.width!==.0001||
    data.phys.reference_coefficients!==data.reference_coefficient)throw Error('wrong actual state or target definition');
 const j=rec.s.findIndex((v,i)=>v<=data.phys.cut&&rec.s[i+1]>data.phys.cut);
 const raw=[rec.s[j],rec.s[j+1]];
 for(const a of [j,j+1])raw.push(Array.from({length:9*961},(_,k)=>bytes.readDoubleLE((9*961*a+k)*8)));
 const opt={start:Number(nn),angles:Number(aa),levels:Number(ll),emit:q=>console.log(JSON.stringify({
  stage:"actual_torus_fitted_directed_level",nt:q.nt,nu:q.nu,rows:q.checked_rows,paid:q.paid_rows,
  remaining:q.unresolved.length,examples:q.examples.slice(0,2)}))};
 if(!Number.isInteger(opt.start)||opt.start<64||!Number.isInteger(opt.angles)||opt.angles<512||
   (opt.angles&(opt.angles-1))||!Number.isInteger(opt.levels)||opt.levels<1||opt.levels>5)throw Error('actual cover configuration');
 const result=consume(K,P.prefixProvider,data,raw,opt);
 const out={schema:'physical-torus-fixed-g-fitted-directed-cover-v1',target:data.target,
             field:data.fitted_archive,coefficient:data.fitted_coefficient,reference:data.reference_archive,
             kind:data.kind,shape:data.actual.shape,space:data.actual.space,packet:hash(f),donor:data.donor,
             source:hash(fs.readFileSync(__filename)),arch:hash(fs.readFileSync(require.resolve('./3f95_short_toroidal_arch_bounds.cjs'))),
             incoming:hash(fs.readFileSync(require.resolve('./3f95_short_toroidal_incoming_bounds.cjs'))),...result};
 const line=JSON.stringify(out);fs.writeFileSync(output,line+'\n',{flag:'wx'});
 console.log(JSON.stringify({stage:'actual_toroidal_fitted_continuous_cover',field:out.field,target:out.target,
  gram:out.paid_gram_upper,geometry_complete:out.geometry_complete,covered:out.covered_finest_units,total:out.total_finest_units,
  paid_bounds:out.paid_bounds,receipt:hash(fs.readFileSync(output))}));
 if(!out.geometry_complete)process.exitCode=1;
}
function compareFittedAngles(K,fields,L,nt,nu,i){
 const angles=fittedAngles(K,nu),results=[];
 for(const [role,field] of fields)for(const center of [false,true]){
  const start=Date.now(),legacy=fittedSpline(K,field,L,nu,center)(i,nt),middle=Date.now();
  const packed=fittedSpline(K,field,L,nu,center,angles)(i,nt),end=Date.now();
  let compared=0;
  for(let a=0;a<6;a++)for(let axis=0;axis<3;axis++)for(let j=0;j<nu;j++)for(let edge=0;edge<2;edge++){
   const old=legacy[a][axis][j][edge],value=packed[a][axis][j][edge];
   if(!Number.isFinite(old)||!Object.is(old,value))throw Error('Packed fitted interval disagrees: '+[role,center,i,a,axis,j,edge,old,value]);
   compared++;
  }
  results.push({role,center,compared,legacy_ms:middle-start,packed_ms:end-middle});
 }
 return {nt,nu,i,results,legacy_midpoint_enclosures:fields.reduce((n,entry)=>n+2*(1+entry[1].space[1])*nu,0),...angles.counts()};
}
if(typeof module!=="undefined")module.exports={fittedSpline,fittedAngles,compareFittedAngles,consume};
