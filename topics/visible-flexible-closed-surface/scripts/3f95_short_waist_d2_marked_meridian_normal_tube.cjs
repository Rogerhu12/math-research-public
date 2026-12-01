'use strict';

// Directed two-angle projection of the actual marked Cartesian waist.
// Fixed angle nodes are only centers. The whole angular cell is enclosed
// by bounding the loss from each sine or cosine separately.
const Size=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs');
const Gram=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs');
const R=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
const {up,down,c,constant,add,neg,sub,mul,div,scale,abs,sum,um,ua,sqrtUp,sqrtLo,zero,one,trig}=Size.interval;
const {physicalControls,native,graph,height,groupsSpectra,intervalDiv,sq,Vdot:dot}=Gram.geometry;
function shell(radius,center){
 if(!(radius>0&&center>0))throw Error('invalid tubular geometry');
 const rad=constant(radius);return {axis:c(center),rad,cap:intervalDiv(one,rad)};
}
const originalShell=shell(.3833,.8625);
const norm=(a)=>a.reduce((s,z)=>add(s,sq(z)),zero);
const cross=(a,b)=>a.map((_,i)=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
const sqrt=a=>[sqrtLo(a[0]),sqrtUp(a[1])];
const mid=a=>(a[0]+a[1])/2;
const lowerAbs=a=>Math.max(0,a[0],-a[1]);
const widen=(a,r)=>add(a,[-r,r]);
const banks=new Map();
function circle(n){
 if(!Number.isSafeInteger(n)||n<16||n%4)throw Error('angular order');
 if(!banks.has(n)){
   if(n<=16384)banks.set(n,trig(2*n));
   else{
     if(n>262144||n%2)throw Error('angular subdivision budget');
     const table=circle(n/2),twoPi=scale(2,constant(Math.PI)),angle=div(twoPi,2*n),h2=mul(angle,angle),
       // 0<h<0.001. An alternating Taylor enclosure at half the previous grid spacing.
       C=add(sub(one,div(h2,2)),[0,div(sq(h2),24)[1]]),
       S=add(sub(angle,div(mul(h2,angle),6)),[0,div(mul(sq(h2),angle),120)[1]]);
     const result=new Array(2*n);
     for(let i=0;i<n;i++){const [x,y]=table[i];result[2*i]=table[i];result[2*i+1]=[sub(mul(x,C),mul(y,S)),add(mul(y,C),mul(x,S))];}
     banks.set(n,result);
   }
 }
 return banks.get(n);
}
function sampledGrid(n,ids) {
 if(!ids.length)throw Error('empty angular selection');
 const nodes=circle(n),m=ids.length,cs=[],sn=[],es=[],ec=[],h=up(up(Math.PI)/n);let err=0;
 for(let k=0;k<=40;k++){
  const kh=um(k,h),quad=um(.5,um(kh,kh)),c0=new Float64Array(m),s0=new Float64Array(m),
   ce=new Float64Array(m),se=new Float64Array(m);
  for(let j=0;j<m;j++){const index=ids[j];if(index<0||index>=n/2)throw Error('angular cell outside half circle');
    const z=nodes[(k*(2*index+1))%(2*n)];c0[j]=mid(z[0]);s0[j]=mid(z[1]);
    ce[j]=ua(um(abs(z[1]),kh),quad);se[j]=ua(um(abs(z[0]),kh),quad);
    err=Math.max(err,up(z[0][1]-z[0][0]),up(z[1][1]-z[1][0]));}
  cs.push(c0);sn.push(s0);ec.push(ce);es.push(se);
 }
 return {n,m,cs,sn,err,spread:{sn:es,cs:ec}};
}
function six(o,j,i,l,r,T){
 const z=R.lookup(o.ref,j,l,r),s=o.spans[j-3][i],A=native(s.p,s.h,s.a,l,r,T),G=graph(j,[l,r]),
       p=groupsSpectra(o.physical,z,T,false);
 return assemble(z,G,A,p,T,j,l,r);
}
function assemble(z,G,A,p,T,j,l,r){
 // A closed angular column can contain a stationary mark at some phase.
 const marked=j===4&&l<up(13/120)&&r>down(7/120);
 const pad=1+2**-44,amp=up(1e-7*pad),gr=up(2e-7/.003*(4/3+6*5**5/6**6)*pad),
      hh=up(2e-7/.003**2*(20/9+38*5**5/6**6+60*16/729)*pad);
 const mark=[amp,up(.12*gr*pad),up(1.013*gr*pad),up(.12**2*hh*pad),
      up(.12*(1.013*hh+gr)*pad),up((1.013**2*hh+1.013*gr)*pad)];
 return Array.from({length:T.m},(_,k)=>{const co=height(A,G,k,true).map((a,idx)=>[
  add(a[0],p[idx][0][k]),add(a[1],mul(z.w,p[idx][1][k])),add(a[2],p[idx][2][k]),
  sum(a[3],mul(sq(z.w),p[idx][3][k]),mul(z.wt,p[idx][1][k])),add(a[4],mul(z.w,p[idx][4][k])),add(a[5],p[idx][5][k])]);
  if(marked)co[2]=co[2].map((z,h)=>widen(z,mark[h]));
  return [0,1,2,3,4,5].map(d=>co.map(a=>a[d]));
 });
}
function shapeGate(x,mode,geometry=originalShell){
 const {axis,rad,cap}=geometry;
 const [p,v,u,a,b,d]=x,w=cross(v,u).map(neg),norm2=norm(w),area=sqrt(norm2);
 const rho=sqrt(norm(p.slice(0,2))),ray=Math.max(lowerAbs(p[2]),sub(axis,rho)[0]);
 if(area[0]<=0||rho[0]<=0)return {k:-1,normal:-1,rad:rho[0],ray};
 const n=w.map(z=>intervalDiv(z,area)),pn=dot(p,n),dn=dot(p.slice(0,2),n.slice(0,2)),n2=norm(n.slice(0,2));
 const C=sub(pn,intervalDiv(mul(axis,dn),rho));
 if(mode==='embedding')return {k:1,normal:C[0],rad:rho[0],ray};
 const rlo=sub(rho,rad),J=sub(mul(p[0],n[1]),mul(p[1],n[0]));
 let support=-1;
 if(rlo[0]>0){
   const loss=intervalDiv(mul(axis,sq(J)),mul(sq(rlo),rlo));
   const left=sub(C,rad)[0],right=down(C[0]-um(rad[1],Math.max(0,up(loss[1]-1))));
   support=Math.min(left,right);
   if(support<=0&&left>0){let better=left;
      for(let i=0;i<32;i++){const s=[down(i*rad[0]/32),up((i+1)*rad[1]/32)],
       rho2=sqrt(norm(p.slice(0,2).map((v,i)=>add(v,mul(s,n[i])))));
       if(rho2[0]<=0){better=-1;break;}
       better=Math.min(better,sub(add(pn,s),intervalDiv(mul(axis,add(dn,mul(s,n2))),rho2))[0]);}
      support=Math.max(support,better);}
 }
 const e=norm(v),f=dot(v,u),g=norm(u),vm=v.map(mid),umid=u.map(mid),vec=(x,y)=>x.reduce((s,t,i)=>s+t*y[i],0);
 const ev=vec(vm,vm),fv=vec(vm,umid),gv=vec(umid,umid),det=ev*gv-fv*fv;
 const II=[a,b,d].map(acc=>{const raw=dot(n,acc),av=vec(acc.map(mid),vm),au=vec(acc.map(mid),umid);
    const c1=det>1e-16?(gv*av-fv*au)/det:0,c2=det>1e-16?(ev*au-fv*av)/det:0;
    const next=dot(n,acc.map((z,j)=>sub(sub(z,scale(c1,v[j])),scale(c2,u[j]))));
    const out=[Math.max(raw[0],next[0]),Math.min(raw[1],next[1])];
    if(out[0]>out[1])throw Error('disjoint second form enclosures');return out;});
 let kmin=Infinity;
 for(const s of [-1,1]){
    const A=add(mul(cap,e),scale(s,II[0])),B=add(mul(cap,f),scale(s,II[1])),D=add(mul(cap,g),scale(s,II[2]));
    let val=Math.min(Math.max(A[0],D[0]),sub(mul(A,D),sq(B))[0]);
    if(val<=0){const arg=.5*Math.atan2(2*mid(B),mid(A)-mid(D)),a=c(Math.cos(arg)),b=c(Math.sin(arg)),cs=mul(a,b),c2=sq(a),s2=sq(b);
      if(add(c2,s2)[0]<=0)throw Error('singular rotation');
      const ab=scale(2,mul(cs,B)),aa=sum(mul(c2,A),ab,mul(s2,D)),dd=sum(mul(s2,A),neg(ab),mul(c2,D)),
            off=add(mul(cs,sub(D,A)),mul(sub(c2,s2),B));
      val=Math.max(val,Math.min(Math.max(aa[0],dd[0]),sub(mul(aa,dd),sq(off))[0]));}
    const scaled=add(mul(sq(cap),norm2),sub(mul(II[0],II[2]),sq(II[1]))),
     mixed=sub(add(mul(II[0],g),mul(II[2],e)),scale(2,mul(II[1],f)));
    val=Math.max(val,Math.min(Math.max(A[0],D[0]),add(scaled,scale(s,mul(cap,mixed)))[0]));
    kmin=Math.min(kmin,val);
 }
 return {k:kmin,normal:support,rad:rlo[0],ray};
}
function setup(field,physical,steps,correlated=false){
 const arcs=R.table(field.charts[2].knots.at(-1),steps,correlated),charts=Size.interval.normalized(field);
 return {physical,ref:arcs,spans:charts.map(z=>z.rows.slice(1).map((r,i)=>{
    const a=z.knots[i],b=z.knots[i+1],h=sub(c(b),c(a));return {a,b,h,p:physicalControls(z.rows[i],r,h)};}))};
}
module.exports={setup,sampledGrid,six,shapeGate,assemble,shell};

function units(x){
 if(x===0)return 0n;const v=new DataView(new ArrayBuffer(8));v.setFloat64(0,x);const b=v.getBigUint64(0),
 exp=Number(b>>52n)-1023-52+112,m=(b&((1n<<52n)-1n))+(1n<<52n);
 if(x<0||!Number.isFinite(x)||(exp<0&&m%(1n<<BigInt(-exp))))throw Error('non-dyadic or invalid partition');
 return exp>=0?m<<BigInt(exp):m>>BigInt(-exp);
}
function input(dir){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),sha=b=>crypto.createHash('sha256').update(b).digest('hex'),
 raw=fs.readFileSync(path.join(dir,'native','pva.f64le')),retained=fs.readFileSync(path.join(dir,'band','pva.f64le')),rd=x=>JSON.parse(fs.readFileSync(path.join(dir,x),'utf8')),
 tags=['221df1fa71782a592bcbf515396bbebc73beb8f502bac02b467d4b604b99df91','9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e',
 '30c4e1a54538057bc77cd0623360c052d37df0e40894151fb4fa2002c2c58e77','2f5019365443595fcc94b39d54247860528f9279568994a66b450bd720de6990','e296e81fe300396f76d26549b77dd9f70bf29fa3a6d76daafd8299c5d5de42f5'],
 desc=rd('native/identity.json'),bd=rd('band/identity.json'),mark=rd('chart.json'),a=rd('first.json'),b=rd('last.json');
 let n=0;const field={charts:desc.knots.map((knots,j)=>({j:j+3,knots,rows:knots.map(t=>[0,1,2].map(()=>[0,1,2].map(()=>Array.from({length:41},()=>{let v=raw.readDoubleLE(n);n+=8;return v;}))))}))};
 const ctrl=q=>{const c=Buffer.alloc(q.length*8);q.forEach((x,i)=>c.writeDoubleLE(x,8*i));return sha(c);};
 if(raw.length!==528408||retained.length!==640584||sha(raw)!==tags[0]||sha(retained)!==tags[1]||
   !retained.subarray(-2952).equals(raw.subarray(-2952))||desc.sha256!==tags[0]||desc.root_prefix!==tags[1]||bd.sha256!==tags[1]||
   desc.knots.some((k,j)=>k.length!==(j===1?49:65))||desc.knots[2].at(-1)!==bd.knots.at(-1)||bd.panels!==216||
   ['25 sqrt(2)/4','625/8','-400/391'].some((x,j)=>x!==desc.seam_factors[j])||
   [mark,a,b].some((x,j)=>x.parent!==tags[0]||x.controls!==tags[j+2]||ctrl(x.coefficients)!==tags[j+2])||
   mark.chart_length!==2.282881076306275||a.material!==tags[2]||b.material!==tags[2]||b.previous!==tags[3]||
   a.radial_spans!==14||b.radial_spans!==22||a.angular_order!==7||b.angular_order!==10)throw Error('incorrect closed waist');
 return {field,physical:[a,b].map(x=>({c:x.coefficients,R:x.radial_spans,M:x.angular_order})),tags};
}
function run(dir,mode,nbase,maxLevels,steps,outDir){
 return runVerified(input(dir),mode,nbase,maxLevels,steps,outDir);
}
function runVerified(id,mode,nbase,maxLevels,steps,outDir,resume=false){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 if(!['embedding','tube'].includes(mode)||!Number.isSafeInteger(nbase)||nbase%4||nbase<64||!Number.isSafeInteger(maxLevels)||maxLevels<1)throw Error('invalid geometry settings');
 const history=[],fields=id.tags,source=crypto.createHash('sha256').update(fs.readFileSync(__filename)).digest('hex');
 const modules=['3f95_short_waist_d2_marked_meridian_complete_gram.cjs','3f95_short_waist_d2_complete_meridian_reference.cjs','3f95_short_waist_d2_marked_meridian_size_and_material.cjs','3f95_short_waist_r433_opening_volterra.cjs'].map(f=>crypto.createHash('sha256').update(fs.readFileSync(path.join(__dirname,f))).digest('hex'));
 let o=setup(id.field,id.physical,steps),n=nbase,numerator=0n,rows=o.spans.flatMap((sp,j)=>sp.map((z,i)=>({j:j+3,i,l:z.a,r:z.b,ids:null})));
 const total=rows.reduce((s,x)=>s+units(x.r)-units(x.l),0n),bounds={k:Infinity,normal:Infinity,rad:Infinity,ray:Infinity};
 fs.mkdirSync(outDir,{recursive:true});
 const latest=path.join(outDir,mode+'-latest.json');
 if(resume&&fs.existsSync(latest)){
   const old=JSON.parse(fs.readFileSync(latest,'utf8'));
   const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
   if(old.source!==source||!same(old.modules,modules)||!same(old.fields,fields)||old.steps!==steps||old.nbase!==nbase||
     old.mode!==mode||!old.history.length)throw Error('different normal-tube receipt');
   history.push(...old.history);
   const last=history.at(-1),repeat=mode==='tube'&&last.angles===16384&&history.filter(h=>h.angles===16384).length===1;
   n=last.angles*(repeat?1:2);numerator=BigInt(last.paid_numerator)*(repeat?1n:2n);
   Object.assign(bounds,last.paid_bounds);rows=old.remaining;
   if(mode==='tube'&&history.some(h=>h.angles===16384))o=setup(id.field,id.physical,steps,true);
   const mass=rows.reduce((s,r)=>s+(units(r.r)-units(r.l))*BigInt(r.ids.length),0n);
   if(numerator+mass!==total*BigInt(n/2))throw Error('previous angular partition does not close');
 }
 for(let lev=history.length;lev<maxLevels&&rows.length;lev++){
  const repeat=mode==='tube'&&n===16384&&!o.ref.correlated;
  const next=[],whole=Array.from({length:n/2},(_,i)=>i),workGrid=lev===0?sampledGrid(n,whole):null,counts={k:0,normal:0,rad:0,ray:0};
  let paid=0,remain=0,areas=0n;
  for(const {j,i,l,r,ids} of rows){
    const indices=ids||whole,T=ids?sampledGrid(n,ids):workGrid,sets=six(o,j,i,l,r,T),bad=[];
    for(let a=0;a<sets.length;a++){
      const gates=shapeGate(sets[a],mode),ok=Object.values(gates).every(z=>Number.isFinite(z)&&z>0);
      if(ok){paid++;for(const key of Object.keys(bounds))bounds[key]=Math.min(bounds[key],gates[key]);}
      else{bad.push(indices[a]);for(const key of Object.keys(counts))if(!(gates[key]>0))counts[key]++;}
    }
    const w=units(r)-units(l);numerator+=w*BigInt(indices.length-bad.length);areas+=w*BigInt(bad.length);
    remain+=bad.length;
    if(bad.length && repeat){next.push({j,i,l,r,ids:bad});}
    else if(bad.length){const m=(l+r)*.5,child=bad.flatMap(k=>[2*k,2*k+1]);
     if(!(l<m&&m<r))throw Error('failed interval subdivision');next.push({j,i,l,r:m,ids:child},{j,i,l:m,r,ids:child});}
  }
  if(numerator+areas!==total*BigInt(n/2))throw Error('missing material cells');
  const row={level:lev,angles:n,radial_rows:rows.length,paid,remaining:remain,unpaid_gates:counts,paid_bounds:{...bounds},
    paid_numerator:String(numerator),angular_denominator:n/2,radial_denominator:'2^112'};
  history.push(row);console.log(JSON.stringify(row));
  fs.writeFileSync(latest+'.tmp',JSON.stringify({mode,source,modules,fields,history,remaining:next,steps,nbase})+'\n');fs.renameSync(latest+'.tmp',latest);
  if(repeat){o=setup(id.field,id.physical,steps,true);}else{n*=2;numerator*=2n;}
  rows=next;
 }
 const end={mode,complete:!rows.length,radius:.3833,fields,source,modules,history,normalization:'length*angularfraction',radial_width_2m112:String(total)};
 fs.writeFileSync(path.join(outDir,mode+'-final.json'),JSON.stringify(end)+'\n');return end;
}
module.exports.run=run;
module.exports.runVerified=runVerified;
if(require.main===module){
 const [dir,mode,nbase='128',levels='10',steps='8192',out]=process.argv.slice(2);
 if(!out)throw Error('usage: node normal_tube.cjs field-root embedding|tube angles levels reference-panels output-dir');
 const r=run(dir,mode,Number(nbase),Number(levels),Number(steps),out);
 console.log(JSON.stringify({mode:r.mode,complete:r.complete,bounds:r.history.at(-1).paid_bounds,fields:r.fields}));
 if(!r.complete)process.exitCode=1;
}
