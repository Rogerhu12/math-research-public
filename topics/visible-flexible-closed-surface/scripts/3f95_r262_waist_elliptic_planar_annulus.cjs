"use strict";
// All sign counts and displayed threshold tests use the exact rationals. Numbers are summaries.
function waist(q){const L=q(1,10),left=q(51,50),R=q(28,25),eps=q(1,400),p=R.times(R).times(R).times(R),Cv=p.times(R).over(q(3)),D=p.times(q(3)).times(L),DD=p.times(q(96,5)).over(R).times(L).times(L),q3=Cv.times(q(10)).minus(D.times(q(4))).plus(DD.over(q(2))),q4=Cv.times(q(-15)).plus(D.times(q(7))).minus(DD),q5=Cv.times(q(6)).minus(D.times(q(3))).plus(DD.over(q(2))),c=[q(0),q(0),q(0),q3,q4,q5],z=q(0),one=q(1);
function add(a,b){return Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||z).plus(b[i]||z));}
function mul(a,b){const t=Array(a.length+b.length-1).fill(z);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)t[i+j]=t[i+j].plus(a[i].times(b[j]));return t;}
function sc(a,k){return a.map(v=>v.times(k));}function d(a){return a.slice(1).map((v,i)=>v.times(q(i+1)).over(L));}
const u2=eps.times(eps).over(q(2)),dr=d(c),ddr=d(dr),r=[left,L],E=add([one],sc(mul(dr,dr),u2)),G=add(mul(r,r),sc(mul(c,c),q(9).times(u2))),dg=d(G),tA=mul(mul(G,d(E)),dg),tB=mul(E,add(mul(dg,dg),sc(mul(G,d(dg)),q(-2)))),N=add(tA,tB),T=sc(mul(mul(E,E),mul(G,G)),q(4)),Hxy=add(mul(r,dr),sc(c,q(-9)));
const at=(p,x)=>p.reduceRight((k,v)=>k.times(x).plus(v),z);return {c,dr,ddr,Hxy,E,G,N,T,at,mul,add,sc,L,left,eps,r};}
function ranges(q,A){
 const z=q(0),o=q(1),bin=(n,k)=>{let s=1n;for(let j=1n;j<=BigInt(k);j++)s=s*(BigInt(n)+1n-j)/j;return s;};
 function trim(p){let n=p.length;while(n>1&&p[n-1].n===0n)n--;return p.slice(0,n);}
 function bern(p){p=trim(p);const n=p.length-1;return p.map((_,j)=>p.slice(0,j+1).reduce((s,v,k)=>s.plus(v.times(q(bin(j,k),bin(n,k)))),z));}
 function split(p,t){let w=p,l=[w[0]],r=[w.at(-1)];while(w.length>1){w=w.slice(1).map((v,i)=>w[i].times(o.minus(t)).plus(v.times(t)));l.push(w[0]);r.push(w.at(-1));}return [l,r.reverse()];}
 function span(p,l,r){const b=bern(p);return split(split(b,l)[1],r.minus(l).over(o.minus(l)))[0];}
 function min(a){return a.reduce((x,y)=>x.less(y)?x:y);}function max(a){return a.reduce((x,y)=>x.less(y)?y:x);}
 function variations(p){const signs=bern(p).filter(v=>v.n).map(v=>v.n>0n?1:-1);return signs.filter((v,i)=>i&&v!==signs[i-1]).length;}
 const d=p=>p.slice(1).map((v,i)=>v.times(q(i+1)).over(A.L)),dg=d(A.G),
 ex=trim(A.add(A.sc(A.mul(A.E,A.G),q(4)),A.sc(A.mul(dg,dg),q(-1)))),
 kn=A.N.findIndex(x=>x.n),en=ex.findIndex(x=>x.n);
 function isolate(p){if(variations(p)!==1||!(A.at(p,z).n>0n&&A.at(p,o).n<0n))throw Error("root count "+variations(p));let l=z,r=o;for(let i=0;i<40;i++){const m=l.plus(r).over(q(2));if(A.at(p,m).n>0n)l=m;else r=m;}return [l,r].map(t=>A.left.plus(A.L.times(t)));}
 const bK=isolate(A.N.slice(kn)),bE=isolate(ex.slice(en));
 const l=q(15,100),u=q(41,100),Nmin=min(span(A.N,l,u)),Tmax=max(span(A.T,l,u)),kmin=Nmin.over(Tmax),
 radialD=min(span(A.ddr,l,u)).times(A.eps),circD=min(span(A.Hxy,l,u)).times(A.eps),abs=x=>x.n<0n?z.minus(x):x,cp=max(span(A.dr,l,u).map(abs)),h=max(span(A.c,l,u).map(abs)),slope2=cp.times(cp).plus(q(9).times(h).times(h).over(A.left.times(A.left))).times(A.eps).times(A.eps),nzLower=o.over(o.plus(slope2));
 return {ex,kn,en,bK,bE,kmin,radialD,circD,nzLower,span,trim,bern,d,min,max};}
