"use strict";

// Exact rational consumers of the R21 first jets, R25 position boxes and R21
// closed-budget height. All input JSON decimal numbers used as binary64 in the
// old proofs are converted back to their exact binary rational values.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const c=a%b;a=b;b=c;}return a||1n}
function pair(a,b=1n){if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]}
function q(x){
  if(Array.isArray(x))return x;
  if(typeof x==="number"){
    if(!Number.isFinite(x))throw Error("nonfinite");
    if(!x)return [0n,1n];
    const buf=new DataView(new ArrayBuffer(8));buf.setFloat64(0,x);
    const a=buf.getBigUint64(0),sign=(a>>63n)?-1n:1n,e=Number((a>>52n)&2047n),
      n=(a&((1n<<52n)-1n))+(e?(1n<<52n):0n),p=(e||1)-1023-52;
    return p>=0?pair((sign*n)<<BigInt(p)):pair(sign*n,1n<<BigInt(-p))
  }
  const s=String(x);
  if(s.includes("/")){const [a,b]=s.split("/").map(BigInt);return pair(a,b)}
  const [a,b=""]=s.split(".");return pair(BigInt(a+b),10n**BigInt(b.length))
}
function add(x,y){const [a,b]=q(x),[c,d]=q(y);return pair(a*d+c*b,b*d)}
function sub(x,y){const [a,b]=q(x),[c,d]=q(y);return pair(a*d-c*b,b*d)}
function mul(x,y){const [a,b]=q(x),[c,d]=q(y);return pair(a*c,b*d)}
function div(x,y){const [a,b]=q(x),[c,d]=q(y);return pair(a*d,b*c)}
function cmp(x,y){const [a,b]=q(x),[c,d]=q(y);return a*d>b*c?1:a*d<b*c?-1:0}
function sq(x){return mul(x,x)}
function small(a,b){return cmp(a,b)<0?a:b}
function big(a,b){return cmp(a,b)>0?a:b}
function requireTrue(test,label){if(!test)throw Error(label)}
function decimal(a){return Number(q(a)[0]*10n**14n/q(a)[1])/1e14}
function field(x){return q(x.exact)}
function certificate(early){
 const ref=.985,bottom=-.225,edge="1.881",end="2.022",speed="1.000000013",curvature="5.547266";
 const lmin=.958,lmax=1.015,hmin=-.43,hmax=-.175,emin=1.25,emax=1.8715;
 const baseNorm="1.8795",r25="2131902881202937/1125899906842624";
 const originalNorm=small(div(sub(baseNorm,bottom),ref),r25);
 requireTrue(cmp(originalNorm,"1.893511")<0,"absolute original physical radius");
 // Between 1.84 and 1.881 transport R354's actual W support from the first
 // endpoint. The original K bound holds on the final .186 of the cut:
 // end<2.022 implies 1.84 > end-.186 on this entire portion.
 requireTrue(cmp(sub(end,".186"),q(1.84))<0,"original final-prefix curvature bound covers interval");
 const rate=mul(speed,add(ref,mul(baseNorm,curvature)));
 const left=sub(".86763067",mul(sub(edge,q(1.84)),rate));
 requireTrue(cmp(left,".3997")>0,"native first-jet and curvature transport");
 // From the actual R349 cut normal cone, the remaining arc begins at
 // 1.881. Its exact high-side dot product uses z-.79; R349's preliminary
 // cone calculation used z-.781, hence the final explicit .009 cost.
 const arc=mul(sub(end,edge),speed),b=add(".035",mul(curvature,arc)),t=sq(b);
 const t3=mul(sq(t),t),t4=sq(sq(t)),t5=mul(t4,t);
 const cos=sub(add(sub(add(sub(1,div(t,2)),div(sq(t),24)),div(t3,720)),div(t4,40320)),div(t5,3628800));
 const sin=mul(b,add(sub(add(sub(1,div(t,6)),div(sq(t),120)),div(t3,5040)),div(t4,362880)));
 const close=sub(sub(sub(mul(".922",cos),mul(".234",sin)),div(mul("1.04501",mul(curvature,sq(arc))),2)),".009");
 requireTrue(cmp(close,".39365")>0,"shortened true final-prefix cone");
 const dl=big(sub(ref,lmin),sub(lmax,ref)),dh=big(sub(bottom,hmin),sub(hmax,bottom));
 const loss=add(mul(dl,originalNorm),dh),support=sub(".39365",loss);
 const baseZ=sub("1.518",mul(ref,mul(speed,sub(end,emin)))),z=sub(baseZ,loss);
 requireTrue(cmp(support,".13184467")>0&&cmp(z,".49529")>0,"all transformed supports and arm height");
 const k=div("8.46256000000001",lmin),kouter=div("8.46256000000001",.975);
 requireTrue(cmp(mul(k,".113"),1)<0&&cmp(mul(kouter,".115"),1)<0,"new curvature and its stronger subbox");
 requireTrue(cmp(emax,"1.8721644")<0,"latest chosen cut remains native");
 const constants={base_extended_W_lower:.39365,new_W_lower:.13184467,new_z_lower:.49529,r25_whole_original_radius:r25,
  max_intrinsic_curvature:decimal(add(k,".000000000001")),support_change_upper:decimal(add(loss,".000000000001")),
  reference_close:decimal(close),reference_left:decimal(left),cut_interval:[emin,emax],
  lambda:[lmin,lmax],height:[hmin,hmax],full_radius:.113,strong_subbox_lambda_lower:.975};
 if(!early)return constants;
 if(early.schema!=="native-R21-pre-common-complete-early-cap-geometry-v1"||early.angles!==256||early.spans!==758||
  early.eligible!==91||early.input_sha!=="359d491cd592962d467fdd538013977ee9a92070346de41c227d9ca3e1ef3bd0"||
  early.meta_sha!=="253179d585d4ac0e59206d4e579de5663943f126473668c45a3bbda665c9c8f2"||
  early.bridge_sha!=="1389cf1a339b0a0d749beb666b6def24a31e766eff0abf63289217728ceacdaa"||
  early.checker_sha!=="6d9b0571da0220b25f83da8fb5ebdf183d613b7364104154afbed0fa9e010e67"||
  early.retained_checker!=="922301c0fcbefbad82f347994af5c6ab2809b2876c910e67ee7a1c91d17b5438")
  throw Error("Different native R354 geometry inputs");
 const find=(s,h)=>early.rows.find(r=>r.cut===emin&&r.scale===s&&r.height===h&&r.pass);
 const ab=find(ref,bottom),top=find(lmax,hmax);
 if(!ab||!top||cmp(ab.W,".86763067")<=0||cmp(top.whole_norm,"1.8795")>=0||cmp(top.whole_mixed,"3.759")>=0)
  throw Error("The actual R354 first-jet or upper size corners do not cover this box");
 return {...constants,actual_native_reference_W:ab.W,norm_upper:top.whole_norm,mixed_upper:top.whole_mixed,
   full_original_cap_gram_upper:2.57212e-8,
   baseline_reference:{scale:ref,height:bottom},upper_size_corner:{scale:lmax,height:hmax},original_prefix:early.input_sha,
   original_meta:early.meta_sha,original_bridge:early.bridge_sha,actual_r349_r354_retained:true};
}
if(typeof module!=="undefined")module.exports={certificate};
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto"),[old,out]=process.argv.slice(2);
 if(!old){console.log(JSON.stringify(certificate()));}
 else {
  const bytes=fs.readFileSync(old),cap=certificate(JSON.parse(bytes)),sha=b=>crypto.createHash("sha256").update(b).digest("hex");
  const p=require("node:path"),r25=fs.readFileSync(p.join(__dirname,"..","notes","2026-11-09-db6f-prefix-m12-segment-ball-budget.json"));
  const ledger=JSON.parse(r25),radiusSource=sha(r25);
  if(radiusSource!=="f08875b25cc46328e0c04171fdbf7f50b802dac6951381e4fb2c64d5839c483c"||
     ledger.complete_all_phase_ball_radius_upper.exact!==cap.r25_whole_original_radius||
     !ledger.inputs.some(q=>q.sha256===cap.original_meta))throw Error("Different R25 whole-map radius ledger");
  const data={schema:"actual-R349-complete-lower-placement-and-later-cut-box-v1",...cap,
   earlier_source_receipt:sha(bytes),r25_position_ledger:radiusSource,certificate_sha:sha(fs.readFileSync(__filename))};
  if(out)fs.writeFileSync(out,JSON.stringify(data)+"\n",{flag:"wx"});
  console.log(JSON.stringify(data));
 }
}
