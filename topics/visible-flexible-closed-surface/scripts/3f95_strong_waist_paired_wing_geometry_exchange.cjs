'use strict';
const P=require('./3f95_strong_waist_paired_wing_live.cjs'),N=require('./3f95_strong_waist_paired_wing_nonlocal.cjs'),
 G=require('./3f95_strong_waist_paired_wing_gauss.cjs'),D=require('./3f95_strong_waist_paired_wing_cloud_diameter.cjs');
function normalRow(g,it){
 const {t,j,k}=it,o=N.evaluate(N.surface(g.y[t][j]),N.surface(g.y[t][k]));
 const n=g.b[0].length/6,tw=g.time[t],r=new Float64Array(n*3*tw.length);
 for(const [site,derivs] of [[j,o.dp],[k,o.dq]]){
  const b=P.getB(g,site);
  for(let d=0;d<derivs.length;d++)for(let h=0;h<tw.length;h++)for(let f=0;f<n;f++){
   const fac=b[d*n+f]*tw[h];for(let a=0;a<3;a++)r[3*(h*n+f)+a]+=fac*derivs[d][a];}
 }return r;
}
function gaussSite(g,it){
 const r=k=>P.shape(g.y[k][it.j]).kv.map(v=>v.val);
 return G.level(r(0),r(it.k));
}
function geometryContacts(grids,opt={}){
 const all={rolling:[],product:[],gauss:[]},summary={};
 for(const g of grids){
  const a=N.survey(g,6),b=G.stats(g,7);
  for(const it of a.records)all.rolling.push({g,it});
  for(const it of b.rows)all.product.push({g,it});
  for(const it of b.dif)all.gauss.push({g,it});}
 const rows=[],selected={};for(const [kind,list] of Object.entries(all)){
  list.sort((a,b)=>b.it.val-a.it.val);const peak=list[0].it.val;summary[kind]=peak;
  const opts={rolling:[24,.035],product:[18,.015],gauss:[10,.045],...opt},[count,cut]=opts[kind];selected[kind]=[];
  for(const p of list){if(selected[kind].length>=count)break;
   if(selected[kind].some(v=>v.g===p.g&&v.it.k===p.it.k&&v.it.t===p.it.t&&v.it.j===p.it.j))continue;
   selected[kind].push(p);
   const a=kind==='rolling'?normalRow(p.g,p.it):G.physicalRow(p.g,p.it,kind==='product'?'product':'mismatch');
   rows.push({a,b:peak-cut-p.it.val});}
 }
 function accept(){
  for(const [kind,list] of Object.entries(selected))for(const {g,it} of list){
   const q=kind==='rolling'?N.evaluate(N.surface(g.y[it.t][it.j]),N.surface(g.y[it.t][it.k])).mu:
       (kind==='product'?gaussSite(g,it).product:Math.abs(gaussSite(g,it).mismatch));
   if(q>summary[kind]+.0005)return false;}
  return true;
 }
 return {rows,summary,accept};
}
function diameterTest(g,s){
 if(s.material>.1*s.maxRadius+.00015)return true;
 return s.material>.05*D.sampleDiameter(g,6).upper+.00015;
}
module.exports={normalRow,geometryContacts,diameterTest};
