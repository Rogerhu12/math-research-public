"use strict";
// Read the finite polynomials already saved by the one-original-cell probe.
// Only the angular norm of the exact primitive endpoint is sharpened. The
// complete interior/material-derivative budget remains paid by the old bound.
const fs=require("node:fs"),path=require("node:path"),zlib=require("node:zlib"),crypto=require("node:crypto");
const p=require("./certified_signed_polynomial.cjs"),k=require("./body_radial_primitive_budget.cjs"),a=require("./certified_signed_angular_boxes.cjs");
const hash=b=>crypto.createHash("sha256").update(b).digest("hex");
const ORIGINAL_SUMMARY="b0612220422e4dc2c9deabdfe5fad0f758b5fe7ed736d76512c6187624a2b3ce";
const ANGULAR="ffdbde1acbd6c9bcb13e23e1b3e711eaf1d582bd16940d0dbb7e53ae0eb2687d";
if(hash(fs.readFileSync(require.resolve("./certified_signed_angular_boxes.cjs")))!==ANGULAR)throw Error("Changed original angular enclosure");
const max=(x,y)=>x>y?x:y,min=(x,y)=>x<y?x:y;
const up=(x,h)=>p.ceil(x*h.n,h.d);
const out=x=>({ticks:x.toString(),display:Number(x)/Number(p.SCALE),decimal_upper:p.decimalUp(x,30)});
function files(root,z=[]){for(const e of fs.readdirSync(root,{withFileTypes:true})){const f=path.join(root,e.name);if(e.isDirectory())files(f,z);else if(e.isFile())z.push(f);}return z;}
function find(all,name,want){const f=all.filter(x=>path.basename(x)===name&&(!want||hash(fs.readFileSync(x))===want));if(f.length!==1)throw Error("Expected one "+name);return f[0];}
function decode(x){return new p.Poly(x.degree,x.order,x.parity,x.a.map(BigInt),BigInt(x.error));}
function endpoint(P,D,boxes){
 const rr=P.map(f=>a.enclose(p.endpoint(f,1),{boxes,frequency:2})),dd=a.enclose(p.endpoint(D,1),{boxes,frequency:2});
 let bound=0n,minD=null;
 for(let i=0;i<boxes;i++){
  const den=dd.ranges[i][0];if(den<=0n)throw Error("Lost a positive endpoint denominator");
  minD=minD===null?den:min(minD,den);
  const num=p.normUp(rr.map(r=>max(p.abs(r.ranges[i][0]),p.abs(r.ranges[i][1]))));
  bound=max(bound,p.quotientUp(num,den));
 }
 return {bound,minD,boxes,frequency:2,full_angle:true,common_box_quotient:true};
}
function main(root,output,boxesArg="512"){
 const boxes=Number(boxesArg),all=files(path.resolve(root)),summaryFile=find(all,"summary.json",ORIGINAL_SUMMARY),parent=JSON.parse(fs.readFileSync(summaryFile));
 if(parent.selected_cells.join(",")!=="16,17,18,19"||parent.identity.field!=="6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac")throw Error("Different paid original block");
 fs.mkdirSync(output,{recursive:true});
 const results=[],packetHashes={};let carry=null,resetA=0n,resetB=0n,carriedZ=0n,carriedB=0n,carriedEnd=0n;
 for(const i of parent.selected_cells){
  const file=find(all,"cell-"+i+"-data.json.gz"),buf=fs.readFileSync(file);packetHashes[i]=hash(buf);
  const packet=JSON.parse(zlib.gunzipSync(buf));
  if(packet.cell!==i||packet.scale_bits!==240||packet.schema!=="HELD10-EXACT-SELECTED-PRIMITIVE-DATA-v1")throw Error("Different saved finite packet");
  const h={n:BigInt(packet.width[0]),d:BigInt(packet.width[1])},z={};
  for(const name of ["J","V","D","Ds","Dx","B","C"])z[name]=decode(packet[name]);
  z.F=packet.F.map(decode);z.h=h;z.denominator_lower=BigInt(packet.denominator_lower);z.jacobian_lower=BigInt(packet.jacobian_lower);
  if(p.quotientUp(k.normBound(z.F),z.denominator_lower)!==BigInt(packet.paid_eps_e))throw Error("Saved whole-cell numerator bound changed");
  const reset=k.budget(z),previous=k.budget({...z,primitive_offset:carry});
  if(!reset.exact_primitive_left_zero||!previous.exact_primitive_left_matches_offset)throw Error("Finite primitive continuity changed");
  const e=endpoint(reset.primitive_centers,z.D,boxes),ec=endpoint(previous.primitive_centers,z.D,boxes);
  const resetEnd=min(reset.primitive_right,e.bound),carryEnd=min(previous.primitive_right,ec.bound),resetInc=resetEnd+up(reset.residual,h);
  resetB+=up(resetA,h)+reset.B_local_from_e;resetA+=resetInc;
  carriedB+=up(carriedZ,h)+previous.B_local_from_e;carriedZ+=up(previous.residual,h);
  carriedEnd=carryEnd;carry=previous.primitive_centers.map(f=>p.endpoint(f,1));
  const result={cell:i,boxes,paid_eps_e:out(BigInt(packet.paid_eps_e)),
   reset:{old_endpoint:out(reset.primitive_right),angular_endpoint:out(e.bound),chosen_endpoint:out(resetEnd),A_increment:out(resetInc),
     interior_sup:out(reset.primitive_sup),residual:out(reset.residual),ratio_to_old_endpoint:Number(resetEnd)/Number(reset.primitive_right)},
   carry:{old_endpoint:out(previous.primitive_right),angular_endpoint:out(ec.bound),chosen_endpoint:out(carryEnd),
     interior_sup:out(previous.primitive_sup),residual:out(previous.residual),ratio_to_old_endpoint:Number(carryEnd)/Number(previous.primitive_right)}};
  results.push(result);console.log(JSON.stringify({endpoint_cell:i,...result}));
 }
 const carryA=carriedZ+carriedEnd,cut={n:7182982917234425n,d:4503599627370496n};
 const last=JSON.parse(fs.readFileSync(find(all,"cell-19.json"))),right={n:BigInt(last.right[0]),d:BigInt(last.right[1])};
 const remaining={n:cut.n*right.d-right.n*cut.d,d:cut.d*right.d};
 const terminalReset=resetB+up(resetA,remaining),terminalCarry=carriedB+up(carryA,remaining),oldTerminal=BigInt(parent.block.original_terminal_B_from_e.ticks),oldA=BigInt(parent.block.original_A_increment.ticks);
 const result={schema:"HELD10-PAID-PRIMITIVE-ANGULAR-ENDPOINT-v1",parent_summary_sha256:ORIGINAL_SUMMARY,
   parent_run:47077774434,parent_artifact:15703973445,parent_zip_sha256:"51d14d3b33563d9c1dd9ea42b725629400964d1a9f755efc717fb0f5a9f74b2b",
   identity:parent.identity,packet_sha256:packetHashes,boxes,frequency:2,results,
   old:{A:out(oldA),terminal_B_from_e:out(oldTerminal)},
   reset_each_verification_cell:{A:out(resetA),B_local_from_e:out(resetB),terminal_B_from_e:out(terminalReset),A_ratio:Number(resetA)/Number(oldA),terminal_B_ratio:Number(terminalReset)/Number(oldTerminal)},
   carry_original_cell:{A:out(carryA),B_local_from_e:out(carriedB),terminal_B_from_e:out(terminalCarry),A_ratio:Number(carryA)/Number(oldA),terminal_B_ratio:Number(terminalCarry)/Number(oldTerminal)},
   source_sha256:Object.fromEntries(["inspect_paid_primitive_angular_endpoint.cjs","body_radial_primitive_budget.cjs","certified_signed_angular_boxes.cjs","certified_signed_polynomial.cjs"].map(n=>[n,hash(fs.readFileSync(path.join(__dirname,n)))])),
   scope:"Only already saved finite packets were read. Endpoint P and its true denominator are enclosed on the same complete closed angle boxes. All interior chi, skew, advection, denominator-derivative and C0 remainder costs stay unchanged. This is a block probe, not a new original field or whole-shoulder metric.",
   probe_only:true,closed_surface_complete:false};
 fs.writeFileSync(path.join(output,"angular-endpoint.json"),JSON.stringify(result,null,2)+"\n");
 console.log(JSON.stringify({angular_endpoint_complete:true,old:result.old,reset:result.reset_each_verification_cell,carry:result.carry_original_cell,
  summary_sha256:hash(fs.readFileSync(path.join(output,"angular-endpoint.json"))),source_sha256:result.source_sha256}));
 return result;
}
module.exports={main,endpoint};if(require.main===module)main(...process.argv.slice(2));
