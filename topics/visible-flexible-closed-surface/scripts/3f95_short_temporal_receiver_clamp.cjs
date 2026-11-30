"use strict";

const ORDERS = [[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]];
const LABELS = ["P","V","U","A","B","D"];
const DEN = (1n<<220n)*10n**30n;
const UNIT = DEN/10n**21n;
const PORT = "648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65";
const BYTES = "1ecaad0c6fd7e794759202d0b4f82ee8cb86e7803f2d703e6b2b970aeb3126c1";
function dyadic(literal){
  const m=/^(-?)0x([0-9a-f]+)\.([0-9a-f]+)p([+-][0-9]+)$/.exec(literal);
  if(!m)throw Error("Invalid binary64 mouth coordinate");
  let n=BigInt("0x"+m[2]+m[3])*DEN;
  const e=+m[4]-4*m[3].length;
  if(e<0 && n%(1n<<BigInt(-e))!==0n)throw Error("Insufficient fixed rational denominator");
  n=e<0?n/(1n<<BigInt(-e)):n*(1n<<BigInt(e));
  return m[1]?-n:n;
}
function certify(port,datum){
  if(port.port_sha256!==PORT || port.axis_height!==.85 || port.physical_scale!==.5 ||
     datum.R330_input_file_sha256["d3-port-m15.json"]!==PORT)
    throw Error("Incorrect R329/R330 mouth");
  const c=port.cylindricalRadialPVA_hex;
  if(c.length!==3 || c.some(v=>v.length!==3||v.some(w=>w.length!==6)))throw Error("Incomplete physical jet");
  const x=c.map(r=>r.map(q=>q.map(dyadic)));
  const abs=n=>n<0n?-n:n;
  // R330 bounds the full Euclidean jet by the weighted sum of component errors.
  // The shift difference of the true-minus-printed traces costs twice this bound.
  const err=[135000,69000,91000,20,69000,91000];
  const rows=ORDERS.map(([i,j],id)=>{
    if(!(datum.true_minus_printed_mouth_upper[i][j]<.49999*err[id]*1e-21))
      throw Error("R330 correction exceeds the allocated two-shift debit");
    let top=0n,tail=0n,zTail=0n;
    for(let k=1;k<6;k++){
      const m=BigInt(3*k),q=BigInt(j);
      const hh=2n*(abs(x[i][0][k])+abs(x[i][1][k]))*(m+1n)**q;
      const zz=2n*abs(x[i][2][k])*m**q;
      top+=hh+zz;
      if(k>1){tail+=hh+zz;zTail+=zz;}
    }
    const debit=BigInt(err[id])*UNIT;
    const lower=2n*abs(x[i][2][1])*3n**BigInt(j)*99983072n/100000000n-zTail-debit;
    if(lower<=0n)throw Error("No positive endpoint witness");
    const ceil=v=>((v+UNIT-1n)/UNIT).toString();
    return {jet:LABELS[id],lower_at_h_minus_1_035:(lower/UNIT).toString(),
            upper_all_phases:ceil(top+debit),upper_after_mode_three:ceil(tail+debit)};
  });
  return {stage:"registered_true_M15_temporal_clamp",eta0:1.035,port_sha256:PORT,
          pva_little_endian_sha256:BYTES,integer_unit:"1e-21",rows};
}
if(typeof module!=="undefined")module.exports={certify};
if(typeof require!=="undefined"&&require.main===module){
  const fs=require("node:fs"),crypto=require("node:crypto");
  const log=fs.readFileSync(process.argv[2],"utf8");
  function row(stage){
    const line=log.split(/\r?\n/).find(l=>l.includes('"stage":"'+stage+'"'));
    if(!line)throw Error("Missing physical receipt "+stage);
    return JSON.parse(line.slice(line.indexOf("{")));
  }
  const port=row("M15-registered-port"),data=Buffer.alloc(54*8);
  for(const [j,z] of port.cylindricalRadialPVA_hex.flat(2).entries()){
    const m=/^(-?)0x([0-9a-f]+)\.([0-9a-f]+)p([+-]\d+)$/.exec(z);
    const v=Number(BigInt("0x"+m[2]+m[3]))*2**(+m[4]-4*m[3].length);
    data.writeDoubleLE(m[1]?-v:v,8*j);
  }
  if(crypto.createHash("sha256").update(data).digest("hex")!==BYTES)
    throw Error("Different registered physical 432 bytes");
  console.log(JSON.stringify(certify(port,row("M15-new-candidate-full-certificates"))));
}
