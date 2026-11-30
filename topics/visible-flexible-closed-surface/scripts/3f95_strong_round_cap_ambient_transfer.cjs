"use strict";

function verify(rows) {
  const parent = "b02ccbaa1406977ae113346c0a226e5ff16d886ec9f94032d44182392866a0d4";
  const portID = "f674e6be985619a836711763c6b39e5d6bd62a2ec23cf8b7b05d4e92f9d20247";
  const unique = (pred) => {
    const a = rows.filter(pred);
    if (a.length !== 1) throw new Error("Missing or ambiguous original scientific record");
    return a[0];
  };
  const ensure = (yes, why) => { if (!yes) throw new Error(why); };
  const geom = unique(x=>x.stage==="actual-new-whole-bridge-geometry"&&x.position===parent);
  ensure(geom.receipt==="60f3342a16cdd87c3ec8ebd281cde5b0000cad8469a94615deb93c650ebc02b1"&&geom.remaining===0,"Different complete old geometric cover");
  const fine = unique(x=>x.stage==="Sobolev-actual-result"&&x.physical_sha===parent);
  ensure(fine.terminal_whole_geometry==="085cea1b88d41abc9f7f8ec785bee52d64c1bf7e37abc124d8db9026e7f09c14"&&fine.exact_nest_parent_sha256==="282bafa5a242cc41cd4b4b6f6ea45a19d56cd6cdb4482569806b45b484e7d47a","Different exact nested source");
  const gram = unique(x=>x.stage==="actual-correlated-chart-Gram-result"&&x.identities.includes(parent));
  ensure(gram.receipt==="a604b172422d5ec55dc83340f33d0f5714f26859d70856bac125698edc77f2c1"&&gram.rigorous_upper<.00588&&gram.true_point_lower>.00032739,"Different full Gram enclosure");
  ensure(gram.identities[1]===portID&&gram.identities[2]===fine.frozen&&gram.identities[5]===parent,"Different mathematical inputs");
  const end=rows.indexOf(geom);
  const depths=rows.slice(end-4,end);
  ensure(depths.every((r,i)=>r.depth===i&&r.acceptedBounds&&(!i||r.cells===4*depths[i-1].unresolved))&&depths[3].unresolved===0,"Incomplete four-way subdivision");
  ensure(depths.reduce((a,v)=>a+v.cells,0)===geom.boxes&&depths.reduce((a,v)=>a+v.cells-v.unresolved,0)===geom.leaves,"Invalid complete cell total");
  const jet = unique(x=>x.stage==="M15-new-candidate-port"&&x.port_sha256===portID);
  const cert = unique(x=>x.stage==="M15-new-candidate-full-certificates"&&x.R330_input_file_sha256["d3-port-m15.json"]===portID);
  ensure(jet.physical_scale===.5&&jet.axis_height===.85&&cert.rational_R_mouth==="27/20"&&cert.Gram_certified_less_than_2e_9,"Different true disk endpoint");
  ensure(JSON.stringify(jet.field_array_sha256)===JSON.stringify(cert.field_array_sha256),"Changed four disk arrays");
  ensure(cert.true_minus_printed_mouth_upper.length===3&&cert.true_minus_printed_mouth_upper.every(r=>r.length===3&&r.every(x=>x>=0&&x<1e-14)),"Missing true Fourier endpoint error");
  for (const r of depths) {
    const v=r.acceptedBounds;
    ensure(v.support>.2767&&v.norm<1.7367&&v.mixed<3.5895&&v.height>.509&&v.area>.395&&v.d1>0&&v.d2>0&&v.det>0,"Insufficient original geometric margin");
  }
  function gcd(a,b){for(a=a<0n?-a:a;b;) [a,b]=[b,a%b];return a;}
  function rat(a,b=1n){a=BigInt(a);b=BigInt(b);const g=gcd(a,b);if(b<=0n)throw new Error("Invalid denominator");return [a/g,b/g];}
  const add=(a,b)=>rat(a[0]*b[1]+a[1]*b[0],a[1]*b[1]);
  const mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
  const neg=a=>[-a[0],a[1]];
  const abs=a=>a[0]<0n?neg(a):a;
  const sub=(a,b)=>add(a,neg(b));
  const pow=(a,n)=>rat(a[0]**BigInt(n),a[1]**BigInt(n));
  const inv=a=>rat(a[1],a[0]);
  const le=(a,b)=>a[0]*b[1]<=a[1]*b[0];
  function dec(s){s=String(s);const [l,r=""]=s.split(".");return rat(BigInt(l+r),10n**BigInt(r.length));}
  function hex(s) {
    const m=/^(-?)0x([01])\.([a-f0-9]+)p([+-]?\d+)$/.exec(s);
    if (!m) throw new Error("Invalid binary scalar");
    const z=BigInt("0x"+m[2]+m[3])*(m[1]?-1n:1n),k=Number(m[4])-4*m[3].length;
    return k>=0?rat(z*2n**BigInt(k)):rat(z,2n**BigInt(-k));
  }
  const X=jet.cylindricalRadialPVA_hex;
  ensure(X.length===3&&X.every(a=>a.length===3&&a.every(b=>b.length===6)),"Incomplete physical mouth");
  const radius=rat(27,40),w=mul(rat(55,1000000),pow(rat(20,27),17));
  const circleRad=[radius,rat(1),rat(0)],roundZ=[rat(17,20),neg(w),mul(mul(rat(17),w),inv(radius))];
  const B=[[".00000000050",".0000000015",".0000000045"],[".00000069",".000000033",".0000001"],[".000017",".00000035",".0000011"]].map(v=>v.map(dec));
  for(const xy of [false,true])for(let i=0;i<3;i++)for(let j=0;j<3;j++){
    let a=rat(1,10n**14n);
    for(let c=0;c<(xy?2:3);c++)for(let k=0;k<6;k++){
      const base=k===0?(c===0?circleRad[i]:c===2?roundZ[i]:rat(0)):rat(0);
      a=add(a,mul(abs(sub(hex(X[i][c][k]),base)),pow(rat(3*k+(c<2?1:0)),j)));
    }
    ensure(le(a,xy?rat(2,10n**12n):B[i][j]),"Insufficient exact native Fourier jet bound");
  }
  const sum=(...xs)=>xs.reduce(add,rat(0));
  const c=dec(".02"),c2=mul(pow(c,2),rat(1,2));
  const A=j=>sum(B[0][j],mul(c,B[1][j]),mul(c2,B[2][j]));
  const Av=j=>sum(B[1][j],mul(c,B[2][j]));
  const raw1=sum(Av(0),A(1)),raw2=sum(B[2][0],mul(rat(2),Av(1)),A(2));
  const W1=sum(raw1,mul(dec("187.5"),A(0)));
  const W2=sum(raw2,mul(rat(375),raw1),mul(rat(60000),A(0)));
  const xy1=mul(dec("1.53"),W1);
  const xy2=sum(mul(pow(dec("1.53"),2),W2),mul(dec("9.7"),W1));
  const b=sum(xy1,mul(dec("12.5"),A(0)));
  const h=sum(xy2,mul(rat(25),xy1),mul(rat(267),A(0)));
  ensure(le(A(0),dec(".000000018"))&&le(b,dec(".000007"))&&le(h,dec(".0038")),"Ambient C2 bounds fail");
  const K=mul(sum(mul(add(rat(1),b),dec("8.84")),h),inv(pow(sub(rat(1),b),2)));
  const normal=mul(mul(rat(2),b),inv(sub(rat(1),b)));
  const support=sub(dec(".2767"),add(A(0),mul(normal,dec("1.7367"))));
  const increase=mul(add(mul(rat(2),b),pow(b,2)),dec("1.00588"));
  ensure(le(K,dec("8.845"))&&le(dec(".27667"),support)&&le(add(dec(".00588"),increase),dec(".005895"))&&le(dec(".000313"),sub(dec(".00032739"),increase)),"Geometric or metric transfer failed");
  ensure(le(add(dec("1.7367"),A(0)),dec("1.737"))&&le(add(dec("3.5895"),A(0)),dec("3.590")),"Nonarm diameter margins failed");
  return {schema:"b02 true opposite R329 cap with physical ambient two-jet extension",physical_base:fine.sha256,
          exact_nest:fine.exact_nest_parent_sha256,old_mesh_receipt:false,old_whole_geometry:fine.terminal_whole_geometry,
          old_whole_gram:gram.receipt,old_disk_port:portID,depths:depths.map(x=>[x.cells,x.unresolved]),
          true_disk_rim:"27/40",true_round_disk_target:"same R329 arclength metric",fixed_bridge_reference:fine.frozen,
          ambient_displacement_upper:".000000018",ambient_first_differential_upper:".000007",
          ambient_second_differential_upper:".0038",new_bridge_abs_curvature_upper:"8.845",new_bridge_support_lower:".27667",
          new_bridge_metric_upper:".005895",new_bridge_metric_lower:".000313",is_metric_refinement:false};
}

if (typeof module !== "undefined") module.exports={verify};
if (typeof require !== "undefined" && require.main === module) {
  const fs=require("node:fs"),crypto=require("node:crypto");
  const rows=[];
  for(const line of fs.readFileSync(process.argv[2],"utf8").split(/\r?\n/)){
    const i=line.indexOf("{");if(i<0)continue;
    try {const a=JSON.parse(line.slice(i));if(a&&!Array.isArray(a))rows.push(a);} catch {}
  }
  const v=verify(rows);
  v.source=crypto.createHash("sha256").update(fs.readFileSync(__filename)).digest("hex");
  console.log(JSON.stringify(v));
}
