'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const graph=require('./3f95_short_waist_d2_finite_cooriented_positions.cjs');
const input=require('./3f95_short_waist_d2_prefix_closed_production.cjs');
const arch=require('./3f95_short_waist_d2_hermite_positions.cjs');
const P=require('./3f95_short_waist_d2_cooriented_position_fit.cjs');
const ex=require('./3f95_short_waist_d2_cooriented_priced_exchange.cjs');
const gram=require('./3f95_short_waist_d2_cooriented_tangent_metric.cjs');
const tag='736d84bf8cd9d4679b2e3e9ed3578bb2f7092cc30c7fd5e282f2e4b5de34009f';
const bare='eb1ff18fea74ce1119f4d206075c265b37d94b89e521fde164b8ab8188f49b0d';
const delta='48642570606ec2f249983bf58e19a6332f102b28a76ab4550f83f645bd1daff6';
const hash=x=>crypto.createHash('sha256').update(x).digest('hex');
function run(band,root,out) {
 const m=fs.readFileSync(path.join(root,'graph.json')),old=JSON.parse(m);
 if(hash(m)!==tag||old.underlying_table!==bare||old.position_increment!==delta||
    hash(fs.readFileSync(path.join(root,'delta.f64le')))!==delta)throw Error('wrong R448 parent');
 const field=graph.read(root,input.literalBand(band),bare,delta),r=arch.seal(arch.radialField(field));
 const G=graph.datasets(field,r,9),reg=G.grid(28,12,.13,.19);
 const A=G.combined(80,34,.311,.231,192,29,.163),B=G.combined(88,36,.713,.617,224,24,.751);
 const check=G.grid(162,89,.317,.613),hot=G.cut(256,65,.433);
 fs.mkdirSync(out,{recursive:true});let c=reg.cols.map(()=>0);const history=[];
 function recorded(i) {
   const saved=i?graph.candidate(field,r,reg.cols,c,path.join(out,'step-'+i),tag):null;
   const row={accepted:i,entity:saved?.entity||tag,bare:saved?.geometry.underlying_table||bare,
     delta:saved?.geometry.position_increment||delta,hold:P.observe(check,c),cut:P.observe(hot,c),
     cols:c.length,flat:saved?.jacobian||null};
   history.push(row);console.log(JSON.stringify({stage:'expanded-true-position',...row}));
 }
 recorded(0);
 for(let i=1;i<=12;i++){
   const res=ex.solve(A,B,reg,c,1,z=>console.log(JSON.stringify({stage:'real-line-prices',iteration:i,
       trace:z.trace.map(q=>[q.round,q.trust,q.offenders,q.best_raw,q.tiniest])})),gram.inverse);
   if(!res.history.length)break;
   c=res.c;recorded(i);
 }
 fs.writeFileSync(path.join(out,'actual-position-records.json'),JSON.stringify(history)+'\n');
 if(history.length>1){
   const final=fs.readFileSync(path.join(out,'step-'+(history.length-1),'delta.f64le'));
   console.log(JSON.stringify({stage:'final-literal-increment',parent:tag,sha256:hash(final),bytes:final.length,base64:final.toString('base64')}));
 }
}
if(require.main===module)run(...process.argv.slice(2));
module.exports={run};
