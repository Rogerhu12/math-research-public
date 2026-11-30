"use strict";
// First nonzero intrinsic Gauss coefficient at the true R407/R413 taper seam.
function extract(intervalSource,quantitativeSource,rationalSource,n=48){
 const kernel=Function("module","require",intervalSource+"\nreturn {Z,O,T,W,D,q,pt,k,add,sub,mul,div,neg,sum,dot,trig,comp,force,mesh};")({},undefined);
 const {Z,O,T,W,D,q,pt,k,add,sub,mul,div,neg,dot,trig,comp,force,mesh}=kernel;
 const marker=" const a=[];for(let d=0;d<=3;d++){";
 if(quantitativeSource.split(marker).length!==2)throw Error("R413 first-span coefficients changed");
 const Q=Function("module","require",rationalSource+"\nreturn q;")({},undefined);
 const ck=Function("module","require",quantitativeSource.replace(marker," return co[4];"+marker)+"\nreturn prove;")({},undefined)(Q);
 if(ck.n!==-279362856759989585475n||ck.d!==539869005331038208n)throw Error("taper quartic");
 if(!Number.isInteger(n)||n<2||n>256)throw Error("native enclosure subdivisions");
 const cells=mesh(n,O),N=cells.length,total=8*N,terms=Array.from({length:total},()=>[Z,Z,Z,Z]);
 const kOf=i=>Math.floor(i/N);
 function tags(i){const pack=kOf(i),sg=pack<4?-1:1,j=sg<0?3-pack:pack-4,ord=i%N,index=sg<0?N-1-ord:ord;return [sg,j,index];}
 for(let m=0;m<48;m++){
  const [co,si]=trig(mul(D(Math.PI),q(m,48))),R=q(673,1000),cs=[co,si,neg(mul(R,si)),neg(mul(R,co))].map(c=>mul(T,c)),b=comp(O,cells,cs);
  let ga=[Z,Z];
  for(let i=0;i<total;i++){
   const [sg,j,index]=tags(i),cell=cells[index],du=cell.i<3?1:cell.i>3?-1:0;
   const f=force(O,b,cs[j],cell.p,pt(du),sg),h=mul(W,cell.h),v=f.slice(0,2),va=f.slice(2,4),w=f.slice(8,10);
   const pre=ga.map((p,k)=>add(p,mul([0,h[1]],va[k])));
   const data=[dot(pre,w),dot(pre,v),dot(w,v),dot(v,v)];
   for(let k=0;k<4;k++)terms[i][k]=add(terms[i][k],div(data[k],pt(48)));
   ga=ga.map((p,k)=>add(p,mul(h,va[k])));
  }
 }
 const spans=[],counts=Array.from({length:8},()=>({positive:0,negative:0,uncertain:0,zeroLeading:0}));
 const knots=[0,714,46886,47600,52400,53114,99286,100000].map(r=>Q(r,100000));
 const sensors=[[".0001",Q(1,97)],[".007",Q(70,97)],[".0096",Q(96,97)]];
 let witnesses={};
 for(let i=0;i<total;i++){
  const [sg,j,index]=tags(i),cell=cells[index],subindex=index%n,piece=cell.i;
  const v=terms[i],b=sub(v[0],div(mul(v[1],v[2]),v[3]));
  const kind=piece===3?"zeroLeading":b[1]<0?"positive":b[0]>0?"negative":"uncertain";
  counts[kOf(i)][kind]++;
  const step=knots[piece+1].minus(knots[piece]).over(Q(n)),l=knots[piece].plus(step.times(Q(subindex))),r=l.plus(step);
  if(sg===1&&j===0)for(const [name,y] of sensors)if(l.less(y)&&y.less(r))witnesses[name]={piece,subindex,normalized:b,kind};
  const prev=spans.at(-1);if(prev&&prev.sg===sg&&prev.j===j&&prev.kind===kind&&prev.piece===piece){prev.last=subindex;prev.bound=[Math.min(prev.bound[0],b[0]),Math.max(prev.bound[1],b[1])];}
  else spans.push({sg,j,piece,first:subindex,last:subindex,kind,bound:b});
 }
 if(!Object.values(witnesses).every(z=>z.kind==="positive")||Object.keys(witnesses).length!==3)throw Error("insufficient interval mesh for the three fixed first-packet sites");
 const theta=Q(203,5000),sine=theta.minus(theta.times(theta).times(theta).over(Q(6)));
 const height=Q(97,10000).times(Q(56,100)).minus(Q(15,100000)).times(sine),ell=Q(309001,1000000);
 const upper=Q(95481623247336437161909293316107667995n,10n**39n);
 const chordFloor=ell.times(ell).plus(height.times(height)).over(upper).minus(Q(1));
 if(!Q(4264365908n,10n**16n).less(chordFloor))throw Error("new first-moment field marked chord");
 return {newFirstMomentChordLower:chordFloor.n.toString()+"/"+chordFloor.d.toString(),n,initialTaylor:[ck.n.toString(),ck.d.toString()],counts,witnesses,spans};
}
function run(n){
 const fs=require("fs"),path=require("path"),crypto=require("crypto");
 const entries=[["3f95_r262_unequal_elliptic_patch.cjs","45430183637388f223cf242da19f3171e2b9fd16da847456aec3fda045fe3986"],["3f95_r262_unequal_cauchy_quantitative_width.cjs","4778fc0ec2f42c78c37b656c2e4dab3ccc1ed46ea770813a4654edc8dd476cef"],["3f95_r262_unequal_grip_preserved_strip.cjs","8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5"]];
 const source=entries.map(([f,h])=>{const s=fs.readFileSync(path.join(__dirname,f),"utf8");if(crypto.createHash("sha256").update(s).digest("hex")!==h)throw Error("different source "+f);return s;});
 return extract(...source,n);
}
if(typeof module!=="undefined")module.exports={extract,run};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(Number(process.argv[2]||48))));
