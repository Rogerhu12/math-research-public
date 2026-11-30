'use strict';
// Stream unchanged Bernstein derivative layers by radial span, with a local packed angular bank.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const source=require.resolve('./3f95_short_toroidal_fitted_bounds.cjs'),F=require(source);
function install(K) {
 const original=F.fittedSpline,fields=new WeakMap(),banks=new Map();
 function sourceAt(field) {
  if(fields.has(field))return fields.get(field);
  const cache=new Map(),raw=field.bernstein;
  // The sole map on the outer array builds layers[j] from raw[j], j and L.
  // Preserve this native callback exactly, including the rational enclosure
  // operations. Its source and its common physical length are checked below.
  const bernstein={length:raw.length,map(build){
   return new Proxy(Object.create(null),{get(_,key){
    if(typeof key!=='string'||!/^\d+$/.test(key))throw Error('Unexpected derivative-layer access');
    const j=Number(key);if(!(j>=0&&j<raw.length))throw Error('Unknown physical radial span');
    if(!cache.has(j)){
     cache.set(j,build(raw[j],j));if(cache.size>6)cache.delete(cache.keys().next().value);
    }
    return cache.get(j);
   }});
  }};
  const f=Object.assign({},field,{bernstein});
  fields.set(field,f);return f;
 }
 function bank(nu){
  if(!banks.has(nu)){banks.clear();banks.set(nu,F.fittedAngles(K,nu));}
  return banks.get(nu);
 }
 F.fittedSpline=function(k,field,L,nu,center=false,provided=null){
  if(k!==K||L!==1.4679531693636219)throw Error('Different kernel or physical derivative scale');
  return original(k,sourceAt(field),L,nu,center,provided||bank(nu));
 };
 return original;
}
function compare(K,original,field,nt,nu,i) {
 const bank=F.fittedAngles(K,nu);let count=0;
 for(const center of [true,false]){
  const a=original(K,field,1.4679531693636219,nu,center,bank)(i,nt);
  const b=F.fittedSpline(K,field,1.4679531693636219,nu,center)(i,nt);
  for(let d=0;d<6;d++)for(let ax=0;ax<3;ax++)for(let j=0;j<nu;j++)for(let k=0;k<2;k++){
   if(!Object.is(a[d][ax][j][k],b[d][ax][j][k]))throw Error('Changed directed binary64 endpoint');
   count++;
  }
 }
 return count;
}
if(require.main===module){
 const [mode,mp,fp,work,...extra]=process.argv.slice(2);
 const K=require('./3f95_short_toroidal_arch_bounds.cjs');
 if(sha(fs.readFileSync(source))!=='f875e7572eb136c7df8d7a5d613d45b3f33883f44f7c77a5292e3529c3d3c9f1')throw Error('Unexpected original spline source');
 const old=install(K);
 if(mode==='compare'){
  const m=JSON.parse(fs.readFileSync(fp));const count=[m.actual,m.reference].reduce((v,f)=>v+compare(K,old,f,1280,512,139),0);
  console.log(JSON.stringify({stage:'same_true_spline_endpoints',count,packet:sha(fs.readFileSync(fp)),source:sha(fs.readFileSync(__filename))}));return;
 }
 const file={metric:'frame_gram',geometry:'geometry_rows'}[mode];if(!file)throw Error('Expected compare, metric or geometry');
 const mod=require.resolve('./3f95_short_toroidal_'+file+'.cjs');
 fs.mkdirSync(work,{recursive:true});const report=path.join(work,'compact-execution-identity.json');
 const id=JSON.stringify({schema:'identical-directed-layer-streaming',mode,source:sha(fs.readFileSync(__filename)),
    spline:sha(fs.readFileSync(source)),consumer:sha(fs.readFileSync(mod)),packet:sha(fs.readFileSync(fp)),manifest:sha(fs.readFileSync(mp))})+'\n';
 if(fs.existsSync(report)&&fs.readFileSync(report,'utf8')!==id)throw Error('Resume on a different compact execution');
 fs.writeFileSync(report,id);
 process.argv=[process.argv[0],mod,mp,fp,work,...extra];require(mod);
}
module.exports={install,compare};
