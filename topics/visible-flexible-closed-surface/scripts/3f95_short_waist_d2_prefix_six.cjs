'use strict';

const patch=require('./3f95_short_waist_d2_full_complement.cjs');
const positions=require('./3f95_short_waist_d2_closed_position_steps.cjs');
const driver=require('./3f95_short_waist_d2_fixed_prefix_positions.cjs');
const prefix=require('./3f95_root_material_margin_d2_prefix.cjs');
const original=require('./3f95_r262_d2_planar_band_field.cjs');
const observer=require('./3f95_r262_d2_planar_band_observe.cjs');

const order=40, count=96;
const basis=Array.from({length:order+1},(_,k)=>Array.from({length:count},(_,i)=>{
  const a=2*Math.PI*k*i/count, w=(k===0?1:2)/count;
  return [w*Math.cos(a),w*Math.sin(a)];
}));

// The first three original charts are the upper half. The closed
// complementary meridian runs through the lower half first.
function coordinate(j,t) {
 if(!Number.isInteger(j)||j<0||j>5||!(t>=0&&t<=1))throw Error('invalid R395 material chart');
 const flat=j===1||j===4,outer=j===0||j===5;
 const vt=flat?(j===1?-.12:.12):(j===2||j===5?1:-1);
 const v=flat?(j===1?1.12-.12*t:1+.12*t):(vt===1?t:1-t);
 return {j,t,v,vt,internal:5-j,flat,outer,side:outer||flat?1:-1,plane:j<3?1:-1};
}

function clippedRow(body,v) {
 // Select the existing interval. The requested array is already truncated
 // to its last accepted original knot.
 let lo=0,hi=body.panels;
 while(hi-lo>1){const mid=(lo+hi)>>1;if(body.knots[mid]>=v)lo=mid;else hi=mid;}
 const d=(v-body.knots[lo])/(body.knots[lo+1]-body.knots[lo]);
 return Array.from({length:3},(_,a)=>Array.from({length:3},(_,axis)=>
   original.spectrum(body,lo,d,axis,a)));
}

// For each query the result has [t derivative 0,1,2][world axis][mode].
// X and Z are cosine series and Y is a sine series in u-h, before R_h.
function tables(body,c,queries,mode=4,radial=12) {
 if(body.panels!==216 || body.rows.length!==217)throw Error('216-piece prefix required');
 const desc=queries.map(([j,t])=>coordinate(j,t));
 const rs=Array.from({length:6},()=>new Set());
 const cut=body.knots.at(-1);
 for(const q of desc)if(!q.outer||q.v<cut)rs[q.internal].add(q.v);
 const selected=rs.map(v=>[...v]);
 const opts={...driver.section(body),angles:count,junctions:2,flatSamples:2,offset:0,chartRadii:selected};
 const pack=patch.full(opts);
 const cols=positions.prepare({S:1,tables:[]},mode,radial,24).cols;
 if(c.length!==cols.length)throw Error('incorrect position coefficient count');
 // Evaluate the physical added tensor in the same finite angular frame as
 // the original solver. Static material markers are added after rotation.
 const cached=Array.from({length:6},()=>new Map());
 for(const row of pack.tables) {
   if(!rs[row.chart].has(row.v)||cached[row.chart].has(row.v))continue;
   const sites=positions.prepare({S:pack.S,tables:[row]},mode,radial,count,0).data;
   const pv=Array.from({length:count},(_,i)=>{
     const s=sites[i],v=[s.P.slice(),s.V.slice(),s.Pss.slice()];
     for(let a=0;a<c.length;a++)if(c[a]!==0){
       for(let d=0;d<3;d++)for(let axis=0;axis<3;axis++)
         v[d][axis]+=c[a]*s.B[a][d]*s.A[a][0][axis];
     }
     return v;
   });
   const field=Array.from({length:3},(_,a)=>Array.from({length:3},(_,axis)=>
    basis.map(row=>{let s=0;for(let i=0;i<count;i++)s+=pv[i][a][axis]*row[i][axis===1?1:0];return s;})));
   cached[row.chart].set(row.v,{field,sgn:row.sgn});
 }
 return desc.map(q=>{
   if(q.outer&&q.v>=cut){
     const raw=clippedRow(body,q.v);
     return raw.map((row,d)=>row.map(arr=>arr.map((x,k)=>
       x*q.vt**d*(q.j===0?(k%2?1:-1):1))));
   }
   const z=cached[q.internal].get(q.v),g=patch.ring(q.side,q.v,q.plane,q.flat);
   const st=z.sgn*g.w*q.vt,stt=z.sgn*g.wv*q.vt*q.vt;
   const raw=z.field;
   return [raw[0],raw[1].map(a=>a.map(x=>st*x)),
    raw[2].map((a,axis)=>a.map((x,k)=>st*st*x+stt*raw[1][axis][k]))];
 });
}

