"use strict";
const fs=require("node:fs");
const crypto=require("node:crypto");
const sha=b=>crypto.createHash("sha256").update(b).digest("hex");
const dualWeights=(rows,mask)=>{
const S=1n<<80n, mu=S/4096n, D=1n<<120n;
const max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
const dn=(n,d)=>n>=0?n/d:-((-n+d-1n)/d),up=(n,d)=>-dn(-n,d);
function rat(s,hi){let [n,d=1n]=s.split('/').map(BigInt);return (hi?up:dn)(n*S,d);}
function hex(s,hi){let m=/^([+-]?)0x([0-9a-f]+)\.([0-9a-f]*)p([+-]?\d+)$/.exec(s);
if(!m)throw Error('hex');let v=BigInt('0x'+m[2]+m[3])*(m[1]==='-'?-1n:1n),k=+m[4]-4*m[3].length+80;
return k>=0?v<<BigInt(k):(hi?up:dn)(v,1n<<BigInt(-k));}
function exp(x){if(x< -32n*S||x>S)throw Error('exp range');
const y=up((x>=0n?x:-x)*D,128n*S);
if(x>=0){let t=D,z=D;for(let i=1n;i<=28n;i++){t=up(t*y,D*i);z+=t;}
z+=up(2n*t*y,D*29n);for(let i=0;i<7;i++)z=up(z*z,D);return up(z*S,D);}
else {const a=dn((-x)*D,128n*S);let t=D,z=D;for(let i=1n;i<=28n;i++){t=dn(t*a,D*i);z+=t;}
let w=up(D*D,z);for(let i=0;i<7;i++)w=up(w*w,D);return up(w*S,D);}}
const sq=[up(81n*100n*S,64n*83n),up(81n*100n*S,64n*83n),up((288n**2n)*S,5n*1000000n**2n)],at=[-1,-1,-1];
let L=0n,previous=null, count=0, boxrows=[];
if(rows.length!==4650||mask.length!==4650)throw Error('coverage');
for(let i=0;i<rows.length;i++){
const r=rows[i], [index,k,cs]=mask[i];if(index!==i||r[0]!==i||previous!==null&&previous!==r[1])throw Error('order');
previous=r[2];let lo=rat(r[2],false)-rat(r[1],true),hi=rat(r[2],true)-rat(r[1],false);
let rate=k?rat(r[3][1],true):0n, end=L+up(rate*(rate>=0n?hi:lo),S);
let W=exp(max(L,end));L=end;
let [A,B,E,R,F,g,h]=r[4+k]['1'].map((n,j)=>hex(n,j!==5&&j!==6));A=max(A,0n);E=max(E,0n);
if(g<=0n||h<=0n)throw Error('positive original norms');
let q=0n,v=0n;const P=x=>A+up(2n*B*x,S)+up(E*x*x,S*S);
for(const step of cs){const a=BigInt(step[1]),b=BigInt(step[2]);v=max(v,max(P(a),P(b)));q=max(q,b);count++;}
const temp=[up(81n*W*S,64n*h),up(81n*W*S*(mu+v),64n*g*mu),up(W*q*q,S*mu)];
for(let j=0;j<3;j++)if(temp[j]>sq[j]){sq[j]=temp[j];at[j]=i;}
boxrows.push([i,W.toString(),g.toString(),h.toString(),v.toString(),q.toString()]);
}
return {scale:S.toString(),max_squared_units:sq.map(String),argmax:at,substeps:count,terminal_log_hi:L.toString(),
all_input_gains:sq.map(z=>Math.sqrt(Number(z)/Number(S))),weights:boxrows}
};
function main(){
  if(process.argv.length!==4)throw Error("supply original whole 4650-row JSONL and canonical 4650-entry selected mask");
  const raw=fs.readFileSync(process.argv[2]), maskRaw=fs.readFileSync(process.argv[3]);
  if(raw.length!==17525848||sha(raw)!=="4e484ea66cee635b83b022d75839ab371e4d4b445d36e267ce5cada6248c36fe"||
     maskRaw.length!==418664||sha(maskRaw)!=="95b8839379543e7e9323953eb9b818d6a8753ffb7047e8eaa49807d5719f5502")throw Error("immutable complete carriers");
  const rows=raw.toString("ascii").trimEnd().split("\n").map(x=>JSON.parse(x)),mask=JSON.parse(maskRaw);
  const v=dualWeights(rows,mask),scale=BigInt(v.scale);
  const want=["10091297530239248044028518","11429366237135214984712755670","33458315276991097142292611"];
  if(JSON.stringify(want)!==JSON.stringify(v.max_squared_units)||v.substeps!==4650||
     JSON.stringify(v.argmax)!=="[2066,2662,2264]")throw Error("complete actual weighted dual record");
  for(const [i,[a,b]] of [[289n,100n],[2431n,25n],[5261n,1000n]].entries())
    if(a*a*scale<=BigInt(want[i])*b*b)throw Error("strict outward square comparison");
  const out={scale:v.scale,squares:v.max_squared_units,argmax:v.argmax,substeps:v.substeps,
    ordered_new_weights_sha256:sha(Buffer.from(JSON.stringify(v.weights)+"\n")),
    original_rows_sha256:sha(raw),original_mask_sha256:sha(maskRaw),old_scientific_targets_called:0};
  console.log(JSON.stringify(out));
}
module.exports={dualWeights};
if(require.main===module)main();
