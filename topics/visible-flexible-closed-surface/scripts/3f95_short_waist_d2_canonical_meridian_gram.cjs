'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const gram=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs');
const cubic=require('./3f95_short_waist_d2_cubic_marked_gram.cjs');
const native=require('./3f95_short_waist_d2_whole_meridian_mark_fit.cjs');
const {up,ua}=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const coefficients=c=>sha(Buffer.from(Float64Array.from(c).buffer));
const band='9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e';
const parent='d15d78277c3980e18f72d28f51fa2220bb3fe9c5b499d6b175a98678ba48dfc2';
const material='f0006a78fe6ce19f148d7635abef44cff50697e294295ed7c1dffc86cd4279f1';
const first='6de70ee5f0ceebfa209c343b6b94de59555401157f38ad51261e62be81ac99a1';
const second='ee6ddef003cdfcc93b7c2321c8f6061ca1d8d9903a0fea25ec7ef77abb7b4c61';
function input(dir) {
 const rd=k=>JSON.parse(fs.readFileSync(path.join(dir,k)));
 const m=rd('new-chart.json'),a=rd('new-physical.json'),b=rd('new-full-gram-fine.json');
 if([m,a,b].some((p,i)=>p.parent!==parent||p.controls!==[material,first,second][i]||coefficients(p.coefficients)!==p.controls)||
   a.material!==material||b.material!==material||b.previous!==first||m.radial!==13||m.angular!==6||
   m.chart_length!==2.282881076306275||a.radial_spans!==30||a.angular_order!==12||b.radial_spans!==24||b.angular_order!==9)
   throw Error('incorrect material or position coefficients');
 const h=rd('canonical-rim/identity.json'),bh=rd('band/identity.json');
 const field=native.readField(path.join(dir,'canonical-rim'),parent);
 const raw=fs.readFileSync(path.join(dir,'band/pva.f64le'));
 const edge=Buffer.from(Float64Array.from(field.charts[2].rows.at(-1).flat(2)).buffer);
 if(h.root_prefix!==band||bh.sha256!==band||sha(raw)!==band||raw.length!==640584||
   !raw.subarray(-edge.length).equals(edge)||h.seam_factors.join('|')!=='25 sqrt(2)/4|625/8|-400/391'||
   h.knots[2].at(-1)!==bh.knots[216])throw Error('incorrect retained band or seam');
 const group=p=>({R:p.radial_spans,M:p.angular_order,c:p.coefficients});
 return {field,tags:[parent,band,material,first,second],chart:{R:13,M:6,c:m.coefficients,length:m.chart_length},physical:[a,b].map(group)};
}
function units(v){
 if(!v)return 0n;
 if(!(v>0&&v<=1))throw Error('invalid meridian endpoint');
 const a=new DataView(new ArrayBuffer(8));a.setFloat64(0,v);const b=a.getBigUint64(0),e=Number(b>>52n)-1023-52+112,h=(b&((1n<<52n)-1n))+(1n<<52n);
 if(e<0&&h%(1n<<BigInt(-e)))throw Error('undercut exact endpoint precision');
 return e>=0?h<<BigInt(e):h>>BigInt(-e);
}
const science=()=>Object.fromEntries([__filename,...Object.keys(require.cache).filter(x=>path.basename(x).startsWith('3f95_'))]
 .map(f=>[path.basename(f),sha(fs.readFileSync(f))]));