function shoulder(q,A,v){
 const N=A.N.slice(v.kn),D=v.ex.slice(v.en),rEnd=q(153,200),zero=q(0),one=q(1),
  upperK=q(13,5),upperSlope=q(13,1000),upperKtheta=q(13,1000);let worstS=zero,worstT=zero,worstZ=zero;
 const magnitude=p=>v.max(p.map(x=>x.n<0n?zero.minus(x):x));
 for(let i=0;i<64;i++){const l=rEnd.times(q(i,64)),r=rEnd.times(q(i+1,64)),E=v.min(v.span(A.E,l,r)),G=v.min(v.span(A.G,l,r)),dn=v.span(D,l,r),du=v.max(dn),dl=v.min(dn),nn=magnitude(v.span(N,l,r));
 if(dl.n<=0n||E.n<=0n||G.n<=0n)throw Error("invalid meridian box");
 const s=r.times(r).times(nn).times(nn).over(q(4).times(E).times(E).times(E).times(G).times(G).times(dl)),r4=r.times(r).times(r).times(r),
       z=r4.times(du).over(q(4).times(G)),t=z.over(E.times(G));if(worstS.less(s))worstS=s;if(worstT.less(t))worstT=t;if(worstZ.less(z))worstZ=z;}
 if(!(worstS.less(upperK.times(upperK))&&worstT.less(upperKtheta.times(upperKtheta))&&worstZ.less(upperSlope.times(upperSlope))))throw Error("coarse physical shoulder bounds "+[worstS.number(),worstT.number(),worstZ.number()]);
 return {worstS:worstS.number(),worstT:worstT.number(),worstZ:worstZ.number(),rEnd:A.left.plus(A.L.times(rEnd)).number(),radialPieces:64};}
function run(q){
 const a=waist(q),r=ranges(q,a),should=shoulder(q,a,r),zero=q(0),one=q(1);
 const k=q(11337,10000000),ii=q(1969,10000),circ=q(5,1000),point=q(31,100),
 kp=a.at(a.N,point).over(a.at(a.T,point));
 function check(t,label){if(!t)throw Error(label);}
 check(r.kn===3&&r.en===4,"orders of vanishing");
 check(q(283994,100000000).less(kp)&&kp.less(q(283995,100000000)),"point K");
 check(k.less(r.kmin)&&ii.less(r.nzLower.times(r.radialD).over(q(2)))&&circ.less(r.nzLower.times(r.circD)),"positive circle and cap signs");
 check(q(106773281912657n,100000000000000n).less(r.bK[0])&&r.bK[1].less(q(106773281912668n,100000000000000n)),"K root");
 check(q(109676934987056n,100000000000000n).less(r.bE[0])&&r.bE[1].less(q(109676934987068n,100000000000000n)),"axial extension root");
 const physical=q(1,400).times(a.at(a.ddr,point));
 return {rational:true,point_r:1.051,point_K:kp.number(),point_height_rr:physical.number(),
   K_interval_r:[1.035,1.061],K_lower:r.kmin.number(),cap_IIrr_abs_lower:r.nzLower.times(r.radialD).over(q(2)).number(),
   K_root:r.bK.map(t=>t.number()),speed_root:r.bE.map(t=>t.number()),axial:should};
}
function main(){const fs=require("fs"),path=require("path"),crypto=require("crypto"),s=fs.readFileSync(path.join(__dirname,"3f95_r262_unequal_grip_preserved_strip.cjs"),"utf8");
 if(crypto.createHash("sha256").update(s).digest("hex")!=="8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5")throw Error("rational kernel");
 return run(Function("module","require",s+"\nreturn q;")({},undefined));}
module.exports={waist,ranges,shoulder,run,main};if(require.main===module)console.log(JSON.stringify(main()));
