'use strict';
const Size=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs');
const G=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs').geometry;
const T=require('./3f95_short_waist_d2_marked_meridian_normal_tube.cjs');
const Sparse=require('./3f95_short_waist_d2_sparse_normal_rows.cjs');
const Bernstein=require('./3f95_short_waist_d2_temporal_curvature_bernstein.cjs');
const I=Size.interval;
const dot=(p,q)=>p.reduce((a,x,i)=>I.add(a,I.mul(x,q[i])),I.zero);
const cross=(v,u)=>v.map((_,i)=>I.sub(I.mul(v[(i+1)%3],u[(i+2)%3]),I.mul(v[(i+2)%3],u[(i+1)%3])));
const norm=p=>p.reduce((s,x)=>I.add(s,G.sq(x)),I.zero);
const sqrt=z=>[I.sqrtLo(z[0]),I.sqrtUp(z[1])];
const hull=(x,y)=>x.map((v,i)=>v.map((s,j)=>I.hull(s,y[i][j])));
const minimum=(a,b)=>Object.fromEntries(Object.keys(a).map(k=>[k,Math.min(a[k],b[k])]));
function fullLineSupport(x,shell){
 const [p,v,u]=x,w=cross(u,v),area=sqrt(norm(w));if(area[0]<=0)return -Infinity;
 const n=w.map(z=>G.intervalDiv(z,area)),pn=dot(p,n),dn=dot(p.slice(0,2),n.slice(0,2)),n2=norm(n.slice(0,2));
 let lower=Infinity;
 for(let j=-8;j<8;j++){
  const a=I.scale(j/8,shell.rad),b=I.scale((j+1)/8,shell.rad),s=[a[0],b[1]];
  const rho=sqrt(norm(p.slice(0,2).map((z,i)=>I.add(z,I.mul(s,n[i])))));
  if(rho[0]<=0)return -Infinity;
  lower=Math.min(lower,I.sub(I.add(pn,s),I.mul(shell.axis,G.intervalDiv(I.add(dn,I.mul(s,n2)),rho)))[0]);
 }
 return lower;
}
function section(first,last,r,axis,outer,depth){
 const s=T.shell(r,axis),x=hull(first,last),g=Sparse.shapeGate(x,'tube',s,r);
 const rho=sqrt(norm(x[0].slice(0,2)));
 g.rad=I.sub(rho,s.rad)[0];
 if(outer)g.ray=Math.min(x[1][2][0],I.sub(rho,s.axis)[0]);
 if(g.k<=0)g.k=Math.max(g.k,Bernstein.bound(first,last,r));
 if(g.normal<=0)g.normal=Math.max(g.normal,fullLineSupport(x,s));
 if(depth<=0||Object.values(g).every(v=>v>0))return g;
 const m=Bernstein.split(first,last);
 const children=minimum(section(first,m,r,axis,outer,depth-1),section(m,last,r,axis,outer,depth-1));
 return Object.fromEntries(Object.keys(g).map(k=>[k,Math.max(g[k],children[k])]));
}
function run(dir,fieldFile,out,radius,panels,budget,levels,timeCuts){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const P=require('./3f95_short_waist_d2_independent_phase_positions.cjs');
 const N=require('./3f95_short_waist_d2_ninth_closed_positions.cjs'),Tiles=require('./3f95_short_waist_d2_tiled_meridian_tube.cjs');
 const axis=.8625,raw=fs.readFileSync(fieldFile),g=JSON.parse(raw),d=N.input(dir).child;
 P.validate(g);if(g.sha!=='9b4b9f4598111ea926595237eb8dfba1568c75bc85faee5353de68fb8aba2a08'||g.controls.length!==3||g.R!==40||g.M!==11||
   g.origin!==d.tags.at(-1)||g.native!==d.tags[0]||g.band!==d.tags[1]||JSON.stringify(g.spatial)!==JSON.stringify(d.tags))throw Error('different physical field');
 if(!(radius>0&&radius<1&&Number.isSafeInteger(panels)&&panels>=64&&Number.isSafeInteger(budget)&&budget>0&&Number.isSafeInteger(levels)&&levels>0&&
   Number.isInteger(timeCuts)&&timeCuts>=0&&timeCuts<=6))throw Error('invalid proof configuration');
 const hash=b=>crypto.createHash('sha256').update(b).digest('hex'),sources=Object.fromEntries(Object.keys(require.cache)
   .filter(k=>path.basename(k).startsWith('3f95_')).sort().map(k=>[path.basename(k),hash(fs.readFileSync(k))]));
 const taylorArc=Number(process.env.R395_TAYLOR_ARC??0),taylorEndpoint=Number(process.env.R395_TAYLOR_MERIDIAN??0);
 if(taylorArc&&taylorEndpoint)throw Error('choose one reference preload');
 if(taylorArc||taylorEndpoint){const kernel='3f95_short_waist_d2_equator_metric_taylor.cjs';sources[kernel]=hash(fs.readFileSync(path.join(__dirname,kernel)));}
 const identity={fields:d.tags,manifest:hash(raw),controls:g.sha,nodes:g.ids,material:N.id(d.chart.c),sources,panels,radius,axis,timeCuts,taylorArc,taylorEndpoint};
 const key=hash(JSON.stringify(identity)),rows=d.field.charts.flatMap((ch,j)=>ch.knots.slice(1).map((b,i)=>[j+3,i,ch.knots[i],b,[[0,64]]]));
 let state={key,identity,rows,alwaysDouble:true,progress:null,history:[{level:-1,angles:64,paid_numerator:'0',paid_bounds:{k:Infinity,normal:Infinity,rad:Infinity,ray:Infinity}}]};
 if(fs.existsSync(out)){state=JSON.parse(fs.readFileSync(out));if(state.key!==key)throw Error('different tube proof tree');}
 const groups=g.controls.map(c=>({R:g.R,M:g.M,c,inner_equator_free:true}));
 let done=0;while(state.rows.length&&done<levels){
  const shared=Sparse.setup(d.field,d.physical,panels,state.rows,true),states=groups.map(z=>({...shared,physical:[...d.physical,z]}));
  const science={sampledGrid:Sparse.sampledGrid,six(o,j,i,l,r,grid){
     const a=states.map(z=>Sparse.six(z,j,i,l,r,grid)),outer=j===5&&l>=d.cut;
     return a[0].map((_,k)=>[a[0][k],a[1][k],a[2][k],outer]);
   },shapeGate([a,b,c,outer]){return minimum(section(a,b,radius,axis,outer,timeCuts),section(b,c,radius,axis,outer,timeCuts));}};
  const old=state.history.length;state=Tiles.step(shared,state,row=>console.log(JSON.stringify(row)),12,budget,science);
  fs.writeFileSync(out+'.tmp',JSON.stringify(state)+'\n');fs.renameSync(out+'.tmp',out);
  if(state.history.length>old)done++;
  else {console.log(JSON.stringify({cursor:state.progress.cursor,rows:state.rows.length,angle:state.progress.n}));break;}
 }
 return {complete:state.rows.length===0,identity,history:state.history};
}
module.exports={hull,fullLineSupport,section,run};
if(require.main===module){
 const [dir,g,out,r,p='1024',b='32',l='1',t='2']=process.argv.slice(2);
 if(!g||!out||!r)throw Error('usage: FIELD-DIR TEMPORAL.json STATE.json RADIUS [PANELS ROWS LEVELS TIME-CUTS]');
 const report=run(dir,g,out,Number(r),Number(p),Number(b),Number(l),Number(t));console.log(JSON.stringify({complete:report.complete,controls:report.identity.controls,level:report.history.at(-1).level}));
}
