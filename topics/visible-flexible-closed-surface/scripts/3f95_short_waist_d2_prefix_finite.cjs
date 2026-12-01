'use strict';
const six=require('./3f95_short_waist_d2_prefix_six.cjs');
const weights=require('./3f95_r262_d2_planar_band_field.cjs');
const rootPrefix=require('./3f95_root_material_margin_d2_prefix.cjs');
const observer=require('./3f95_r262_d2_planar_band_observe.cjs');

// A finite position with new coefficient identity. All radial coordinates
// below are the original J,t material charts, not normalized arclength.
function build(body,c,mode,radial,curved=64,flat=48) {
 const cut=body.knots.at(-1),axes=[3,4,5].map(j=>{
   const end=j===5?cut:1,N=j===4?flat:curved;
   return Array.from({length:N+1},(_,i)=>i===N?end:end*i/N);
 });
 const queries=axes.flatMap((vs,i)=>vs.map(t=>[i+3,t]));
 const all=six.tables(body,c,queries,mode,radial);
 let total=0;
 const charts=axes.map((vs,i)=>{
   const co=all.slice(total,total+vs.length);
   total+=vs.length;
   return {j:i+3,knots:vs,rows:co.map(row=>[0,1,2].map(x=>row.map(a=>a[x].slice())))};
 });
 // Definition at both flat joints uses the one shared flat jet.
 // The exact mathematical multipliers are 25*sqrt(2)/4 and 625/8.
 const ratio=25*Math.SQRT2/4,ratio2=625/8;
 for(const [j,r,flatRow] of [[0,charts[0].rows.length-1,0],[2,0,charts[1].rows.length-1]]){
   charts[j].rows[r]=charts[1].rows[flatRow].map(z=>[
     z[0].slice(),z[1].map(v=>v*ratio),z[2].map(v=>v*ratio2)]);
 }
 // At the inner equator position and arclength acceleration are odd in
 // angle+pi, while the common directed velocity is even. The exact
 // even radial acceleration in the original J3 chart is -400/391 times V.
 const inlet=charts[0].rows[0];
 for(let axis=0;axis<3;axis++)for(let k=0;k<inlet[axis][0].length;k++){
   if(k%2)inlet[axis][1][k]=0;
   else {inlet[axis][0][k]=0;inlet[axis][2][k]=(-400/391)*inlet[axis][1][k];}
 }
 // Exactly the original retained Fourier row at the outer cut.
 charts[2].rows[charts[2].rows.length-1]=body.rows.at(-1).map(z=>z.map(a=>a.slice()));
 return {body,charts,curved,flat,mode,radial};
}

function fieldAt(field,j,t) {
 const opposed=j<3;
 const chart=opposed?5-j:j,tt=opposed?1-t:t;
 const piece=field.charts[chart-3];
 let e;
 if(chart===5&&tt>=field.body.end) e=six.clippedRow(field.body,tt);
 else {
   let lo=0,hi=piece.knots.length-1;
   while(hi-lo>1){const m=(hi+lo)>>1;if(piece.knots[m]<=tt)lo=m;else hi=m;}
   const u=(tt-piece.knots[lo])/(piece.knots[lo+1]-piece.knots[lo]);
   e=Array.from({length:3},(_,d)=>Array.from({length:3},(_,axis)=>
     weights.spectrum(piece,lo,u,axis,d)));
 }
 if(!opposed)return e;
 return e.map((row,d)=>row.map(seq=>seq.map((v,k)=>
   v*(k%2?1:-1)*(d%2?-1:1))));
}
function query(field,j,t,u,h,mark=true){
 return six.six(fieldAt(field,j,t),j,t,u,h,mark);
}
function write(finite,output,expected,bs,mode,radial){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
 const sha=x=>crypto.createHash("sha256").update(x).digest("hex");
 const out=Buffer.alloc(8*finite.charts.reduce((n,x)=>n+9*41*x.rows.length,0));
 let k=0;for(const ch of finite.charts)for(const row of ch.rows)for(const axis of row)
   for(const deriv of axis)for(const f of deriv)out.writeDoubleLE(f,(k++)*8);
 fs.mkdirSync(output,{recursive:true});fs.writeFileSync(path.join(output,'pva.f64le'),out);
 const header={schema:'R395-216-closed-complement-v1',target:'R395-original-angular-mean-and-original-inner-marks',
   root_prefix:bs,source_controls:expected,mode,radial,sha256:sha(out),knots:finite.charts.map(q=>q.knots),
   curved:finite.curved,flat:finite.flat,width:41,phase:[0,Math.PI/2],seam_factors:['25 sqrt(2)/4','625/8','-400/391']};
 fs.writeFileSync(path.join(output,'identity.json'),JSON.stringify(header)+'\n');
 console.log(JSON.stringify({input:expected,retained:bs,finite_complete:header.sha256,bytes:out.length}));
 return header;
}
module.exports={build,fieldAt,query,write};

if(require.main===module){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const [input,output,expected,sm,sr]=process.argv.slice(2),mode=Number(sm||6),radial=Number(sr||17);
 const raw=fs.readFileSync(input),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
 if(!expected||sha(raw)!==expected)throw Error('unexpected input fit');
 const b=rootPrefix.build(),bs=observer.coefficientDigest(b);
 const manifestIndex=process.argv.indexOf('--manifest');
 if(manifestIndex>=0){
   require('./3f95_short_waist_d2_prefix_manifest.cjs').verify(b,raw,JSON.parse(fs.readFileSync(process.argv[manifestIndex+1],'utf8')));
 }else if(bs!==rootPrefix.registered)throw Error('unexpected band');
 const co=Array.from({length:raw.length/8},(_,i)=>raw.readDoubleLE(i*8));
 const finite=build(b,co,mode,radial);
 write(finite,output,expected,bs,mode,radial);
}
