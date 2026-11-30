"use strict";
// Exact central position from actual finite angular templates. Rounded template coefficients are literal data
// generated here; the physical normalizations and horizontal root use defining integrals of the true frozen metric.
function establish(rawR,rawI,rawP,rawWing,subpanels=96,anchors=32,hash) {
 const q=Function("module","require",rawR+"\nreturn q;")({},undefined);
 const I=Function("module","require",rawI+"\nreturn {Z,O,D,pt,add,sub,mul,div,square,trig};")({},undefined);
 const {D,pt,add,sub,mul,div,square}=I, zero=pt(0),one=pt(1),Q=q(1),Z=q(0);
 const iv=x=>D(Number(x.n)/Number(x.d)),absolute=a=>Math.max(Math.abs(a[0]),Math.abs(a[1]));
 const iabs=a=>[a[0]<=0&&a[1]>=0?0:Math.min(Math.abs(a[0]),Math.abs(a[1])),absolute(a)];
 const absq=a=>a.less(Z)?Z.minus(a):a;
 const P=Function("module","require",rawP+"\nreturn {gauss,packet};")({},{});
 const needle=".275+.285*c";if(rawWing.split(needle).length!==4)throw Error("marked height input cardinality");
 const M=Function("module","require",rawWing.replaceAll(needle,"3*c/194")+"\nreturn {materialGrid,angularWing,smoothWingFactory};")({},{});
 const original=M.materialGrid(64),gen=M.smoothWingFactory(P,original,M.angularWing,{order:5});
 if(!Number.isInteger(anchors)||anchors<8||(anchors&(anchors-1))||!Number.isInteger(subpanels)||subpanels<8)throw Error("grid");
 const theta=q(203,5000),th2=theta.times(theta),R=q(673,1000),rise=q(119,250),soft=q(3,200),S2=Q.plus(R.times(R)).over(q(4));
 const p0=[Z,Z,Z,q(3,197),q(-3,394)],p1=[q(3,394),q(194,197)];
 const polySum=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,j)=>(a[j]||Z).plus(b[j]||Z));
 const conv=(a,b)=>a.reduce((s,x,k)=>polySum(s,[...Array(k).fill(Z),...b.map(y=>y.times(x))]),[]);
 const complement=a=>a.map((v,i)=>i?Z.minus(v):Q.minus(v));
 const reverse=a=>a.reduceRight((b,v)=>polySum(conv(b,[Q,q(-1)]),[v]),[]);
 const p2=reverse(complement(p0)),polys=[p0,p1,p2,[Q],reverse(p2),reverse(p1),reverse(p0)],breaks=[0,714,46886,47600,52400,53114,99286,100000].map(v=>q(v,100000));
 const integ=p=>p.reduce((s,v,i)=>s.plus(v.over(q(i+1))),Z);
 const moment=k=>polys.reduce((s,p,i)=>s.plus(breaks[i+1].minus(breaks[i]).times(integ(k===1?p:conv(p,p)))),Z);
 const m1=moment(1),m2=moment(2),B=q(4).times(m1.minus(m2)),A=th2.times(S2).times(m2).over(q(2));
 const bLo=A.times(Q.minus(th2.over(q(12)))).over(B),bHi=A.over(B.times(Q.minus(th2.over(q(2)))));
 const excess=iv(q(8).times(B).times(bLo).over(th2)),exUpper=iv(q(8).times(B).times(bHi).over(th2))[1],lamLimit=iv(Q.plus(bHi))[1];
 const allB=[iv(bLo)[0],iv(bHi)[1]];
 const geometryScale=776000,turn=q(1,250),eps=q(1,400),dyCoef=2**30;
 function pulse(u){const v=(u.less(q(1,2))?u:Q.minus(u)).over(rise);
  if(!v.less(Q))return Q;
  const z=v.less(soft)?v.over(soft):Q.minus(v).over(soft);
  if(v.less(soft)||Q.minus(soft).less(v)){const a=soft.times(z).times(z).times(z).times(Q.minus(z.over(q(2))));return v.less(soft)?a.over(Q.minus(soft)):Q.minus(a.over(Q.minus(soft)));}
  return v.minus(soft.over(q(2))).over(Q.minus(soft));
 }
 function H(r){if(q(1,2).less(r))return Q.minus(H(Q.minus(r)));
  if(r.less(turn)){const z=r.over(turn);return turn.times(z).times(z).times(z).times(Q.minus(z.over(q(2)))).over(Q.minus(turn));}
  return r.minus(turn.over(q(2))).over(Q.minus(turn));
 }
 const cs=Array.from({length:subpanels+1},(_,i)=>iv(H(q(i,subpanels))));
 function info(s,dir){
  const y=absq(q(1,2).plus(q(dir).times(s))),j=Math.min(3,Number(y.n/y.d)),u=y.minus(q(j)),p=pulse(u);
  let b=Z;if(j>=2&&q(1,2).less(u)){const z=q(2).times(u).minus(Q);b=q(16).times(z).times(z).times(Q.minus(z)).times(Q.minus(z));}
  return {j,u,p,b};
 }
 const pairs=[];for(let i=0;i<4;i++)for(let j=i;j<4;j++)pairs.push([i,j]);
 const side=original.y.map((yf,k)=>{
  const dir=k?1:-1,fields=yf.map(y=>Math.round(y*geometryScale));
  if(fields.some((v,i)=>Math.abs(v/geometryScale-yf[i])>1e-13||(i&&v<=fields[i-1])))throw Error("canonical material partition");
  const ys=fields.map(i=>q(i,geometryScale)),n=ys.length-1,m=original.ids[k],sg=[],deltas=[],isBump=[];let sum=Z,tot=Z;
  for(let i=0;i<n;i++){
   const y=info(ys[i].plus(ys[i+1]).over(q(2)),dir),a=info(ys[i],dir),b=info(ys[i+1],dir),delta=absq(a.p.minus(b.p));
   isBump.push(y.j>=2&&q(1,2).less(y.u));
   const eligible=y.j<2?y.u.less(rise)||Q.minus(rise).less(y.u):y.u.less(rise);
   if((m[i]>=0)!==eligible)throw Error("physical sign mask/generator disagreement "+[dir,i,y.j,y.u.number(),m[i]]);
   sg.push(m[i]<0?Z:q(((original.masks[k]>>m[i])&1)?1:-1));deltas.push(delta);
   if(isBump[i])tot=tot.plus(delta);else sum=sum.plus(delta.times(sg[i]));
  }
  const free=Z.minus(sum).over(tot),tab=[];let base=Z;
  for(let i=0;i<n;i++){
   const sign=isBump[i]?free:sg[i],p0=iv(info(ys[i],dir).p),len=ys[i+1].minus(ys[i]),h=len.over(q(subpanels)),hi=iv(h),ir=iv(base),signI=iv(sign);
   const int=Array(4).fill(zero),gram=Array(10).fill(zero);
   let maxB=0;let bumpSlope=[0,0];
   for(let l=0;l<subpanels;l++){
    const s=ys[i].plus(h.times(q(2*l+1,2))),mid=info(s,dir),rad=iv(h.times(q(107,100)))[1],p=add(iv(mid.p),[-rad,rad]),bb=[Math.max(0,p[0]),Math.min(1,p[1])];
    const qp=mul(pt(4),mul(bb,sub(one,bb))),lam=add(one,mul(allB,qp));
    const bi=add(ir,mul(signI,iabs(sub(bb,p0)))),HB=[cs[l][0],cs[l+1][1]],br=iv(h.times(q(7,2)))[1],
       raw=add(iv(mid.b),[-br,br]),bump=isBump[i]?[Math.max(0,raw[0]),Math.min(1,raw[1])]:zero;
    const v=[one,HB,bi,bump],mass=mul(hi,lam);maxB=Math.max(maxB,absolute(bi));
    if(isBump[i]){
      const yz=q(1,2).plus(q(dir).times(s)),usz=(yz.less(Z)?-1:1)*dir;
      const zz=q(2).times(mid.u).minus(Q),bp=q(64*usz).times(zz).times(Q.minus(zz)).times(Q.minus(q(2).times(zz)));
      const br=iv(h.times(q(64)))[1],bound=add(iv(bp),[-br,br]);
      bumpSlope=[Math.min(bumpSlope[0],bound[0]),Math.max(bumpSlope[1],bound[1])];
    }
    for(let j=0;j<4;j++)int[j]=add(int[j],mul(mass,v[j]));
    for(let m=0;m<10;m++){const [a,b]=pairs[m];gram[m]=add(gram[m],mul(mass,mul(v[a],v[b])));}
   }
   tab.push({length:iv(len),sg:sg[i].n===0n?0:(sg[i].n>0n?1:-1),sign:signI,bump:isBump[i],bumpSlope,int,gram,maxB,hold:!q(2,97).less(ys[i+1])});
   base=base.plus(sign.times(deltas[i]));
  }
  if(base.n!==0n)throw Error("true bias fails at rim");return {dir,n,tab};
 });
 const bmass=[iv(q(8,15))[0],iv(q(8,15).times(Q.plus(bHi)))[1]];
 function coefficients(j,raw,c){
  const z=side[j],C=raw.map(v=>Math.round(v*dyCoef)/dyCoef);
  if(C[0]!==c||C.at(-1)!==0)throw Error("endpoint after dyadic rounding");
  let integral=zero,cap=0;
  for(let i=0;i<z.n;i++){
   const a=z.tab[i],d=C[i+1]-C[i];if((a.sg*d<0)||(a.hold&&(C[i]!==c||C[i+1]!==c)))throw Error("actual material sign/grip "+[j,i,c,d,a.sg]);
   integral=add(integral,add(mul(pt(C[i]),a.int[0]),add(mul(pt(d),a.int[1]),mul(iv(eps),a.int[2]))));
  }
  const corr=div(sub(iv(q(3*z.dir*Math.round(c*anchors),194*anchors)),integral),bmass);
  let curv=0,energy=zero;
  for(let i=0;i<z.n;i++){const a=z.tab[i],d=C[i+1]-C[i],v=[pt(C[i]),pt(d),iv(eps),corr];
   for(let m=0;m<10;m++){const [h,k]=pairs[m];energy=add(energy,mul(pt(h===k?1:2),mul(a.gram[m],mul(v[h],v[k]))));}
   cap=Math.max(cap,Math.max(Math.abs(C[i]),Math.abs(C[i+1]))+.0025000000001*a.maxB+(a.bump?absolute(corr):0)+1e-12);
   const hdot=d/a.length[0]/.995999999999;
   const dv=add(add([Math.min(0,hdot)-1e-12,Math.max(0,hdot)+1e-12],mul(iv(eps),mul(a.sign,[0,2.14]))),mul(corr,a.bumpSlope));
   curv=Math.max(curv,absolute(dv));
  }
  return {C,corr,cap,curv,energy};
 }
 const anchorsData=[];let largestSlope=0,largestValue=0,worstLow=0,leastHigh=Infinity,leastGap=Infinity,largestDiff=0,largestHighLoss=0,largestCorrection=0;
 for(let j=0;j<=anchors;j++){
  const c=-1+2*j/anchors,raw=gen.templates(c),LR=[0,1].map(r=>raw.map((v,k)=>coefficients(k,v[r],c)));
  const cmax=Math.max(...LR.flat().map(q=>q.cap)),smax=Math.max(...LR.flat().map(q=>q.curv));
  largestValue=Math.max(largestValue,cmax);largestSlope=Math.max(largestSlope,smax);largestCorrection=Math.max(largestCorrection,...LR.flat().map(q=>absolute(q.corr)));
  if(cmax>=2.4||smax>=4)throw Error("velocity/slope magnitude");
  // 1/(1+sqrt(1-x)) <= 1/(2-x), with x=(T cmax)^2.
  const den=sub(pt(2),square(mul(iv(theta),pt(cmax))));const low=div(add(LR[0][0].energy,LR[0][1].energy),den)[1],high=mul(pt(.5),add(LR[1][0].energy,LR[1][1].energy))[0];
  worstLow=Math.max(worstLow,low);leastHigh=Math.min(leastHigh,high);anchorsData.push({LR,high});
 }
 const controlsSHA=hash(JSON.stringify(anchorsData.map(v=>v.LR.map(s=>s.map(x=>x.C.map(c=>c*dyCoef))))));
 if(controlsSHA!=="19948cf4d772ba5d71c2d745ef6d6ea7168c5093f6d2a398aac465f5c5ec5d42")throw Error("different quantized angular templates "+controlsSHA);
 const sincLower=iv(Q.minus(th2.over(q(6))))[0];
 for(let k=0;k<anchors;k++){
  let ds=zero;const a=anchorsData[k],b=anchorsData[k+1];
  for(let j=0;j<2;j++){
   const l=a.LR[1][j],r=b.LR[1][j],dx=l.C.map((v,i)=>r.C[i]-v),dc=sub(r.corr,l.corr);
   for(let i=0;i<side[j].n;i++){const tab=side[j].tab[i],v=[pt(dx[i]),pt(dx[i+1]-dx[i]),zero,dc];
    for(let m=0;m<10;m++){const [a,b]=pairs[m];ds=add(ds,mul(pt(a===b?1:2),mul(tab.gram[m],mul(v[a],v[b]))));}
   }
  }
  largestDiff=Math.max(largestDiff,ds[1]);largestHighLoss=Math.max(largestHighLoss,div(ds,pt(8))[1]);
  const hi=mul(square(pt(sincLower)),sub(pt(Math.min(a.high,b.high)),div(ds,pt(8))))[0];
  leastGap=Math.min(leastGap,hi-exUpper-1e-12);
 }
 const lowGap=excess[0]-worstLow-1e-12;
 if(!(lowGap>0&&leastGap>0))throw Error("true low/high energy gap "+JSON.stringify({excess,exUpper,worstLow,leastHigh,largestHighLoss,leastGap,lowGap}));
 const thetaHi=iv(theta)[1],wLo=iv(q(97,10000))[0];
 const K=thetaHi*largestSlope/(wLo*(1-(thetaHi*largestValue)**2))+1e-10;
 const W=q(97,10000),yDrift=iv(W.times(th2))[1]*exUpper+1e-14;
 const rem=iv(q(4).times(W).times(bHi.times(theta).plus(Q.plus(bHi).times(th2).times(theta).over(q(6)))))[1];
 let productVertical=zero;
 for(let m=0;m<48;m++){
   const [co,si]=I.trig(mul(D(Math.PI),iv(q(m,48))));
   const first=sub(iv(m1.over(q(2))),[-iv(q(2,97))[1],iv(q(2,97))[1]]);
   const leading=mul(iv(W.times(theta)),add(mul(first,co),mul(iv(m1),sub(mul(iv(Q.minus(R)),si),mul(iv(R),co)))));
   const h=iabs(add(leading,[-rem,rem]));productVertical=add(productVertical,div(square(pt(h[0])),pt(48)));
 }
 // Avoid accumulating absolute paddings at very small quantities: the same kernel outward-bounds the result.
 const zMoved=iv(q(35,100000).times(theta))[1],markedSquaredSlack=sub(productVertical,add(square(pt(yDrift)),square(pt(zMoved))))[0];
 if(!(markedSquaredSlack>0))throw Error("entire open grip marked paths");
 if(m1.n*1000n!==524n*m1.d)throw Error("native first moment");
 if(!(largestSlope<2.142&&largestValue<1.39&&K<8.994&&allB[1]<.000177))throw Error("quantitative collar input bounds");
 return {controlsSHA,anchors,subpanels,cells:side.map(z=>z.n),excess:[excess[0],exUpper],b:[...allB],worstLow,leastHigh,largestHighLoss,lowGap,leastGap,largestSlope,largestValue,largestCorrection,K,yDrift,markedSquaredSlack};
}
function run(n){
 const fs=require("fs"),path=require("path"),crypto=require("crypto"),rows=[
 ["3f95_r262_unequal_grip_preserved_strip.cjs","8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5"],
 ["3f95_r262_unequal_elliptic_patch.cjs","45430183637388f223cf242da19f3171e2b9fd16da847456aec3fda045fe3986"],
 ["3f95_strong_packet_strip.cjs","823c8d2b4bf693cb6bdcd0fa099f9dcc8aef16d692abe6d3f379baf1f7051dd1"],
 ["3f95_strong_unequal_packet_cooriented_first_moment.cjs","4973f98798a7c269d8697cd0e30d32a3aa7915dfbf43205a737113eb65fcd2c2"]];
 const src=rows.map(([n,h])=>{const a=fs.readFileSync(path.join(__dirname,n),"utf8");if(crypto.createHash("sha256").update(a).digest("hex")!==h)throw Error("different source "+n);return a;});
 return establish(...src,n,32,s=>crypto.createHash("sha256").update(s).digest("hex"));
}
if(typeof module!=="undefined")module.exports={establish,run};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(Number(process.argv[2]||96))));