function certify(dir,goal,angles,steps,maxLevels,outfile,originalReceipt=null){
 const data=input(dir);
 return certifyInput(data,goal,angles,steps,maxLevels,outfile,originalReceipt,[11901,.19715973003374582]);
}
function certifyInput(dat,goal,angles,steps,maxLevels,outfile,originalReceipt,witnessPoint,replacedGroup=null){
 const o=cubic.create(dat.field,dat.physical,dat.chart,angles,steps),allow=gram.markAllowance(o,goal);
 const origin={...o,physical:o.physical.slice(0,-1)};
 if(replacedGroup){
   if(coefficients(replacedGroup.c)!==replacedGroup.sha||replacedGroup.sha===dat.tags.at(-1))throw Error('different predecessor coefficients');
   origin.physical.push(replacedGroup);
 }
 const witness=gram.pointWitness(origin,witnessPoint[0],witnessPoint[1],true);
 const id={parent,band,material,physical:dat.tags.slice(3),...(replacedGroup?{replaced:replacedGroup.sha}:{}),goal,angles,steps,sources:science()},key=sha(JSON.stringify(id));
 let rows=o.spans.flatMap((spans,j)=>spans.map((z,i)=>[j+3,i,z.a,z.b])),paid=0n,high=0,history=[];
 const width=r=>units(r[3])-units(r[2]),total=rows.reduce((a,r)=>a+width(r),0n);
 if(originalReceipt&&!fs.existsSync(outfile)){
   const raw=fs.readFileSync(originalReceipt),old=JSON.parse(raw);
   if(dat.tags.length!==5||sha(raw)!=='31bf520b38bf6c3527281f2064dff0595806897aadba4335c7182bd62f3ff718'||
     old.key!=='e4994d2a66dad2fbf4ee219ef1916cac2aab50fa7a1e21798ccd75c502a8baca'||
     old.id.parent!==id.parent||old.id.material!==id.material||old.id.band!==id.band||
     old.id.physical.join()!==id.physical.join()||old.id.goal!==id.goal||old.total!==String(total)||
     old.id.steps!==steps||old.id.angles!==angles||old.witness.lower!==witness.lower)
     throw Error('wrong pre-existing directed proof for the earlier leaves');
   rows=old.rows;paid=BigInt(old.paid);high=old.high;history=old.history;
 }
 if(fs.existsSync(outfile)){
   const old=JSON.parse(fs.readFileSync(outfile));
   if(old.key!==key||old.total!==String(total))throw Error('different proof identity');
   rows=old.rows;paid=BigInt(old.paid);high=old.high;history=old.history;
 }
 const write=report=>{fs.writeFileSync(outfile+'.tmp',JSON.stringify(report)+'\n');fs.renameSync(outfile+'.tmp',outfile);};
 if(paid+rows.reduce((a,r)=>a+width(r),0n)!==total)throw Error('incomplete initial partition');
 console.log(JSON.stringify({key,material,physical:dat.tags.slice(3),witness,allowance:allow.extra,goal}));
 for(let level=history.length;level<maxLevels&&rows.length;level++){
   const next=[];let passed=0;
   for(const row of rows){const [j,i,l,r]=row,v=cubic.bound(o,j,i,l,r,goal).score;
     if(!Number.isFinite(v))throw Error('nonfinite score');
     if(v<=goal){high=Math.max(high,v);paid+=width(row);passed++;}else{
       const m=(l+r)*.5;if(!(l<m&&m<r))throw Error('empty bisection');next.push([j,i,l,m],[j,i,m,r]);
     }
   }
   if(paid+next.reduce((a,r)=>a+width(r),0n)!==total)throw Error('radial partition changed');
   history.push({level,tested:rows.length,passed,pending:next.length/2,high,paid:String(paid)});
   rows=next;const upper=rows.length?null:Math.max(up(.000000598751),ua(goal,allow.extra));
   write({key,id,witness,allow,history,high,total:String(total),paid:String(paid),rows,upper,
     strict:upper!==null&&upper<witness.lower});
   console.log(JSON.stringify({...history.at(-1),upper}));
 }
}
if(require.main===module){
 const [dir,goal,n,steps,lev,out,originalReceipt]=process.argv.slice(2);
 if(!out)throw Error('usage: INPUT-DIR GOAL ANGLES ODE-PANELS MAX-LEVELS RECEIPT');
 certify(dir,Number(goal),Number(n),Number(steps),Number(lev),out,originalReceipt);
}
module.exports={input,certify,certifyInput};

