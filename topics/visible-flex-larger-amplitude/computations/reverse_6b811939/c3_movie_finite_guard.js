'use strict';
// Guard the published programs at their actual Cartesian evaluations. A trial
// which loses rank has infinite loss. A singular accepted state is an error.
function guard(n,s){
 const rep=(a,b)=>{if(!s.includes(a))throw Error('finite guard source mismatch '+n+' '+a);s=s.replace(a,b);};
 if(n==='c3_selected_geometry'){
  rep('let j=0;j<=Q/2;j++){const u=geometry(r,j,V),b=r.a[j].bin;','let j=0;j<=Q/2;j++){const u=geometry(r,j,V),b=r.a[j].bin;const df=u.I[3];if(!(u.d>0&&df>0)||![u.d,df,u.ga,...u.kap,...u.lambda].every(Number.isFinite)){if(linear)throw Error("singular active world");return {rows:[],loss:Infinity,max:[Infinity,Infinity,Infinity],D:Infinity,C:Infinity,CD:Infinity};} minWorldDet=Math.min(minWorldDet,u.d);minGDet=Math.min(minGDet,df);');
  rep('const rows=[],all=cap.slice()','let minWorldDet=Infinity,minGDet=Infinity;const rows=[],all=cap.slice()');
  rep('return {rows,loss,max,where,D:box.D','return {rows,loss,max,where,minWorldDet,minGDet,D:box.D');
 }
 if(n==='c3_dynamic_whole_movie'){
  rep('let strainRate=0,rateAt=null','let minWorldDet=Infinity,minGDet=Infinity,strainRate=0,rateAt=null');
  rep('const et=2*dot(U,dsvel)','if(!(det>0&&det0>0)||![det,det0,err,K0,gg,cv].every(Number.isFinite))throw Error("invalid full Cartesian two-jet at "+[t,r.s,j]);minWorldDet=Math.min(minWorldDet,det);minGDet=Math.min(minGDet,det0);const et=2*dot(U,dsvel)');
  rep('if(rateNorm>strainRate)','if(!Number.isFinite(rateNorm))throw Error("nonfinite strain rate");if(rateNorm>strainRate)');
  rep('times.push({t,shift,strainRate','times.push({t,shift,minWorldDet,minGDet,strainRate');
  rep('const D0=times[0].D','if(times.some(t=>![t.C,t.D,t.gram,t.gauss,t.strainRate,t.supportForD0.sampleSupport,t.minWorldDet,t.minGDet].every(Number.isFinite)))throw Error("invalid combined cap/shoulder evaluation");const D0=times[0].D');
 }
 if(n==='threefold_receiver_north'){
  const tag='G=Math.max(G,Math.abs((a+c-2)/2)';// The polar point itself is handled in regular coordinates by the parent.
  rep(tag,'if(!(det>0)||![det,L,M,P].every(Number.isFinite))throw Error("polar Cartesian frame nonfinite at "+[i,q]);'+tag);
 }
 return s;
}
module.exports={guard};if(require.main===module){
 const fs=require('fs'),path=require('path'),file=process.argv[2],dir=process.argv[3],args=process.argv.slice(4),cache=new Map();
 const read=n=>guard(n,fs.readFileSync(path.join(__dirname,n+'.js'),'utf8'));
 function local(k){if(!k.startsWith('./'))return require(k);const n=k.slice(2).replace(/\.js$/,'');if(cache.has(n))return cache.get(n);const m={exports:{}};cache.set(n,m.exports);new Function('module','require','process','__dirname','__filename',read(n))(m,local,{argv:[]},__dirname,path.join(__dirname,n+'.js'));cache.set(n,m.exports);return m.exports;}
 const get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),w=local('./'+file);
 if(file==='c3_common_source_audit'||file==='c3_travel_world_audit'){console.log(JSON.stringify(w.run(get,read,{...local('./c3_dynamic_shoulder_case').fine,cloudRings:83,times:16})));}else if(file==='c3_common_source_shape'||file==='c3_travel_family'){const r=w.solve(get,read),out=file==='c3_common_source_shape'?'coupled':'travel';fs.writeFileSync(path.join(dir,out+'.json.part'),JSON.stringify(r)+'\n');fs.renameSync(path.join(dir,out+'.json.part'),path.join(dir,out+'.json'));console.log(JSON.stringify({...r,z:undefined}));}else throw Error('unsupported guarded entry');
}
