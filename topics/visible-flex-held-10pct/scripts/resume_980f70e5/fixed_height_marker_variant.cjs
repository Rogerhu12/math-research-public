/* A separate, once-fixed marked metric for the same original bf5e unmarked
   family. The original marked metric and all its artifacts remain immutable.
   Local support tests use r/10^-36, so a 2^-240 absolute scale never swallows
   the tiny physical squared radii or peak heights. */
"use strict";
const family=require("./registered_closed_family.cjs");
const METRIC_ID="d3a09c9372479e1ea423ce2f647cf41e2a902ae5687df14bf31cd7a702f8c971";
const DEFINITION_FILE_SHA="bbafa7382bf7373a8f9b95c0b1c6c78d94249545da85dd183f4af8c46183bfb9";
const CURVATURES=Array.from({length:4},(_,j)=>family.word(3283269997n+BigInt(j),1000000000n));
const UNIT=10n**36n,CUFF="1/"+String(5n*10n**34n);
function canonical(x){if(x===null||typeof x!=="object")return JSON.stringify(x);if(Array.isArray(x))return"["+x.map(canonical).join(",")+"]";return"{"+Object.keys(x).sort().map(k=>JSON.stringify(k)+":"+canonical(x[k])).join(",")+"}";}
function definition(){
 const old=family.markerDefinition(),h=family.rational(old.markers[0].height),d=JSON.parse(JSON.stringify(old));
 for(let j=0;j<4;j++){const k=family.rational(CURVATURES[j]);d.markers[j].radius_squared=family.word(8n*h[0]*k[1],h[1]*k[0]);}
 return d;
}
function validateDefinition(d){if(canonical(d)!==canonical(definition()))throw Error("A different once-fixed marked metric");return true;}
function exactParameterChecks(){
 const old=family.markerDefinition(),d=definition(),h=family.rational(d.markers[0].height),boundR2=[1n,31n*31n*UNIT*UNIT],q=f=>family.rational(f),lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
 for(let j=0;j<4;j++){
  const a=old.markers[j],b=d.markers[j],r=q(b.radius_squared),k=q(CV(j));
  if(a.side!==b.side||JSON.stringify(a.center)!==JSON.stringify(b.center)||a.height!==b.height||8n*h[0]*r[1]*k[1]!==h[1]*r[0]*k[0])throw Error("Changed center/height or curvature identity");
  if(!lt(r,boundR2))throw Error("The new support exceeds 10^-36/31");
  if(j&&family.compare(CURVATURES[j-1],CV(j))>=0)throw Error("Curvature labels are not distinct");
 }
 const oldK=q("2079/625"),newK=q(CURVATURES[3]);if(!lt(newK,oldK)||family.compare("164163451/50000000",CV(0))>=0)throw Error("The paid unmarked curvature or old marked bound changed");
 // The smallest northern center distance squared is 10^-72/8.
 // All squared radius sums are less than 4*10^-72/31^2.
 if(!(32n<31n*31n)||family.compare(family.word(35n,124n*UNIT),CUFF)>=0)throw Error("Support disjointness or original exact cuff inclusion");
 return {curvatures:CURVATURES,common_height:d.markers[0].height,support_radius_upper:"1/"+String(31n*UNIT),
  support_extent_upper:family.word(35n,124n*UNIT),fixed_cuff:CUFF,distinct_curvatures:true,centers_and_heights_unchanged:true,disjoint_supports:true};
 function CV(j){return CURVATURES[j];}
}
function supportKernel(){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),Module=require("node:module"),hash=b=>crypto.createHash("sha256").update(b).digest("hex");
 const file=require.resolve("./certified_signed_angular_boxes.cjs"),source=fs.readFileSync(file,"utf8");
 if(hash(source)!=="ffdbde1acbd6c9bcb13e23e1b3e711eaf1d582bd16940d0dbb7e53ae0eb2687d"||
 hash(fs.readFileSync(require.resolve("./joint_positive_annulus_guard.cjs")))!=="e60cab5f5e3a8995c33c3976748f6da9b5c5e630c85d6c80294c70c2b480b48a")throw Error("Changed paid exact angular arithmetic");
 const readable=new Module(file,module);readable.filename=file;readable.paths=Module._nodeModulePaths(path.dirname(file));
 readable._compile(source+"\nmodule.exports.materialSupportOnly={exactTrigTable};\n",file);
 const G=require("./joint_positive_annulus_guard.cjs"),table=readable.exports.materialSupportOnly.exactTrigTable(64),S=G.SCALE,zero=G.q(0),one=G.q(1);
 const rq=(word,scale=1n)=>{const [a,b]=family.rational(word);return G.q(a*scale,b);};
 function coordinates(label){
  if(label.chart!=="r"||label.side==="equator"||family.compare(label.coordinate_exact,CUFF)>0)return null;
  if(label.angular_index<0)return[zero,zero];
  if(label.angular_count!==64)throw Error("This already-paid material grid has 64 angles");
  const j=((label.angular_index%64)+64)%64,r=rq(label.coordinate_exact,UNIT);
  const exactAxes={0:[one,zero],16:[zero,one],32:[G.q(-1),zero],48:[zero,G.q(-1)]},trig=exactAxes[j]||table[j];
  return trig.map(t=>r.mul(t));
 }
 function evaluate(label,d=definition()){
  const xy=coordinates(label),entries=[],fractions=[],h=family.rational(d.markers[0].height);
  if(!xy)return{entries,fraction_ticks:["0","0"],finite_offset:0};
  for(let j=0;j<d.markers.length;j++){
   const m=d.markers[j];if(m.side!==label.side)continue;
   const dx=xy[0].sub(rq(m.center[0],UNIT)),dy=xy[1].sub(rq(m.center[1],UNIT)),dist=dx.pow(2).add(dy.pow(2)),r2=rq(m.radius_squared,UNIT*UNIT),gap=r2.sub(dist);
   if(gap.h<=0n){entries.push({marker:j+1,status:"outside",normalized_gap_ticks:[String(gap.l),String(gap.h)]});continue;}
   if(gap.l<=0n)throw Error("A material point needs a sharper support classification: "+label.material_id+" marker "+(j+1));
   let t=one.sub(dist.div(r2));t=G.Q.box(t.l<0n?0n:t.l,t.h>S?S:t.h);
   const b=t.pow(4);fractions.push(b);entries.push({marker:j+1,status:"inside",normalized_gap_ticks:[String(gap.l),String(gap.h)],height_fraction_ticks:[String(b.l),String(b.h)]});
  }
  if(fractions.length>1)throw Error("The distinct marker supports overlap at a material point");
  const b=fractions[0]||zero,midNumerator=(b.l+b.h)*h[0],midDenominator=2n*S*h[1],value=b.l===S&&b.h===S?family.number(d.markers[0].height):Number(midNumerator)/Number(midDenominator),sign=label.side==="south"?-1:1;
  if(!Number.isFinite(value)||value<0||(b.l>0n&&value===0))throw Error("A nonzero marker height was lost in finite display");
  return{entries,fraction_ticks:[String(b.l),String(b.h)],finite_offset:sign*value};
 }
 return{evaluate,scale_bits:240,scale:String(S),source_sha256:{angular:"ffdbde1acbd6c9bcb13e23e1b3e711eaf1d582bd16940d0dbb7e53ae0eb2687d",arithmetic:"e60cab5f5e3a8995c33c3976748f6da9b5c5e630c85d6c80294c70c2b480b48a"}};
}
module.exports={METRIC_ID,DEFINITION_FILE_SHA,CURVATURES,UNIT,CUFF,canonical,definition,validateDefinition,exactParameterChecks,supportKernel};
