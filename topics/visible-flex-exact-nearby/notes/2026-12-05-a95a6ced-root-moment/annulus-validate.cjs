const fs=require("node:fs"),vm=require("node:vm"),crypto=require("node:crypto");
const metricSource=fs.readFileSync(__dirname+"/../../results/R395-positive-cap-budget.mjs","utf8");
const reference=fs.readFileSync(__dirname+"/../2026-12-05-a95a6ced-positive-cap/validate.cjs","utf8");
const digest=bytes=>crypto.createHash("sha256").update(bytes).digest("hex");
if(digest(reference)!=="86b25e04dfc4ce0017eb329df982b905048215da91728ac9b6ff08c85c4e5914")throw Error("Unexpected R403 arithmetic");
if(crypto.createHash("sha1").update("blob "+Buffer.byteLength(metricSource)+"\0").update(metricSource).digest("hex")!=="0edd08b166f11c1ee3f9fd46330f34ccd1aa4d5f")throw Error("Unexpected R395 metric");
const library=reference.slice(reference.indexOf("const {S,interval"),reference.indexOf("function mainCap("));
const {buildTable,buildTrig,polarCross,onSegment,section,metricLocal,bothSignedFields,boundPoly,minus,pack,fi,div,add,sub,mul,requireBound,unit,ab}=Function("vm","metricSource",library+"return {buildTable,buildTrig,polarCross,onSegment,section,metricLocal,bothSignedFields,boundPoly,minus,pack,fi,div,add,sub,mul,requireBound,unit,ab}")(vm,metricSource);
function verifyAnnulus(data,trials,polar){
 const table=buildTable(),nn=data.nodes,weights=data.weights,tab=buildTrig(1024),segCache=new Map(),stats={count:0,splits:0,lo:Infinity};
 const firstPolar=weights.findIndex(row=>row[0]>1.18),lastPolar=weights.length-1;
 if(nn.length!==799||weights.length!==2395||firstPolar<1||!(weights[lastPolar][0]<1.50&&weights[firstPolar][0]>1.05930&&weights[0][0]===nn[0].y&&weights[0][0]<.02&&nn.at(-1).y===weights[lastPolar][0]))throw Error("Incomplete weighted field");
 if(!weights.every(([y,w],i)=>Number.isFinite(y)&&Number.isFinite(w)&&w>0&&(!i||y>weights[i-1][0])))throw Error("Invalid radial weights");
 if(!nn.every((n,i)=>n.u.length===n.uy.length&&n.u.length===n.uyy.length&&n.u.length<=320&&(!i||n.y>nn[i-1].y)))throw Error("Invalid Hermite nodes");
 function regularPair(i){
   const left=nn[i],right=nn[i+1],m=Math.max(left.u.length,right.u.length);
   function pad(n){
     if(n.u.length===m)return n;
     const node={...n};
     for(const key of ["u","uy","uyy"])node[key]=Array.from({length:m},(_,j)=>n[key][j]??0);
     return node;
   }
   return onSegment(pad(left),pad(right),null);
 }
 function lookup(y){let lo=0,hi=nn.length-1;while(hi-lo>1){const i=(lo+hi)>>1;if(nn[i].y<=y)lo=i;else hi=i;}return lo;}
 if(polar){
  const proof=polarCross(data,table,tab,lookup,segCache,firstPolar,lastPolar);
  console.log(JSON.stringify(proof));
  requireBound(BigInt(proof.upperGap[0])>0n&&BigInt(proof.lowerGap[1])<0n,"polar crossings");
  return;
 }
 function visit(widx,i,y0,y1,depth){if(segCache.size>3)segCache.clear();if(!segCache.has(i))segCache.set(i,regularPair(i));
 const left=fi(y0),right=fi(y1),yc=div(add(left,right),2),hr=div(sub(right,left),2);
 const [wa,w0]=weights[widx],[wb,w1]=weights[widx+1],ws=div(sub(fi(w1),fi(w0)),sub(fi(wb),fi(wa))),
 w=pack([[add(fi(w0),mul(ws,sub(yc,fi(wa))))],[mul(ws,hr)]],0),wy=pack([[ws]],0);
 const f=section(segCache.get(i),left,right),mt=metricLocal(table,left,right);
 const {A,plus:fp,negativeMinus:fm}=bothSignedFields(f,mt,w,wy);const amin=boundPoly(minus(A,w),1,tab);
 const low=Math.min(boundPoly(fp,1,tab),boundPoly(fm,1,tab));
 if(amin<=0||low<=0){if(depth>=6)throw Error(JSON.stringify({widx,i,y0,y1,depth,low,amin,fpe:fp.err,fme:fm.err, fpRadTail:fp.r.slice(1).reduce((a,q)=>a+q.reduce((b,z)=>b+Number(ab(z))/Number(unit),0),0), norm:fp.norm}));
 const mid=(y0+y1)/2;stats.splits++;visit(widx,i,y0,mid,depth+1);visit(widx,i,mid,y1,depth+1);return;}
 stats.count++;stats.lo=Math.min(stats.lo,low);
 }
 for(const j of trials){const [a]=weights[j],[b]=weights[j+1];const i=lookup(a),cuts=[a];for(let q=i+1;q<nn.length&&nn[q].y<b;q++)cuts.push(nn[q].y);cuts.push(b);
 for(let q=0;q+1<cuts.length;q++)visit(j,lookup((cuts[q]+cuts[q+1])/2),cuts[q],cuts[q+1],0);}
 console.log(JSON.stringify(stats));
}
const input=fs.readFileSync(process.argv[2]);
if(digest(input)!=="d7c448a44e45186a8ecc1b99a09d57225d86ed51c00543cd6fde8e2650c89cf7")throw Error("Unexpected annular trial");
const data=JSON.parse(input),mode=process.argv[3];
if(mode==="polar")verifyAnnulus(data,[],true);
else if(mode==="shard"){
 const id=Number(process.argv[4]),total=Number(process.argv[5]);
 if(!Number.isInteger(id)||!Number.isInteger(total)||id<0||id>=total||total<1)throw Error("Invalid shard");
 const cells=Array.from({length:data.weights.length-1},(_,i)=>i).filter(i=>i%total===id);
 console.log("residue class",id,total,"weight segments",cells.length);
 verifyAnnulus(data,cells,false);
}else throw Error("Expected polar or shard ID COUNT");
