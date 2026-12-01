'use strict';
const cubic=require('./3f95_short_waist_d2_cubic_marked_gram.cjs');
const gram=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs');
const reference=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
const {up,down,ua}=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
function setup(field,physical,chart,n,panels,goal,markBound=gram.markAllowance){
 const o=cubic.create(field,physical,chart,n,panels),allow=markBound(o,goal);
 const t0=down(7/120),t1=up(13/120),band=reference.lookup(o.ref,4,t0,t1).q;
 let tight=down(goal-allow.extra);
 while(ua(tight,allow.extra)>goal)tight=down(tight);
 if(tight<=0)throw Error('invalid mark budget');
 return {o,goal,tight,allow,band,t0,t1};
}
function check(state,row){
 const {o,tight,goal,allow,band,t0,t1}=state,[j,i,l,r]=row;
 const current=reference.lookup(o.ref,j,l,r).q;
 const shifted=[down(current[0]-allow.shift),up(current[1]+allow.shift)];
 const direct=j===4&&l<=t1&&r>=t0, pulled=shifted[0]<=band[1]&&shifted[1]>=band[0];
 const threshold=direct||pulled?tight:goal;
 const score=cubic.bound(o,j,i,l,r,threshold).score;
 if(!Number.isFinite(score))throw Error('nonfinite signed Rayleigh certificate');
 return {paid:score<=threshold,score,threshold,charged:direct||pulled};
}
module.exports={setup,check};

// This entry binds the predecessor and replacement separately. Both share the four older increments.
if(require.main===module){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const rim=require('./3f95_short_waist_d2_inner_equator_continuation.cjs');
 const point=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs').pointWitness;
 const [dir,out]=process.argv.slice(2);
 if(!out)throw Error('usage: FIELD-DIRECTORY OUTPUT');
 const parentSHA='06cfaff2b4b9ab92cc126ab493b2e04b14272cc6d4162ac81976be8a8b243e78';
 const childSHA='e7c42f27594cbe0fc8d1beafb577294f9b66c03ff2e12ae2d9c9ad9a4ff97ce7';
 const {data,p}=rim.input(dir,'cubic-knots-rim.json',childSHA),old=rim.input(dir,'native-knots-rim.json',parentSHA).p;
 if(p.continued_from!==parentSHA)throw Error('incorrect curvature-knot parent');
 const group=p=>({R:28,M:11,c:p.coefficients,inner_equator_free:true});
 const proof=setup(data.field,[...data.physical,group(p)],data.chart,1536,2048,.08460);
 const witness=point({...proof.o,physical:[...data.physical,group(old)]},4433,.20469652109548486,true);
 const tiled=require('./3f95_short_waist_d2_tiled_meridian_tube.cjs');
 const sources=Object.fromEntries(Object.keys(require.cache).filter(f=>path.basename(f).startsWith('3f95_')).sort().map(f=>[path.basename(f),crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex')]));
 const id={fields:data.tags,child:childSHA,parent:parentSHA,goal:proof.goal,angles:1536,panels:2048,sources};
 const key=crypto.createHash('sha256').update(JSON.stringify(id)).digest('hex');
 const mass=rows=>tiled.mass(rows.map(r=>[...r,[[0,1]]]),2);
 let rows=proof.o.spans.flatMap((ss,j)=>ss.map((v,i)=>[j+3,i,v.a,v.b])),paid=0n,history=[];
 const total=mass(rows);
 if(fs.existsSync(out)){
   const prior=JSON.parse(fs.readFileSync(out));
   if(prior.key!==key||prior.total!==String(total)||prior.witness.lower!==witness.lower)throw Error('different identified field or proof');
   rows=prior.rows;paid=BigInt(prior.paid);history=prior.history;
 }
 if(paid+mass(rows)!==total)throw Error('partial radial partition mismatch');
 while(rows.length&&history.length<18){
   const next=[];let count=0,marked=0;
   for(const row of rows){
     const result=check(proof,row);
     if(result.paid){paid+=mass([row]);count++;marked+=Number(result.charged);continue;}
     const [j,i,l,r]=row,mid=(l+r)/2;
     if(!(mid>l&&mid<r))throw Error('unsplittable radial interval');
     next.push([j,i,l,mid],[j,i,mid,r]);
   }
   if(paid+mass(next)!==total)throw Error('incomplete output partition');
   history.push({tested:rows.length,paid:count,marked,pending:next.length/2});
   rows=next;const upper=rows.length?null:Math.max(proof.goal,up(.000000598751));
   const report={key,id,witness,history,paid:String(paid),total:String(total),rows,upper,
      strict:upper!==null&&upper<witness.lower,mark:proof.allow,markBand:proof.band};
   fs.writeFileSync(out+'.tmp',JSON.stringify(report)+'\n');fs.renameSync(out+'.tmp',out);
   console.log(JSON.stringify({...history.at(-1),upper}));
 }
 if(rows.length)process.exitCode=1;
}
