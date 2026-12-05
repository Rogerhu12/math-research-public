// Select finite numerical coefficients for the independently checked root collar.
import fs from "node:fs";
import crypto from "node:crypto";
const read = relative => fs.readFileSync(new URL(relative, import.meta.url), "utf8");
const hash = text => crypto.createHash("sha256").update(text).digest("hex");
const design = read("./design.mjs");
if (hash(design) !== "c5c089ad968997ac9bfa80e4082f1b234747128fd79aae4ba762e928e21416fb") throw Error("Expected the R403 generator");
function source(path, sha) {
  const text=read(path);
  const blob=crypto.createHash("sha1").update("blob "+Buffer.byteLength(text)+"\0").update(text).digest("hex");
  if(blob!==sha) throw Error("Unexpected R403 dependency "+path);
  return text;
}
const begin=design.indexOf("const old=source("), end=design.indexOf("const trial=solveGaussCap");
if(!(begin>=0&&end>begin)) throw Error("Missing pinned generator section");
const api=Function("source",design.slice(begin,end)+"\nreturn {solveGaussCap,frozenMixed,physicalNodes};")(source);
function collarNodes(o,limit=.115){const m=o.U[0].length-1,ang=2*m+19,N=o.sam.findIndex(s=>s.y>limit)+1, nodes=[], modes=m+1, sy=Array.from({length:ang},(_,i)=>Array.from({length:modes},(_,j)=>Math.sin(2*j*Math.PI*(i+.5)/ang))),cy=Array.from({length:ang},(_,i)=>Array.from({length:modes},(_,j)=>Math.cos(2*j*Math.PI*(i+.5)/ang)));
for(let i=0;i<N;i++){const s=o.sam[i],C=o.V[i].slice(),U=o.U[i],k=s.d*s.d0*s.d0;C[0]+=s.d0;let A=new Float64Array(modes);
for(let t=0;t<ang;t++){let b=0,c=C[0];for(let j=1;j<=m;j++){b-=2*j*U[j]*sy[t][j];c+=C[j]*cy[t][j];}const a=(k+b*b)/c;
for(let j=0;j<=m;j++)A[j]+=(j?2:1)*a*cy[t][j]/ang;}
let P=C.map(c=>s.a*c),Py=P.map((_,j)=>s.v*A[j]-(2*j)**2*U[j]);
let q=U.map(v=>v*s.a*s.a),qy=Array.from(A,v=>s.a*v);nodes.push({s,P,Py,q,qy});}return nodes;
}

const trial=api.solveGaussCap(api.frozenMixed,96,700,17,0);
const n=trial.sam.findIndex(x=>x.y>.14)+1;
const o={...trial,sam:trial.sam.slice(0,n),U:trial.U.slice(0,n),V:trial.V.slice(0,n)};
const root=collarNodes(o,.13);
const rootMean=api.physicalNodes(o).map(x=>({y:x.y,mean:x.mean,mean_y:x.mean_y}));
fs.writeFileSync(process.argv[2],JSON.stringify({root,rootMean}));
