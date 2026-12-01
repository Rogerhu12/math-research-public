'use strict';
const fs=require('node:fs'),crypto=require('node:crypto');
const solution=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs');
const native=require('./3f95_short_waist_d2_whole_meridian_mark_fit.cjs');
const dig=c=>{const b=Buffer.alloc(8*c.length);c.forEach((x,i)=>b.writeDoubleLE(x,8*i));return crypto.createHash('sha256').update(b).digest('hex');};
if(require.main===module){
 const [dir,expected,markFile,parentFile,out]=process.argv.slice(2);
 if(!out)throw Error('usage: node refine native-dir expected-bare-sha material-chart.json parent-physical.json output.json');
 const f=native.readField(dir,expected),m=JSON.parse(fs.readFileSync(markFile,'utf8')),p=JSON.parse(fs.readFileSync(parentFile,'utf8'));
 if(m.parent!==expected||p.parent!==expected||m.controls!==dig(m.coefficients)||p.material!==m.controls||p.controls!==dig(p.coefficients))throw Error('physical ancestry');
 const c={c:m.coefficients,Q:m.chart_length};
 const low=solution.run(f,c,45,75,.573,22,10,5,null,true,true,p);
 const hi=solution.run(f,c,79,124,.327,22,10,3,low.c,true,true,p);
 const checks=[];
 for(const [nr,nu,offset] of [[102,155,.51],[117,192,.118]]){
   checks.push({grid:[nr,nu,offset],parent:solution.run(f,c,nr,nu,offset,22,10,0,null,true,true,p).hist[0],
                child:solution.run(f,c,nr,nu,offset,22,10,0,hi.c,true,true,p).hist[0]});
 }
 const report={parent:expected,material:m.controls,previous:p.controls,controls:dig(hi.c),radial_spans:22,angular_order:10,
   lower_control:dig(low.c),lower_history:low.hist,higher_history:hi.hist,checks,
   source:crypto.createHash('sha256').update(fs.readFileSync(__filename)).digest('hex')};
 fs.writeFileSync(out,JSON.stringify({...report,coefficients:hi.c})+'\n');console.log(JSON.stringify(report));
}
