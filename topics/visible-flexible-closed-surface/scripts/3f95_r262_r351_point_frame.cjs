"use strict";
// Directed arbitrary-point R351 geometry. The input kernel is the published
// 40-decimal proof, including its validated moment and quadrature formulas.
const originalBlob="2d4d847c4b9566bc7816ad15f932be2bdaab72d5";
function makeFrame(original,panels=128,tau=1){
  if(!Number.isFinite(tau)||tau<0||tau>1)throw Error("turn parameter outside [0,1]");
  if(!Number.isSafeInteger(panels)||panels<16||panels>4096)throw Error("transition panels");
  const gate=" const lower=moment(";
  if(original.split(gate).length!==2)throw Error("R351 kernel definition");
  const tail=" return {I,Q,range,PI,U,k,u0,A,W,J,moment,sin,cos,show,SCALE,checked}; } return verifyArc();";
  const K=new Function(original.slice(0,original.indexOf(gate))+tail)();
  const {I,Q,PI,U,k:originalK,u0,A,W,J,moment,sin,cos,show,SCALE}=K;
  const one=Q(1),zero=Q(0),point=v=>new I(v),hull=(a,b)=>new I(a.lo<b.lo?a.lo:b.lo,a.hi>b.hi?a.hi:b.hi);
  const pos=x=>new I(x.lo>0n?x.lo:0n,x.hi>0n?x.hi:0n);
  function clamp(x,l,h){return new I(x.lo<l?l:x.lo>h?h:x.lo,x.hi<l?l:x.hi>h?h:x.hi)}
  function tighten(side){
    let lo=W.lo,hi=W.hi;
    for(let i=0;i<10;i++){
      const m=(lo+hi)/2n,M=moment(point(m),true).value;
      if(side==="low"?M.lo>A.hi:M.hi>=A.lo)lo=m;else hi=m;
    }
    return side==="low"?lo:hi;
  }
  const w=new I(tighten("low"),tighten("high"));
  if(w.hi<w.lo)throw Error("empty certified root enclosure");
  const turning=binary(tau),k=one.add(turning.mul(originalK.sub(one)));
  const amp=turning.mul(one.sub(originalK).mul(U).div(U.sub(u0).sub(w.div(2))));
  let anchor=A;
  const endAngle=k.mul(u0.add(w)).add(amp.mul(w).div(2)),tailK=k.add(amp);
  function monotone(fn,t){return new I(fn(point(t.lo)).lo,fn(point(t.hi)).hi)}
  const S=t=>t.pow(5).mul(Q(70).mul(t).sub(315).mul(t).add(540).mul(t).sub(420).mul(t).add(126));
  const phase=t=>k.mul(u0.add(w.mul(t))).add(amp.mul(w).mul(monotone(J,t)));
  function values(t){const a=phase(t);return [sin(a),cos(a)]}
  function panel(a,b){
    const h=b.sub(a),v=values(a),m=values(a.add(b).div(2)),z=values(b);
    // For tau in [0,1], the first phase derivative is bounded by the
    // original high plateau, and derivatives 2..4 are multiplied by tau.
    // Original R351 moment() bounds the fourth derivative of either
    // trigonometric component in the normalized transition by 100.
    // One Simpson panel has remainder 100*h^5/2880.
    const e=h.pow(5).mul(100).div(2880);
    return v.map((x,i)=>{
      const y=h.mul(x.add(m[i].mul(4)).add(z[i])).div(6);
      return new I(y.lo-e.hi,y.hi+e.hi);
    });
  }
  const prefix=[[zero,zero]];
  for(let j=0;j<panels;j++){
    const a=Q(j).div(panels),b=Q(j+1).div(panels),z=panel(a,b);
    prefix.push(prefix[j].map((v,i)=>v.add(z[i])));
  }
  function core(q,sign,integralsOnly=false){
    const t=clamp(q.sub(u0).div(w),0n,SCALE);
    const j=Math.min(panels,Number(t.lo*BigInt(panels)/SCALE));
    const v=prefix[j],last=j===panels?[zero,zero]:panel(Q(j).div(panels),t);
    const tail=pos(q.sub(u0).sub(w)),qa=clamp(q,0n,u0.hi),first=k.mul(qa);
    const turn=tailK.mul(tail),mid=endAngle.add(turn.div(2));
    const tailWeight=tail.hi===0n?zero:sin(turn.div(2)).mul(2).div(tailK);
    const si=one.sub(cos(first)).div(k).add(w.mul(v[0].add(last[0]))).add(tailWeight.mul(sin(mid)));
    const co=sin(first).div(k).add(w.mul(v[1].add(last[1]))).add(tailWeight.mul(cos(mid)));
    if(integralsOnly)return [si,co];
    const px=anchor.sub(si),py=co.mul(sign),rel=q.mul(sign);
    const arc=q.lo>=u0.hi+w.hi?U.sub(tailK.mul(U.sub(q))):k.mul(q).add(amp.mul(w.mul(monotone(J,t)).add(tail)));
    const normal=arc.mul(sign).sub(rel),sn=sin(normal),cs=cos(normal),kap=k.add(amp.mul(monotone(S,t)));
    const c=cos(rel),s=sin(rel);
    return [[px.mul(c).add(py.mul(s)),py.mul(c).sub(px.mul(s)),zero],
            [sn.neg(),cs,zero],[kap.mul(cs).neg(),kap.mul(sn).neg(),zero]];
  }
  function binary(x){
    if(!Number.isFinite(x)||Math.abs(x)>4*Math.PI)throw Error("query outside four pi");
    if(x===0)return zero;
    const view=new DataView(new ArrayBuffer(8));view.setFloat64(0,Math.abs(x),false);
    const word=view.getBigUint64(0,false),e=Number((word>>52n)&2047n);
    const m=(word&((1n<<52n)-1n))+(e?1n<<52n:0n),shift=(e||1)-1075;
    const v=m*SCALE,num=shift>=0?v<<BigInt(shift):v,den=shift>=0?1n:1n<<BigInt(-shift);
    const y=new I(num/den,(num+den-1n)/den);
    return x<0?y.neg():y;
  }
  function signed(d){
    if(d.lo>=0n)return core(d,1);
    if(d.hi<=0n)return core(d.neg(),-1);
    const a=core(new I(0n,d.hi),1),b=core(new I(0n,-d.lo),-1);
    return a.map((v,i)=>v.map((x,j)=>hull(x,b[i][j])));
  }
  if(tau===0)anchor=one;
  else if(tau!==1){
    const [si,co]=core(U,1,true);
    anchor=si.add(co.mul(cos(U)).div(sin(U)));
  }
  function frame(query){
    let jets;
    if(typeof query==="number"){
      const u=binary(query),j=Math.round(query/(2*Math.PI/3));
      // Both charts are admitted if a binary query straddles an axis
      // after reduction against the rigorous interval for pi.
      const options=[];
      for(const sector of [j-1,j,j+1]){
        const d=u.sub(U.mul(2*sector));
        if(d.lo>U.hi||d.hi< -U.hi)continue;
        options.push(signed(clamp(d,-U.hi,U.hi)));
      }
      if(!options.length)throw Error("no D3 chart");
      jets=options.reduce((a,b)=>a.map((v,i)=>v.map((x,j)=>hull(x,b[i][j]))));
    }else{
      const [a,b]=query.pi.map(BigInt);
      if(b<=0n||a< -4n*b||a>4n*b)throw Error("rational multiple of pi");
      const n=3n*a+b,den=2n*b,sector=n/den-(n<0n&&n%den?1n:0n);
      const m=3n*a-2n*sector*b,sign=m<0n?-1:1;
      jets=core(PI.mul(Q((m<0n?-m:m).toString())).div(Q((3n*b).toString())),sign);
    }
    if(tau===0)jets=[[one,zero,zero],[zero,one,zero],[one.neg(),zero,zero]];
    K.checked.length=0;
    return jets.map(z=>z.map(show));
  }
  return {frame,root:show(w),amplitude:show(amp),panels,A:show(anchor),tau};
}
module.exports={makeFrame,originalBlob};
if(require.main===module){
  const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
  const base=fs.readFileSync(path.join(__dirname,"3f95_short_arc_exact_bounds.cjs"));
  const git=crypto.createHash("sha1").update("blob "+base.length+"\0").update(base).digest("hex");
  if(git!==originalBlob)throw Error("R351 directed kernel changed");
  if(process.argv.length<4||process.argv.length>5)throw Error("usage: node PROGRAM angles.json output.json [tau]");
  const queries=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
  const k=makeFrame(base.toString("utf8"),128,process.argv.length===5?Number(process.argv[4]):1);
  const rows=queries.map(q=>({query:q,jets:k.frame(q)}));
  const data=Buffer.from(JSON.stringify({schema:"actual-R351-point-cylindrical-Gamma-T-Tu-v1",root:k.root,
              A:k.A,amplitude:k.amplitude,tau:k.tau,panels:k.panels,kernel_blob:git,rows})+"\n");
  fs.writeFileSync(process.argv[3],data,{flag:"wx"});
  console.log(JSON.stringify({rows:rows.length,panels:k.panels,root:k.root,sha256:crypto.createHash("sha256").update(data).digest("hex")}));
}
