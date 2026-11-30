"use strict";
// Exact polynomial variation and the native R144 frame on the entire open held plateau.
function taperProof(q){
 const o=q(1),z=q(0),L=q(309,1000),th=q(203,5000),W=q(97,10000),R=q(673,1000),abs=x=>x.less(z)?z.minus(x):x;
 const T=q(1,25),J=q(2877,12500),b=[z,T,q(23,50),q(27,50),q(24,25),o];
 const acc=[[z,z,q(1875),q(-31250)],[o],[o,z,q(-1875,2),q(15625,2)],[q(-1)],[q(-1),z,q(1875),q(-31250)]];
 const inte=p=>[z,...p.map((v,j)=>v.over(q(j+1)))],ev=(p,x)=>p.reduceRight((a,v)=>v.plus(x.times(a)),z);
 function binary(v){if(v===0)return z;const a=new DataView(new ArrayBuffer(8));a.setFloat64(0,v);const n=a.getBigUint64(0);return q((1n<<52n)+(n&((1n<<52n)-1n)),1n<<BigInt(1075-Number((n>>52n)&2047n)));}
 const ctrl=[0,0,0,0,.027022,.047825,.118370,.177575,.258455,.157497,.140732,0,0,0,0].map(binary),knots=[...Array(8).fill(z),...Array.from({length:7},(_,i)=>q(i+1,8)),...Array(8).fill(o)];
 function jet(s){
  let pr=z,vr=z,aa;for(let j=0;j<5;j++){const av=inte(acc[j]);av[0]=vr;const ap=inte(av);ap[0]=pr;const d=b[j+1].minus(b[j]);
   if(s.less(b[j+1])){const u=s.minus(b[j]);aa=[z.minus(ev(av,u)).over(J.times(L)),z.minus(ev(acc[j],u)).over(J.times(L).times(L))];break;}
   pr=ev(ap,d);vr=ev(av,d);
  }
  let c=ctrl,tt=knots,deg=7;
  for(let k=1;k<=2;k++){c=c.slice(1).map((v,i)=>v.minus(c[i]).times(q(deg)).over(tt[i+deg+1].minus(tt[i+1])));tt=tt.slice(1,-1);deg--;
   const j=tt.findIndex(v=>s.less(v))-1,cp=c.slice(j-deg,j+1);
   for(let t=1;t<=deg;t++)for(let i=deg;i>=t;i--){const j0=j-deg+i,w=s.minus(tt[j0]).over(tt[j0+deg+1-t].minus(tt[j0]));cp[i]=o.minus(w).times(cp[i-1]).plus(w.times(cp[i]));}
   aa[k-1]=aa[k-1].plus(cp[deg].over(k===1?L:L.times(L)));
  }
  return aa;
 }
 function bern(v){
  const d=v.length-1,bin=(n,k)=>{let z=1;for(let i=1;i<=k;i++)z=z*(n-i+1)/i;return z;},pw=(x,i)=>{let a=o;while(i--)a=a.times(x);return a;};
  const mat=v.map((hi,j)=>{const s=q(j+1,d+2);return [...v.map((_,i)=>pw(s,i).times(pw(o.minus(s),d-i)).times(q(bin(d,i)))),hi];});
  for(let i=0;i<=d;i++){let k=mat.findIndex((v,l)=>l>=i&&v[i].n!==0n);if(k<0)throw Error("Bernstein rank");[mat[k],mat[i]]=[mat[i],mat[k]];const pivot=mat[i][i];mat[i]=mat[i].map(v=>v.over(pivot));
   for(let j=0;j<=d;j++)if(j!==i){const x=mat[j][i];mat[j]=mat[j].map((v,l)=>v.minus(x.times(mat[i][l])));}}
  return mat.map(v=>v[d+1]);
 }
 const edges=[0,40,125,250,375,460,500,540,625,750,875,960,1000].map(v=>q(v,1000));
 let variation=z,acceleration=z,nonmonotone=0,zeroCount=0,first,last;
 for(let j=1;j<edges.length;j++){
  const a=edges[j-1],h=edges[j].minus(a),l=h.times(L),get=(m,k)=>bern(Array.from({length:m+1},(_,i)=>jet(a.plus(h.times(q(i+1,m+2))))[k]));
  const v=get(6,0),w=get(5,1);if(!first)first=v;last=v;zeroCount+=v.filter(x=>x.n===0n).length;
  if(v.some(x=>z.less(x))||v.every(x=>x.n===0n))nonmonotone++;
  variation=variation.plus(l.times(v.reduce((a,x)=>a.plus(abs(x)),z)).over(q(7)));
  acceleration=acceleration.plus(l.times(w.reduce((a,x)=>a.plus(abs(x)),z)).over(q(6)));
 }
 const firstOrder=first.findIndex(v=>v.n!==0n),lastOrder=[...last].reverse().findIndex(v=>v.n!==0n);
 if(nonmonotone||firstOrder!==3||lastOrder!==3||variation.n!==variation.d)throw Error("native monotonicity or fourth-order rim");
 // R413 gives b <= .000177 a^2. The bounds for its first two amplitude derivatives use the
 // true four-packet ratio N/D and B=int q>.347, <c_j^2>=(1+R^2)/4, m2<.369.
 const th2=th.times(th),c2=o.plus(R.times(R)).over(q(4)),b0=q(177,1000000),B=q(347,1000),m2=q(369,1000);
 const den=o.minus(th2.over(q(2))),b1=th2.times(c2.times(m2).over(B).plus(b0)).over(den);
 const b2=th2.times(c2.times(m2).over(B).plus(q(2).times(b1)).plus(b0)).over(den);
 const lam=o.plus(b0),T2=th2,T3=T2.times(th),aY=b1.plus(lam.times(T2)),aZ=th.times(lam.plus(b1)),aaY=b2.plus(q(2).times(b1).times(T2)).plus(lam.times(T2)),aaZ=th.times(b2.plus(q(2).times(b1)).plus(lam.times(T2)));
 const h=q(4).times(W),Uy=h.times(lam).times(aY.plus(th.times(aZ))),Uya=h.times(lam.times(aaY.plus(th.times(aaZ))).plus(aY.times(aY)).plus(aZ.times(aZ)));
 // E[q_j^2] for the held packet is 1/2, use 0.707107 > 1/sqrt(2).
 const angle=th.times(q(707107,1000000)).times(variation).plus(Uy.times(acceleration)).plus(Uya.times(q(5387,1000)).times(variation));
 if(!angle.less(th))throw Error("ruled total sphere length");
 const phase24=W.times(th).times(q(524,1000)).times(den.minus(R));
 return {spans:edges.length-1,firstOrder,lastOrder,zeroBernsteinCoefficients:zeroCount,variation:variation.number(),acceleration:acceleration.number(),b1:b1.number(),b2:b2.number(),Uy:Uy.number(),Uya:Uya.number(),phase24:phase24.number(),angle:angle.number(),endAngle:th.number(),missing:th.minus(angle).number()};
}
function run(){const fs=require("fs"),path=require("path"),crypto=require("crypto"),s=fs.readFileSync(path.join(__dirname,"3f95_r262_unequal_grip_preserved_strip.cjs"),"utf8");
 if(crypto.createHash("sha256").update(s).digest("hex")!=="8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5")throw Error("exact rational kernel");
 return taperProof(Function("module","require",s+"\nreturn q;")({},undefined));}
if(typeof module!=="undefined")module.exports={taperProof,run};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run()));