function addMark(j,t,u,out) {
 if(j!==1&&j!==4)return;
 const {v:r,vt:dr}=coordinate(j,t),rad=.003**2;
 const marks=j===1?[[0,1],[2*Math.PI/3,2],[4*Math.PI/3,3]]:[[0,4]];
 for(const [anchor,rank] of marks){
   const ca=Math.cos(u-anchor),sa=Math.sin(u-anchor);
   const q=((r-1.01*ca)**2+(1.01*sa)**2)/rad;
   if(!(q>0&&q<1))continue;
   const w=1-q,g=1+rank/12,amp=1e-7,z=amp*q**g*w**6;
   const p=amp*q**(g-1)*w**5*(g*w-6*q);
   const pp=amp*q**(g-2)*w**4*(g*(g-1)*w*w-12*g*q*w+30*q*q);
   const qt=2*dr*(r-1.01*ca)/rad,qu=2*1.01*r*sa/rad;
   const jets=[z,p*qt,p*qu,pp*qt*qt+p*2*dr*dr/rad,
    pp*qt*qu+p*2*1.01*dr*sa/rad,pp*qu*qu+p*2*1.01*r*ca/rad];
   for(let a=0;a<6;a++)out[a][2]+=jets[a];
 }
}

// Returns P,P_t,P_u,P_tt,P_tu,P_uu in fixed world coordinates. h is the
// original physical phase, from 0 to pi/2. u is the material angle.
function six(row,j,t,u,h,mark=true) {
 const x=u-h,co=Math.cos(h),si=Math.sin(h);
 const out=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]].map(([d,b])=>{
   const v=[0,0,0];
   for(let k=0;k<=order;k++){
     const theta=k*x+b*Math.PI/2, s=k**b;
     const C=s*Math.cos(theta),S=s*Math.sin(theta);
     v[0]+=row[d][0][k]*C;v[1]+=row[d][1][k]*S;v[2]+=row[d][2][k]*C;
   }
   return [co*v[0]-si*v[1],si*v[0]+co*v[1],v[2]];
 });
 if(mark)addMark(j,t,u,out);
 return out;
}

if(require.main===module){
 const fs=require('node:fs'),crypto=require('node:crypto');
 const [mode,field,request,output]=process.argv.slice(2);
 if(!['--table','--batch'].includes(mode)||!output)throw Error('usage: --table|--batch field.f64le queries.json result.bin');
 const raw=fs.readFileSync(field),sha=crypto.createHash('sha256').update(raw).digest('hex');
 const q=JSON.parse(fs.readFileSync(request,'utf8')), body=prefix.build();
 const c=Array.from({length:raw.length/8},(_,i)=>raw.readDoubleLE(8*i));
 const args=process.argv.slice(2),flag=args.indexOf('--manifest'),actualPrefix=observer.coefficientDigest(body);
 if(flag>=0){
   const m=JSON.parse(fs.readFileSync(args[flag+1],'utf8'));
   require('./3f95_short_waist_d2_prefix_manifest.cjs').verify(body,raw,m,q.expected_prefix);
   if((q.expected!==undefined&&q.expected!==sha)||(q.mode??4)!==4||(q.radial??12)!==12)
     throw Error('requested control identity or basis differs from independent first stage');
 }else if(actualPrefix!==prefix.registered||sha!==(q.expected||driver.firstSHA))
   throw Error('unexpected physical input');

 const rows=tables(body,c,q.charts,q.mode??4,q.radial??12);
 const values=mode==='--table'?rows.flat(3):
  rows.flatMap((row,i)=>q.u.flatMap(u=>q.h.flatMap(h=>six(row,...q.charts[i],u,h,q.mark!==false).flat())));
 const b=Buffer.alloc(values.length*8);values.forEach((v,i)=>b.writeDoubleLE(v,8*i));fs.writeFileSync(output,b);
 console.log(JSON.stringify({field:sha,prefix:actualPrefix,independent_manifest:flag>=0,mode,charts:q.charts.length,bytes:b.length}));
}
module.exports={coordinate,clippedRow,tables,addMark,six,ring:patch.ring};
